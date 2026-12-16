# Khâu 1 — Quy tắc Viết Kịch bản ngắn (JSON)

Mục tiêu: Viết kịch bản **45–55 giây** (~155–175 từ tiếng Việt) ấm áp, dễ hiểu, có chiều sâu thực tế và xuất thẳng ra cấu trúc `.json` để máy tự động sản xuất.

## 1. Cấu trúc 5 cảnh chuẩn cho 1 video kiến thức
1. **Cảnh 1 — Mở màn (`layout: "hook_stat"`):** Đánh thẳng vào hiểu lầm phổ biến hoặc câu hỏi lớn nhất của người mới trong 3 giây đầu. Không rào đón dài dòng.
2. **Cảnh 2 — Trục kiến thức chính (`grid_4` hoặc `flow_steps`):** Trình bày đúng 3–4 ý cốt lõi, ngắn gọn, có thứ tự logic.
3. **Cảnh 3 — Điểm nhấn thực chiến (`compare_rows` hoặc `compare_cols`):** So sánh đúng/sai, ưu điểm/rủi ro, hoặc cách chọn theo giai đoạn.
4. **Cảnh 4 — Câu chốt ấm áp (`layout: "warm_text"`, `hideCaption: true`):** 1–2 câu nói thật, chậm lại, tạo sự đồng cảm và tin tưởng.
5. **Cảnh 5 — Kêu gọi tương tác rõ ràng (`layout: "cta_choice"`, `hideCaption: true`):** Đưa đúng 2 lựa chọn cụ thể (1 hoặc 2) để người xem dễ bình luận + gợi mở tập sau.

## 2. Luật viết lời thoại (Voice-First)
- **Tổng độ dài:** Bắt buộc nằm trong khoảng **155 – 175 từ** (khi đọc tốc độ `0.97×` kèm khoảng nghỉ sẽ vừa đẹp **46 – 53 giây**).
- **Câu đầy đủ, tự nhiên:** Viết thành câu trọn vẹn có dấu phẩy, dấu chấm rõ ràng để giọng AI đọc có nhịp thở; không cắt vụn từng cụm 3–4 từ.
- **0% bịa số liệu, 0% sáo rỗng:** Không bịa con số thống kê chưa kiểm chứng, không dùng lời hứa phóng đại kiểu "làm giàu nhanh".
- **Giải thích thuật ngữ:** Nếu bắt buộc dùng từ tiếng Anh chuyên ngành, kèm ngay 1 cụm giải thích tiếng Việt dễ hiểu.

## 3. Khớp tuyệt đối giữa lời thoại và thẻ hình
- Ở Cảnh 4 (`warm_text`) và Cảnh 5 (`cta_choice`): đặt `"hideCaption": true` để không bị lặp chữ giữa thẻ lớn và phụ đề bên dưới.
- Ở Cảnh 5 (`cta_choice`): nếu lời thoại nói *"bình luận số 1 hoặc số 2"*, phải nói rõ số 1 là gì, số 2 là gì khớp với thẻ trên màn hình.
- Tham khảo cấu trúc trường dữ liệu đầy đủ tại `examples/sample_episode.json`.
