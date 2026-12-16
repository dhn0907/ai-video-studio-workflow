# Sổ tay các Lỗi Cấm kỵ (Anti-Patterns · v3.3)

Tổng hợp những lỗi thực tế hay gặp nhất khi sản xuất video ngắn chia sẻ kiến thức bằng AI. Mọi tác nhân AI trong dự án này **bắt buộc tránh 100%**. Nếu vi phạm các mục đánh dấu **[LUẬT CHẶN]**, Final QA bắt buộc đánh **FAIL**.

---

## A. Âm thanh, Giọng đọc & Nhạc nền
1. **[LUẬT CHẶN] CẤM dùng bộ lọc `silenceremove` lên giọng AI (VieNeu-TTS):**
   - *Hậu quả:* Cắt mất phụ âm nhẹ ở đầu từ và nuốt mất đuôi câu ấm áp, gây cảm giác video bị "hụt tiếng".
   - *Cách đúng:* Giữ nguyên 100% đầu ra gốc của VieNeu-TTS, dùng tốc độ thong thả `atempo=0.97` kèm làm mượt đầu/đuôi câu `15ms/25ms` (`afade`) và chèn `0.25s` khoảng lặng đầu video.
2. **CẤM ép tăng tốc giọng đọc (`atempo > 1.02`) để cố nhét nhiều chữ:**
   - *Cách đúng:* Nếu video dài quá 55 giây, hãy **cắt gọn lời thoại về 155–175 từ** chứ không tăng tốc giọng đọc.
3. **CẤM để thoại nói liền tù tì không có khoảng nghỉ:**
   - *Cách đúng:* Chừa khoảng nghỉ `0.35s` giữa các câu trong cùng cảnh và `0.60 – 0.65s` giữa các cảnh.
4. **[LUẬT CHẶN] CẤM dùng nhạc nền tự tổng hợp bằng code (Python/sine wave) thay cho nhạc thật:**
   - *Hậu quả:* Âm thanh giả, đều đều, gây nhàm chán.
   - *Cách đúng:* Chọn nhạc nền thật miễn phí bản quyền đúng cảm xúc (như **Pixabay Music**, `volume ~0.32–0.34`) kết hợp tiếng động phòng thu CC0 (**`wyzowl/sfx-kit`**).

---

## B. Hình ảnh, Bố cục, Phụ đề & Chuyển động
5. **[LUẬT CHẶN] CẤM dùng ô chữ/ký hiệu lười biếng (`≠`, `✕`, ô chữ trơ trọi) ở nơi đặt được ảnh thật hoặc logo thật:**
   - *Cách đúng:* Luôn chuẩn bị ảnh chụp thật / logo thương hiệu thật ở Khâu 3 (Asset Pack), 0% watermark, 0% hình người (trừ khi chủ kênh yêu cầu).
6. **[LUẬT CHẶN] CẤM lặp chữ hoặc đè phụ đề lên CTA ở cảnh cuối:**
   - *Hậu quả:* Phụ đề câu dẫn đè thẳng lên dòng kêu gọi bình luận ở cuối video.
   - *Cách đúng:* Tách khung thời gian sạch sẽ (CTA chỉ xuất hiện **sau khi** phụ đề câu dẫn kết thúc hẳn), bật `hideCaption: true` cho cảnh chốt ấm (`warm_text`) và câu CTA cuối. **Final QA bắt buộc soi cả mốc đầu lẫn mốc cuối của cảnh kết.**
7. **CẤM để từ/số mồ côi khi xuống dòng phụ đề:**
   - *Cách đúng:* Khi chia 2 dòng phụ đề, không bao giờ để 1 con số đứng lẻ ở cuối dòng 1 (ví dụ `"Tập 2"` phải đi cùng nhau). Ưu tiên chạy phụ đề sáng từng chữ từ mốc **Whisper (`whisper_words.json`)**.
8. **CẤM đặt phụ đề sát đáy hoặc nhãn sát đỉnh:**
   - *Cách đúng:* Giữ sạch hoàn toàn **18% vùng an toàn đáy** (`≥ 346px` trên khung 1920px) để không bị che bởi chữ/nút của TikTok, Reels, Shorts.
9. **[LUẬT CHẶN] CẤM lặp 1 kiểu chuyển động cứng đơ suốt toàn bộ video:**
   - *Cách đúng:* Đa dạng hóa chuyển động có kiểm soát (luân phiên hướng vào cảnh, thẻ vào lệch nhịp, phóng nhẹ Ken Burns trên ảnh đang nhắc tới, số liệu tự chạy) nhưng vẫn giữ sự gọn mắt, không rối.
10. **CẤM ép chuyển cảnh máy móc 2–3 giây/lần:**
    - *Cách đúng:* Thiết kế theo giọng đọc (**Voice-First**). Các cảnh giải thích có thể giữ êm ái **6–10 giây** kèm hiệu ứng bật viền thẻ theo lời đọc.

---

## C. Kịch bản, Quy trình & Hiệu suất
11. **CẤM giữ nguyên văn phong "mùi AI" trong kịch bản:**
    - *Cách đúng:* Lọc bỏ cấu trúc lặp sáo rỗng (*"không chỉ X mà còn Y"*, câu chốt hô hào lên gân, ép bộ 3 giả tạo) theo tinh thần `blader/humanizer`.
12. **CẤM nhồi file nặng không dùng vào `template/public/`:**
    - *Cách đúng:* Chỉ giữ đúng ảnh, SFX, nhạc nền của tập đang dựng để Remotion sao chép nhanh.
13. **CẤM nén lại video 2 lần khi đóng gói FFmpeg:**
    - *Cách đúng:* Xuất H.264 `yuv420p` từ Remotion rồi dùng `-c:v copy` kèm `h264_metadata` gắn đủ 3 thẻ màu `bt709` và cân âm lượng `-14.5 LUFS / -2.0 dBFS` trong ~3 giây.
14. **[LUẬT CHẶN] CẤM kiểm lỗi qua loa / chấm điểm nương tay:**
    - *Cách đúng:* Final QA phải mở trực tiếp **Ảnh lưới 9 khung (`3×3`)** (có đủ mốc đầu & cuối cảnh kết), kiểm tra đối chiếu mã nguồn & thông số FFprobe; vi phạm bất kỳ **[LUẬT CHẶN]** nào phải đánh **FAIL** và trả về sửa ngay.
