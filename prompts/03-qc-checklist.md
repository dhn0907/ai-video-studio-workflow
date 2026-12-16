# Khâu 5 — Bảng Kiểm duyệt Thành phẩm Độc lập (Final QA · Thang 100 điểm)

Mục tiêu: Kiểm duyệt khắt khe cả **hình ảnh, âm thanh, chuyển động lẫn thông số kỹ thuật** trước khi trình Chủ kênh.
**Quy tắc sắt:** Đạt **`≥ 85/100`** và **0 lỗi chặn** trong `prompts/ANTI_PATTERNS.md` mới được đánh **PASS**. Nếu vi phạm bất kỳ luật chặn nào → bắt buộc đánh **FAIL** và trả về Khâu 4 sửa riêng cảnh lỗi.

---

## 1. Bảng chấm điểm 4 tiêu chí (25 điểm / tiêu chí)

### Tiêu chí 1 · Mở đầu, Nhịp kể & Chuyển động (25 điểm)
- [ ] Hook 0–3 giây sắc nét, vào thẳng vấn đề/kết quả, không rào đón.
- [ ] Chuyển động đa dạng có kiểm soát (luân phiên hướng vào cảnh, thẻ vào lệch nhịp, Ken Burns trên ảnh đang đọc, số liệu tự chạy) — không lặp 1 kiểu cứng đơ suốt video.
- [ ] Thời lượng gọn trong khoảng `44 – 56 giây`.

### Tiêu chí 2 · Bố cục, Phụ đề & Vùng an toàn 18% đáy (25 điểm)
- [ ] Mở trực tiếp **Ảnh lưới 9 khung (`qc_sheet.jpg`)** soi bằng mắt: chữ to rõ, không tràn khung, không cắt chữ, không lỗi từ/số mồ côi khi xuống dòng.
- [ ] **Vùng an toàn 18% đáy (`≥ 346px`)** sạch hoàn toàn, không bị giao diện TikTok/Reels/Shorts che.
- [ ] **[LUẬT CHẶN] Soi đủ cả mốc đầu lẫn mốc cuối của cảnh kết:** Tuyệt đối **0 lỗi lặp phụ đề hoặc đè phụ đề lên CTA** ở cảnh chốt ấm (`warm_text`) và cảnh cuối (`cta_choice`).

### Tiêu chí 3 · Hình ảnh thật, Logo thật & Nhận diện (25 điểm)
- [ ] **[LUẬT CHẶN] 0% ký hiệu lười biếng** (`≠`, `✕`, ô chữ thay ảnh) ở những vị trí đặt được ảnh thật / logo thật.
- [ ] Đủ ảnh thật & logo thương hiệu rõ nét, 0% watermark, 0% hình người (trừ khi chủ kênh yêu cầu).
- [ ] Đúng bảng màu & phong cách từ `template/src/theme.ts`.

### Tiêu chí 4 · Âm thanh, Nhạc thật, SFX & Thông số kỹ thuật (25 điểm)
- [ ] **[LUẬT CHẶN]** Giọng đọc rõ ràng, ấm áp, không bị hụt đầu/đuôi câu (không dùng `silenceremove`), phụ đề khớp nhịp từng chữ từ `whisper_words.json`.
- [ ] **[LUẬT CHẶN]** Nhạc nền thật không bản quyền (không dùng nhạc tự tổng hợp bằng code) ở mức rõ ấm + tiếng động phòng thu sạch.
- [ ] **Thông số đo từ FFprobe / EBUR128:**
  - Khung hình `1080×1920` (9:16), `30 fps`, H.264.
  - Chuẩn màu đầy đủ: `pix_fmt=yuv420p`, `color_range=tv`, cả 3 thẻ `color_space=bt709`, `color_transfer=bt709`, `color_primaries=bt709`.
  - Âm lượng tích hợp `-14.0` đến `-15.5 LUFS`, đỉnh (True Peak) ≤ `-1.8 dBFS`.

---

## 2. Kết luận & Bàn giao
- **PASS (`≥ 85/100`, 0 lỗi chặn):** Trình file MP4 Final + `qc_sheet.jpg` + báo cáo điểm 4 tiêu chí cho Chủ kênh duyệt trước khi chuyển sang `workspace/02_finals/`.
- **FAIL (`< 85/100` hoặc dính luật chặn):** Ghi rõ số khung / mốc giây lỗi và trả về Khâu 4 sửa lại.
