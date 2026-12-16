# Khâu 0.2 — Học phong cách từ 3–5 Video mẫu (Style Extractor)

Mục tiêu: Khi người dùng thả 3–5 video đúng gu vào `workspace/reference-videos/`, AI phân tích thực tế để **tự điều chỉnh `template/src/theme.ts`** và tốc độ đọc giọng cho khớp phong cách mong muốn.

## Quy trình thực hiện
1. Chạy lệnh trích xuất ảnh lưới & thông số từ các video mẫu:
   ```bash
   python pipeline/extract_style_frames.py
   ```
   Lệnh này sẽ tạo ra 1 tấm ảnh lưới `style_sheet_<ten-video>.jpg` cho từng video mẫu trong `workspace/01_drafts/_style_analysis/` kèm thời lượng và nhịp âm thanh.
2. Mở các tấm ảnh lưới vừa trích để quan sát và rút ra **5 thông số phong cách**:
   - **Màu nền (`bg`) & kiểu nền:** Tối sâu (`#131418`), xanh than (`#0F172A`), hay sáng sạch (`#F8FAFC`)? Có lưới ô ly nhẹ (`showGrid: true/false`) không?
   - **Màu thẻ nội dung (`cardBg`) & chữ (`inkDark` / `inkLight`):** Độ tương phản giữa thẻ và nền.
   - **Màu nhấn chính (`accent`):** Đúng **1 màu nhấn chủ đạo** xuyên suốt video (ví dụ: Vàng hổ phách `#F59E0B`, Xanh dương `#3B82F6`, hoặc Ngọc lục bảo `#10B981`).
   - **Bo góc & Nhịp chuyển cảnh:** Chuyển cảnh êm ái (fade 12 khung hình) hay nhanh gọn (8 khung hình)?
   - **Tốc độ giọng đọc (`voiceSpeed`):** Đọc thong thả ấm áp (`0.95 – 0.98`), vừa phải (`1.00`), hay nhanh gọn (`1.03`)?
3. Đề xuất bảng thay đổi cụ thể cho `template/src/theme.ts` và chờ người dùng **Duyệt**.
4. Sau khi người dùng duyệt, cập nhật thẳng vào `template/src/theme.ts` và ghi chú lại tốc độ giọng vào `workspace/channel-profile.md`.
