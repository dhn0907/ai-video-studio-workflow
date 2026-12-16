# Khâu 3 — Bảng Kiểm kê Đạo cụ & Tư liệu (Asset Pack & Asset QA)

Mục tiêu: Chuẩn bị **đủ 100% nguyên liệu thật** trước khi mở trình dựng Remotion. **Chưa qua bước Asset QA độc lập → Cấm chuyển sang Khâu 4.**

---

## 1. Danh mục 100% Tài nguyên cần chuẩn bị (`asset_manifest.json`)

### A. Nhóm Hình ảnh (Visual Assets)
- [ ] **Ảnh chụp thật / giao diện thật** khớp từng cảnh trong kịch bản (tìm từ **Pixabay, Pexels, Unsplash** an toàn thương mại; có thể dùng thêm **Pinterest** cho ảnh đặc thù nhưng bắt buộc soi sạch watermark).
- [ ] **Logo thương hiệu thật** (bản vector SVG hoặc PNG sắc nét) khi kịch bản nhắc tới nền tảng/sản phẩm cụ thể.
- [ ] **Ảnh minh họa / 3D riêng** (nếu cần ẩn dụ trực quan như mảnh ghép, biểu tượng trừu tượng).
- [ ] **Tuyệt đối không dùng ô chữ/ký hiệu lười biếng** (`≠`, `✕`, ô số trơ trọi) ở những vị trí hoàn toàn có thể đặt ảnh thật hoặc logo thật.
- [ ] **Không xuất hiện hình người / bàn tay người** (trừ khi hồ sơ kênh yêu cầu rõ).

### B. Nhóm Âm thanh & Mốc thời gian (Audio + Whisper Assets)
- [ ] **Giọng đọc chuẩn:**
  - Dùng **VieNeu-TTS** (48 kHz, tốc độ `0.97×`, **tuyệt đối cấm `silenceremove`**) HOẶC file ghi âm giọng thật của Chủ kênh.
- [ ] **Mốc thời gian từng chữ (`whisper_words.json`):**
  - Chạy `python pipeline/transcribe_words.py <voice_file> <output_json> --model small` để lấy mốc mili-giây từng chữ phục vụ phụ đề chạy sáng từng từ & gắn SFX đúng tích tắc.
- [ ] **Nhạc nền thật miễn phí bản quyền:**
  - Chọn nhạc nền thật đúng cảm xúc từ **Pixabay Music** (hoặc nguồn free hợp lệ), cân mức âm lượng rõ ấm (`volume ~0.32–0.34`, không quá nhỏ như tắt tiếng và không lấn giọng). **Cấm dùng nhạc máy tự tổng hợp bằng code Python.**
- [ ] **Tiếng động (SFX) phòng thu:**
  - Chọn 3–5 tiếng động sạch (chuyển cảnh, bật thẻ, ting điểm nhấn, tiền/chốt số) từ kho CC0 như **`wyzowl/sfx-kit`**.

---

## 2. Cổng kiểm định Asset QA độc lập (Trước khi dựng)
- [ ] Đã ghép toàn bộ ảnh vào 1 tấm lưới `assets_contact_sheet.jpg` và mở soi trực tiếp bằng mắt.
- [ ] Đủ 100% ảnh/logo theo từng cảnh kịch bản, cùng tông sáng/tối với `theme.ts`, 0% watermark, 0% cắt mất chủ thể.
- [ ] Giọng đọc rõ chữ, không mất âm cuối, tổng thời lượng gọn `45–55 giây`, có đủ file `whisper_words.json`.
- [ ] Nhạc nền & SFX là file âm thanh thật, đã xác nhận bằng `ffprobe`.
