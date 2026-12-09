# Image Watermark Remove (Docker)

Công cụ chạy hoàn toàn local bằng Docker để xoá watermark nhìn thấy trên ảnh và video AI (Gemini sparkle, Sora, Veo, Kling, Seedance, Hailuo…) đồng thời xoá metadata nhận diện AI (C2PA, EXIF, XMP, IPTC).

## Tính năng chính

* **Xoá watermark nhìn thấy:**
  * Ảnh Gemini: ưu tiên dùng `@pilio/gemini-watermark-remover` (Reverse Alpha Blending, giữ nguyên pixel gốc không hao ảnh). Nếu ảnh đã bị resize hoặc nén làm lệch vị trí chuẩn, tự động chuyển sang `remove-ai-watermarks` với model inpaint `MI-GAN`.
  * Video AI (Sora, Veo, Kling, Seedance, Hailuo…): dùng `remove-ai-watermarks video all`.
  * Hỗ trợ **khoanh vùng thủ công** trên giao diện web nếu watermark nằm ở vị trí không chuẩn.
* **Xoá metadata AI:** loại bỏ C2PA, EXIF, XMP, IPTC và các thẻ đánh dấu AI trên cả ảnh và video.
* **Xử lý hàng loạt theo hàng chờ:** chọn hoặc kéo thả nhiều file cùng lúc; ứng dụng tự xếp hàng chờ xử lý lần lượt từng file một để không quá tải máy, lưu toàn bộ kết quả vào chung 1 thư mục (`output/batch_.../`) và cho phép bấm **Tải tất cả (.zip)** về 1 thư mục.
* **100% local, không cần GPU:** chạy trực tiếp bằng CPU trên macOS (Intel / Apple Silicon), Linux và Windows có Docker.

## Yêu cầu

* Đã cài sẵn [Docker Desktop](https://www.docker.com/products/docker-desktop/) (hoặc Docker Engine + Docker Compose).

## Hướng dẫn cài đặt và chạy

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

4. Kéo thả một hoặc nhiều ảnh/video vào giao diện:
   * Máy sẽ tự động xử lý lần lượt từng file.
   * Toàn bộ file kết quả của mỗi đợt được lưu sẵn vào cùng 1 thư mục trong `./output/batch_<thời_gian>/`.
   * Bấm **Tải tất cả (.zip)** để tải trọn bộ về 1 thư mục, hoặc bấm **Tải file này** cho từng ảnh.
   * Nếu ảnh vẫn còn sót watermark, bấm **Chọn vùng thủ công**, kéo chuột khoanh vùng và bấm **Xoá vùng đã chọn**.

5. Dừng ứng dụng:

```bash
docker compose down
```

## Lưu ý

* Công cụ này **không** xoá watermark ẩn trong pixel (như SynthID), vì phần đó yêu cầu GPU NVIDIA CUDA.
* Chỉ sử dụng cho nội dung do chính bạn tạo ra và tuân thủ quy định pháp luật tại nơi bạn sinh sống.

## Nguồn thư viện

* [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) (Apache 2.0)
* [GargantuaX/gemini-watermark-remover](https://github.com/GargantuaX/gemini-watermark-remover) (MIT)
