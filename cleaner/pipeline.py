"""Pipeline: visible watermark removal + AI metadata stripping.

Images:
  1. gwr (Reverse Alpha Blending, lossless for Gemini sparkle). Used if it applied.
  2. Otherwise raiw `visible --mark auto` (inpaint fill, all known providers).
  3. raiw `metadata --remove` (C2PA, EXIF AI tags, XMP, IPTC, PNG text).
Videos:
  raiw `video all` (stable visible marks + metadata, no invisible regeneration).
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
RAIW = "remove-ai-watermarks"
FILL_BACKEND = "migan"


def _run(cmd: list[str], timeout: int = 1800) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def _tail(p: subprocess.CompletedProcess, n: int = 6) -> str:
    out = (p.stdout + "\n" + p.stderr).strip().splitlines()
    return "\n".join(out[-n:])


def _gwr(src: Path, dst: Path) -> dict:
    p = _run(["gwr", "remove", str(src), "--output", str(dst), "--overwrite", "--json"])
    try:
        meta = json.loads(p.stdout.strip().splitlines()[-1]).get("meta", {})
    except Exception:
        return {"applied": False, "error": _tail(p)}
    # gwr can "apply" a best-effort guess on resized images and land off target.
    # Only trust it when it did not fall back to best-effort mode.
    confident = bool(meta.get("applied")) and not meta.get("bestEffort")
    return {"applied": confident and dst.exists(),
            "position": meta.get("position"), "reason": meta.get("skipReason")}


def clean_image(src: Path, out: Path, work: Path, regions: list[str] | None = None) -> dict:
    steps: list[str] = []
    stage = work / f"stage{src.suffix.lower()}"

    if regions:
        cmd = [RAIW, "erase", str(src), "-o", str(stage), "--backend", FILL_BACKEND, "--keep-metadata"]
        for r in regions:
            cmd += ["--region", r]
        p = _run(cmd)
        if not stage.exists():
            raise RuntimeError(_tail(p, 10))
        steps.append(f"Erased {len(regions)} selected region(s)")
        return _finish(stage, out, steps)

    g = _gwr(src, stage)
    if g["applied"]:
        steps.append(f"Gemini sparkle removed by Reverse Alpha Blending at {g['position']}")
    else:
        stage.unlink(missing_ok=True)
        p = _run([RAIW, "visible", str(src), "-o", str(stage), "--mark", "auto",
                  "--backend", FILL_BACKEND, "--keep-metadata"])
        removed = [l.split(":", 1)[1].strip() for l in p.stdout.splitlines() if "Removed" in l and ":" in l]
        if stage.exists() and removed:
            steps.append("Visible mark removed by inpaint: " + "; ".join(removed))
        else:
            stage.unlink(missing_ok=True)
            shutil.copyfile(src, stage)
            steps.append("No visible watermark detected (if you still see one, select it manually)")
    return _finish(stage, out, steps)


def _finish(stage: Path, out: Path, steps: list[str]) -> dict:
    p = _run([RAIW, "metadata", str(stage), "--remove", "--remove-all", "-o", str(out)])
    if not out.exists():
        shutil.copyfile(stage, out)
    steps.append("Metadata: " + _tail(p, 3).replace("\n", " "))
    return {"steps": steps}


def clean_video(src: Path, out: Path, work: Path) -> dict:
    p = _run([RAIW, "video", "all", str(src), "-o", str(out)], timeout=7200)
    if not out.exists():
        raise RuntimeError(_tail(p, 12))
    return {"steps": [_tail(p, 8)]}


def clean(src: Path, out_dir: Path, work: Path, regions: list[str] | None = None) -> dict:
    ext = src.suffix.lower()
    out = out_dir / f"{src.stem}_clean{ext}"
    work.mkdir(parents=True, exist_ok=True)
    if ext in IMAGE_EXT:
        r = clean_image(src, out, work, regions)
    elif ext in VIDEO_EXT:
        r = clean_video(src, out, work)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    r["output"] = out.name
    return r
