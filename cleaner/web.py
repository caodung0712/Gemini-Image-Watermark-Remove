from __future__ import annotations

import io
import re
import tempfile
import uuid
import zipfile
from pathlib import Path

from fastapi import FastAPI, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, StreamingResponse

from cleaner.pipeline import IMAGE_EXT, VIDEO_EXT, clean

OUT = Path("/data/output")
OUT.mkdir(parents=True, exist_ok=True)
app = FastAPI(title="Image Watermark Remove")


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (Path(__file__).parent / "index.html").read_text(encoding="utf-8")


@app.post("/api/clean")
def api_clean(
    file: UploadFile,
    regions: str = Form(""),
    batch: str = Form(""),
) -> dict:
    region_list = [r for r in regions.split(";") if r]
    if any(not re.fullmatch(r"\d+,\d+,\d+,\d+", r) for r in region_list):
        raise HTTPException(400, "Bad region format")
    name = Path(file.filename or "upload").name
    ext = Path(name).suffix.lower()
    if ext not in IMAGE_EXT | VIDEO_EXT:
        raise HTTPException(400, f"Unsupported type {ext}")

    if batch:
        if not re.fullmatch(r"[a-zA-Z0-9_-]{1,32}", batch):
            raise HTTPException(400, "Bad batch id")
        job = batch
    else:
        job = uuid.uuid4().hex[:8]

    out_dir = OUT / job
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / name
        src.write_bytes(file.file.read())
        try:
            result = clean(src, out_dir, Path(tmp) / "work", region_list or None)
        except Exception as e:
            raise HTTPException(500, str(e)) from e

    result["batch"] = job
    result["url"] = f"/files/{job}/{result['output']}"
    result["zip_url"] = f"/api/batch/{job}/zip"
    result["kind"] = "video" if ext in VIDEO_EXT else "image"
    return result


@app.get("/api/batch/{batch}/zip")
def batch_zip(batch: str) -> StreamingResponse:
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,32}", batch):
        raise HTTPException(400, "Bad batch id")
    folder = (OUT / batch).resolve()
    if OUT.resolve() not in folder.parents or not folder.is_dir():
        raise HTTPException(404, "Batch not found")
    files_list = sorted(p for p in folder.iterdir() if p.is_file())
    if not files_list:
        raise HTTPException(404, "No files in batch")

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files_list:
            zf.write(f, arcname=f"{batch}/{f.name}")
    buf.seek(0)
    headers = {"Content-Disposition": f'attachment; filename="{batch}.zip"'}
    return StreamingResponse(buf, media_type="application/zip", headers=headers)


@app.get("/files/{job}/{name}")
def files(job: str, name: str) -> FileResponse:
    p = (OUT / job / name).resolve()
    if OUT.resolve() not in p.parents or not p.exists():
        raise HTTPException(404)
    return FileResponse(p, filename=name)
