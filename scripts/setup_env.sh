#!/usr/bin/env bash
# Kiểm tra & cài môi trường build. Chạy: bash scripts/setup_env.sh
# Nếu máy bị chặn mạng (chỉ truy cập github.com) -> dùng GitHub Actions (xem README).
set -u
missing=0
chk() { if command -v "$1" >/dev/null 2>&1; then echo "OK      $1"; else echo "THIẾU   $1"; missing=1; fi; }
for c in python3 ffmpeg ffprobe pdflatex dvisvgm manim edge-tts; do chk "$c"; done
fc-list 2>/dev/null | grep -qi "Latin Modern Roman" && echo "OK      font Latin Modern Roman" || { echo "THIẾU   font Latin Modern Roman"; missing=1; }

if [ "$missing" = 0 ]; then echo "Môi trường đủ. Build: python build.py lessons/<ten>.py --qa"; exit 0; fi

echo; echo "Thử cài tự động..."
if timeout 15 curl -sI https://pypi.org >/dev/null 2>&1; then
  command -v apt-get >/dev/null && sudo apt-get update && sudo apt-get install -y ffmpeg fonts-lmodern \
    texlive-latex-extra texlive-fonts-extra texlive-science dvisvgm libcairo2-dev libpango1.0-dev pkg-config
  pip install -r requirements.txt
  echo "Chạy lại script để kiểm tra."
else
  cat <<MSG
Không có mạng tới pypi.org / apt mirror (máy này chỉ vào được github.com).
=> Đừng cài local. Hãy build bằng GitHub Actions:
   1. Viết lessons/<ten_bai>.py, commit + push.
   2. Actions tự chạy --qa (ảnh QA vào assets/<ten_bai>/).
   3. Muốn xuất video: commit message có "[final]" (hoặc Actions > Build lesson > Run workflow).
   4. Video nằm ở output/<ten_bai>_final.mp4 trên GitHub.
MSG
  exit 1
fi
