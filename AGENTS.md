# AGENTS.md — Quy trình Vận hành Xưởng Video Ngắn AI (v3.3)

Tài liệu này là **luật vận hành chung** cho mọi trợ lý AI làm việc trong dự án này. Hãy đọc kỹ trước khi bắt đầu bất kỳ tác vụ nào.

---

## 1. Nguyên tắc cốt lõi
- **Mô hình 2 lớp độc lập (Đội Làm / Maker ↔ Đội Soi / Checker) ở TỪNG KHÂU:** Không bao giờ để cùng một lượt làm vừa viết vừa tự khen đạt. Mọi khâu quan trọng đều có bước phản biện / kiểm duyệt độc lập trước khi trình Chủ kênh.
- **2 ngăn an toàn:**
  - `workspace/01_drafts/` — Khu vực tự do tạo nháp, sửa lỗi, xuất thử.
  - `workspace/02_finals/` — **Chỉ chuyển file sang đây khi Chủ kênh xác nhận chốt duyệt.** Tuyệt đối không tự ý xóa file cũ của người dùng.
- **Tôn trọng luật chống sai:** Bắt buộc tuân thủ `prompts/ANTI_PATTERNS.md` ở mọi khâu.

---

## 2. Khâu 0 · Khởi tạo kênh (Chỉ làm 1 lần khi `workspace/channel-profile.md` chưa tồn tại)
1. **Phỏng vấn hiểu gu (Grill-me):** Đọc `prompts/00-onboarding-interview.md`, hỏi ngắn gọn người dùng để lập hồ sơ kênh và lưu vào `workspace/channel-profile.md`.
2. **Học gu từ 3–5 video mẫu (nếu người dùng có):**
   - Nhờ người dùng thả 3–5 video mẫu vào `workspace/reference-videos/`.
   - Chạy `python pipeline/extract_style_frames.py` để trích ảnh lưới từ các video mẫu.
   - Đọc `prompts/00b-style-extractor.md`, phân tích màu sắc/bố cục/nhịp dựng và đề xuất cập nhật `template/src/theme.ts`.
   - **Cổng duyệt Khởi tạo:** Chờ người dùng duyệt phong cách trước khi sản xuất.
3. **Hoạch định chuỗi tập (Series):** Nếu người dùng muốn làm cả chuỗi nhiều tập, đọc `prompts/00c-series-planner.md` để lập lộ trình 5–10 tập liền mạch và chờ duyệt.

---

## 3. Quy trình 6 Khâu Sản Xuất Chuẩn (v3.3)

### Khâu 1 · Nghiên cứu & Chốt phong cách *(Researcher + Director ↔ Critic)*
- Nghiên cứu chủ đề, thị hiếu người xem, gom số liệu/bằng chứng thật đúng lĩnh vực (khuyên dùng thêm bộ kỹ năng chiến lược từ `coreyhaines31/marketingskills` nếu đã cài).
- Đề xuất góc tiếp cận & phong cách hình ảnh khớp hồ sơ kênh; với phong cách mới cần trình ảnh minh họa 9:16.
- **Critic** phản biện độc lập tính thực tế & độ hấp dẫn trước khi trình **Cổng duyệt #1**.

### Khâu 2 · Viết kịch bản & Khử mùi văn AI *(Director ↔ Critic)*
- Đọc `workspace/channel-profile.md`, `prompts/01-script-rules.md` và `prompts/ANTI_PATTERNS.md`.
- Viết kịch bản ~155–175 từ (~46–53 giây đọc ấm áp, không hối thúc) thành file `.json` lưu trong `workspace/01_drafts/<ten-tap>/`.
- **Bắt buộc khử mùi văn AI** (tham chiếu nguyên tắc `blader/humanizer`): bỏ cấu trúc lặp sáo rỗng ("không chỉ X mà còn Y", câu chốt lên gân giả tạo), đọc tự nhiên như người thật nói chuyện.
- **Critic** đọc `prompts/02-critic-review.md`, kiểm độc lập từng câu, chấm đạt `≥ 85/100` mới trình **Cổng duyệt #2**.

### Khâu 3 · Phòng Đạo cụ & Tư liệu — Chuẩn bị 100% Asset Pack *(Asset Producer ↔ Asset QA)*
- Đọc `prompts/02b-asset-pack-checklist.md` và lập bảng kiểm kê `asset_manifest.json` chuẩn bị đủ 100% tài nguyên trước khi dựng:
  1. **Hình ảnh & Logo thật:** Ưu tiên ảnh chụp thật, logo thương hiệu thật, ảnh minh họa sạch (từ Pixabay / Pexels / Unsplash / Pinterest), **0% watermark, 0% hình người (trừ khi chủ kênh yêu cầu), không dùng ô ký hiệu lười biếng (`≠`, `✕`, ô chữ) thay cho ảnh thật**.
  2. **Giọng đọc & Mốc từng chữ Whisper:** Thu giọng **VieNeu-TTS** (tốc độ `0.97×`, **cấm `silenceremove`**) hoặc nhận file giọng thu thật của chủ kênh → **bắt buộc chạy `python pipeline/transcribe_words.py`** (`faster-whisper`) để xuất file `whisper_words.json` đo chính xác mili-giây từng từ.
  3. **Nhạc nền & Tiếng động thật:** Chọn nhạc nền thật miễn phí bản quyền đúng cảm xúc (khuyên dùng **Pixabay Music**, mức âm lượng rõ ấm `~0.32–0.34`, **cấm nhạc máy tự tổng hợp bằng code**) + tiếng động phòng thu CC0 (khuyên dùng **`wyzowl/sfx-kit`**).
- **Asset QA (độc lập):** Soi lưới toàn bộ ảnh + kiểm giọng/nhạc/mốc Whisper. **Chưa đạt 100% Asset QA → Cấm chuyển sang Khâu 4.**

### Khâu 4 · Dựng hình & Đóng gói *(Builder — Mặc định Remotion + Whisper)*
- **Động cơ mặc định cho cả video cơ bản lẫn nâng cao: `Remotion` + mốc từng chữ `Whisper`** (xử lý trọn gói từ video kiến thức nền sáng/tối có **phụ đề chạy sáng từng chữ**, cho tới biểu đồ số liệu động, đồ họa 3D `Three.js` và xuất hàng loạt từ Excel/CSV).
  - *(Tùy chọn bổ trợ: có thể dùng thêm `HyperFrames` cho nhu cầu quay nhanh website-to-video hoặc dựng lại talking-head khi cần).*
- Chạy `python pipeline/run_batch.py --input <file-hoac-thu-muc-json>` hoặc render trực tiếp trong `template/`.
- Đóng gói FFmpeg 1 nhịp (`-c:v copy` + gắn đủ 3 thẻ màu **`bt709`** + cân âm lượng **`-14.5 LUFS` / đỉnh `-2.0 dBFS`**) và tự xuất **Ảnh lưới 9 khung (`qc_sheet.jpg`)**.

### Khâu 5 · Kiểm duyệt Thành phẩm Độc lập *(Final QA)*
- Đọc `prompts/03-qc-checklist.md`.
- Mở trực tiếp `qc_sheet.jpg` (bắt buộc soi **cả mốc đầu lẫn mốc cuối của cảnh kết** để chặn lỗi đè phụ đề/CTA) + kiểm tra thông số kỹ thuật từ `FFprobe/FFmpeg`.
- Chấm thang **100 điểm trên 4 tiêu chí** (`≥ 85/100` mới đạt; nếu vi phạm luật chặn trong `ANTI_PATTERNS.md` → bắt buộc đánh **FAIL** và trả về Khâu 4 sửa riêng cảnh lỗi).
- **Cổng duyệt #3:** Trình file MP4 Final + `qc_sheet.jpg` + báo cáo QC cho Chủ kênh duyệt.

### Khâu 6 · Chốt Phát hành & Tích lũy Kinh nghiệm
- Chỉ khi Chủ kênh bấm **Chốt**:
  - Chép bản Final + kịch bản + báo cáo QC sang `workspace/02_finals/`.
  - Viết sẵn tiêu đề, caption, hashtag và bình luận ghim cho TikTok / Reels / Shorts.
  - Cập nhật bài học mới vào `prompts/ANTI_PATTERNS.md`.
