# Image Watermark Remove (Docker)

[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Node.js](https://img.shields.io/badge/Node.js-22-339933?logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Self-Hosted](https://img.shields.io/badge/Self--Hosted-100%25%20Local-16a34a)](#)

**Language / Ngôn ngữ:** [🇬🇧 English](#english) · [🇻🇳 Tiếng Việt](#tiếng-việt)

> 🚀 **Sponsored by [AnnamNode](https://annamnode.com/)** · B2B GTM Engineering & AI Revenue Automation Partner. We design and run production AI marketing automation, Clay enrichment pipelines, n8n CRM workflows (HubSpot, Salesforce), and server-side conversion tracking for B2B teams worldwide. Learn more at **[annamnode.com](https://annamnode.com/)**.

![Image Watermark Remove Demo (Before & After)](docs/demo.jpg)

---

## English

A **self-hosted Docker web tool** to batch remove visible AI watermarks (**Gemini sparkle, Nano Banana 3, Sora, Veo, Kling, Seedance, Hailuo**) and strip AI provenance metadata (**C2PA, EXIF, XMP, IPTC**) locally on CPU. No GPU required.

### Key Features

* **Visible AI Watermark Removal:**
  * **Gemini Images (Gemini Sparkle):** Uses `@pilio/gemini-watermark-remover` (Reverse Alpha Blending) first for lossless removal. If an image was resized or compressed and no longer matches standard coordinates, it automatically falls back to `remove-ai-watermarks` with the `MI-GAN` inpainting model.
  * **AI Videos (Sora, Veo, Kling, Seedance, Hailuo…):** Automatically detects and removes fixed visible labels using `remove-ai-watermarks video all`.
  * **Manual Region Erase:** Drag to select any custom watermark region directly in the web UI when automatic detection misses non-standard positions.
* **AI Metadata Stripping:** Strips **C2PA**, **EXIF**, **XMP**, **IPTC**, and AI provenance tags from both images and videos.
* **Batch Queue & Single-Folder ZIP Download:** Drag and drop multiple files at once. The app queues and processes them sequentially (one by one) to avoid overloading CPU/RAM, saves all outputs in one folder (`output/batch_.../`), and provides a one-click **Download All (.zip)** button.
* **100% Local & Private:** Runs entirely on your machine via Docker (macOS Intel / Apple Silicon, Linux, Windows). Nothing is uploaded to external servers and no GPU is needed.

### Prerequisites

* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine + Docker Compose).

### Quick Start

1. Clone this repository:

```bash
git clone https://github.com/caodung0712/image-watermark-remove-docker.git
cd image-watermark-remove-docker
```

2. Build and start the container:

```bash
docker compose up -d --build
```

*(The first build takes ~2–3 minutes. On the first image processed with inpainting, the MI-GAN model is downloaded and cached in the `raiw-cache` Docker volume for future runs.)*

3. Open your browser at:

```
http://localhost:8000
```

4. Usage:
   * Drag and drop one or multiple images/videos into the web UI; files are processed sequentially.
   * All processed files from a batch are saved together in `./output/batch_<timestamp>/`.
   * Click **Tải tất cả (.zip)** to download the entire batch as a single ZIP folder, or download files individually.
   * If a watermark remains visible, click **Chọn vùng thủ công** (Manual region select), draw a box over the watermark, and erase it.

5. Stop the container:

```bash
docker compose down
```

### Notes

* This tool focuses on **visible watermarks** and **AI metadata**. It does not remove invisible pixel watermarks (such as SynthID), which require an NVIDIA CUDA GPU.
* Use only on content you own or generated yourself, and comply with applicable local laws.

---

## Tiếng Việt

Công cụ **chạy hoàn toàn local bằng Docker** giúp xoá hàng loạt watermark nhìn thấy trên ảnh và video AI (**Gemini sparkle, Sora, Veo, Kling, Seedance, Hailuo…**) đồng thời xoá sạch metadata nhận diện AI (**C2PA, EXIF, XMP, IPTC**) chỉ bằng CPU, không cần GPU.

### Tính năng chính

* **Xoá watermark nhìn thấy:**
  * **Ảnh Gemini (Gemini Sparkle):** Ưu tiên dùng `@pilio/gemini-watermark-remover` (Reverse Alpha Blending, giữ nguyên pixel gốc không hao ảnh). Nếu ảnh đã bị resize hoặc nén làm lệch vị trí chuẩn, tự động chuyển sang `remove-ai-watermarks` với model inpaint `MI-GAN`.
  * **Video AI (Sora, Veo, Kling, Seedance, Hailuo…):** Tự động phát hiện và xoá nhãn cố định bằng `remove-ai-watermarks video all`.
  * **Khoanh vùng thủ công:** Kéo chuột khoanh trực tiếp trên giao diện web nếu watermark nằm ở vị trí không chuẩn.
* **Xoá metadata nhận diện AI:** Loại bỏ hoàn toàn **C2PA**, **EXIF**, **XMP**, **IPTC** và các thẻ đánh dấu AI trên cả ảnh và video.
* **Xử lý hàng loạt theo hàng chờ:** Kéo thả nhiều file cùng lúc; máy tự xếp hàng chờ xử lý lần lượt từng file một để không quá tải CPU/RAM, gom toàn bộ kết quả vào chung 1 thư mục (`output/batch_.../`) và hỗ trợ bấm **Tải tất cả (.zip)**.
* **100% Local & Riêng tư:** Chạy trực tiếp trên máy của bạn bằng Docker (macOS Intel / Apple Silicon, Linux, Windows), không gửi file lên máy chủ ngoài và không cần GPU.

### Yêu cầu

* Đã cài sẵn [Docker Desktop](https://www.docker.com/products/docker-desktop/) hoặc Docker Engine + Docker Compose.

### Hướng dẫn cài đặt và chạy

1. Clone repository về máy:

```bash
git clone https://github.com/caodung0712/image-watermark-remove-docker.git
cd image-watermark-remove-docker
```

2. Build và khởi chạy container:

```bash
docker compose up -d --build
```

*(Lần build đầu tiên mất khoảng 2 đến 3 phút để tải image và cài thư viện. Lần xử lý đầu tiên sẽ tự tải model MI-GAN vào volume `raiw-cache` để dùng lại cho các lần sau.)*

3. Mở trình duyệt và truy cập:

```
http://localhost:8000
```

4. Sử dụng:
   * Kéo thả một hoặc nhiều ảnh/video vào giao diện; ứng dụng tự xử lý lần lượt từng file.
   * Toàn bộ kết quả của mỗi đợt được lưu sẵn vào cùng 1 thư mục tại `./output/batch_<thời_gian>/`.
   * Bấm **Tải tất cả (.zip)** để tải trọn bộ về 1 thư mục, hoặc bấm **Tải file này** cho từng file.
   * Nếu ảnh vẫn còn sót watermark, bấm **Chọn vùng thủ công**, khoanh vùng và bấm **Xoá vùng đã chọn**.

5. Dừng ứng dụng:

```bash
docker compose down
```

### Lưu ý

* Công cụ này tập trung vào **watermark nhìn thấy** và **metadata AI**, không xoá watermark ẩn trong pixel (như SynthID) vì phần đó yêu cầu GPU NVIDIA CUDA.
* Chỉ sử dụng cho nội dung do chính bạn tạo ra và tuân thủ quy định pháp luật tại nơi bạn sinh sống.

---

## Credits / Nguồn thư viện

* [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) (Apache 2.0)
* [GargantuaX/gemini-watermark-remover](https://github.com/GargantuaX/gemini-watermark-remover) (MIT)

Built & shared by **[AnnamNode](https://annamnode.com/)** · AI Workflow Automation & B2B GTM Engineering.
