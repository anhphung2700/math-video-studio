# math-video-studio

## Build khi máy local bị chặn mạng (Antigravity...)

Nếu `build.py` không chạy được vì thiếu manim/ffmpeg/LaTeX hoặc không có mạng ra `pypi.org`, `apt`, `speech.platform.bing.com`,
dùng GitHub Actions (`.github/workflows/build-lesson.yml`); máy local chỉ cần push được lên GitHub.

1. Kiểm tra máy: `bash scripts/setup_env.sh`
2. Viết `lessons/<ten_bai>.py`, rồi `git push`. Actions tự chạy `--qa` và đẩy ảnh vào `assets/<ten_bai>/qa_*.png`.
3. Xem hết ảnh QA, sửa lesson, push lại đến khi sạch.
4. Xuất video: commit với "[final]" trong message, vd `git commit -m "tau luon [final]"`, hoặc tab Actions → Build lesson → Run workflow.
5. Video: `https://github.com/anhphung2700/math-video-studio/raw/<branch>/output/<ten_bai>_final.mp4`

Commit chứa `[skip build]` sẽ bỏ qua build. Bot CI không tự kích hoạt lại chính nó.
