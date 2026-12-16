"""
extract_style_frames.py — Trích Ảnh lưới 9 khung & thông số từ 3–5 video mẫu
trong workspace/reference-videos/ để AI học gu màu sắc, bố cục và nhịp dựng.

Cách dùng:
  python pipeline/extract_style_frames.py
"""

import os
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REF_DIR = REPO_ROOT / "workspace" / "reference-videos"
OUT_DIR = REPO_ROOT / "workspace" / "01_drafts" / "_style_analysis"


def find_bin(env_key: str, candidates: list[str]) -> str:
    env_val = os.environ.get(env_key)
    if env_val and Path(env_val).exists():
        return env_val
    for name in candidates:
        found = shutil.which(name)
        if found:
            return found
    raise FileNotFoundError(f"Không tìm thấy {candidates[0]} trong PATH hoặc {env_key}.")


def main() -> None:
    ffmpeg = find_bin("FFMPEG_PATH", ["ffmpeg", "ffmpeg.exe"])
    ffprobe = find_bin("FFPROBE_PATH", ["ffprobe", "ffprobe.exe"])

    videos = sorted(
        p for p in REF_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in {".mp4", ".mov", ".mkv", ".webm"}
    )
    if not videos:
        print(f"Chưa thấy video mẫu nào trong {REF_DIR}. Hãy thả 3–5 video mẫu vào đó rồi chạy lại.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for vid in videos:
        dur_p = subprocess.run(
            [ffprobe, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(vid)],
            capture_output=True, text=True, check=True,
        )
        dur = max(1.0, float(dur_p.stdout.strip()))
        fps_sample = 9.0 / dur
        sheet = OUT_DIR / f"style_sheet_{vid.stem}.jpg"
        subprocess.run([
            ffmpeg, "-y", "-i", str(vid),
            "-vf", f"fps={fps_sample:.4f},scale=360:-1,tile=3x3",
            "-frames:v", "1", "-q:v", "3", str(sheet),
        ], capture_output=True, check=True)
        print(f"Đã trích {sheet.name} (thời lượng gốc: {dur:.1f}s)")


if __name__ == "__main__":
    main()
