# Studio Master - Sổ tay video giải toán dọc 9:16

Framework dùng chung cho mọi dạng toán phổ thông (hình học 3D, Oxyz, hình phẳng, hàm số, tích phân,
đại số, xác suất, toán thực tế). Khung 1080x1920, 60fps, nền Pastel Editorial Light.

## Quy tắc làm việc
- KHÔNG đọc lại hay sửa `studio_core/` trừ khi có lỗi framework (API nằm ở bảng dưới).
- Mỗi bài mới CHỈ tạo 1 file `lessons/<ten_bai>.py`: `from manim import *` + `from studio_core import *`,
  khai báo `SEGMENTS = [("id", "lời thoại"), ...]` và 1 lớp kế thừa `StudioMathScene`.
- Chỉ build bằng `build.py`, không gọi `manim` trực tiếp (build.py sinh TTS + đặt biến môi trường).

## API nhanh (studio_core)
- `theme`: màu `BG, BLUE/ORANGE/PURPLE/PINK(+_FILL, _FILL_OPACITY), TEAL, AMBER, ANS_BG, ANS_BORDER`;
  vùng `Z1_HEADER, Z2_STAGE, Z3_SOLUTION, Z4_BOTTOM_SAFE`, `LEFT_COL_X, MAX_ROW_W`.
- `typography`: `make_title`, `make_inline_row([("t","chữ",c),("m",r"LaTeX",c)])`, `layout_left_column`,
  `align_equation_chain`, `make_strip_summary` (Hồi 3, y=5.42), `make_box` (câu hỏi / chốt bước / đáp án).
- `math_kit`: `labeled_dot, studio_right_angle, studio_angle, dimension_brace, equal_ticks`,
  `AxonometricProjector` (`p, cuboid, wireframe, face, shadow, ellipse, circle_edges, axes_xyz`), `lerp_points`,
  `studio_axes, smooth_curve, sweeping_integral_area, moving_point_with_projections`, `pulse, flash_edge`.
- `base_scene`: `self.speak(seg_id, *anims, pause=0.38|0.85)`, `self.assert_layout_safe(mob, "vung1..4", name)`,
  `self.mark_qa(tag)`. Pause 0.85 khi chuyển bước/hồi và trước đáp án cuối.

## Quy trình bắt buộc cho MỌI video
1. Viết `lessons/<ten_bai>.py` đủ 5 hồi; đặt `self.mark_qa(...)` cuối mỗi Hồi/Bước và gọi
   `self.assert_layout_safe(...)` cho mọi nhóm Vùng 3.
2. Chạy `python build.py lessons/<ten_bai>.py --qa`.
3. Mở xem TẤT CẢ ảnh `assets/<ten_bai>/qa_*.png`, kiểm 5 tiêu chí:
   (a) chữ-LaTeX thẳng baseline, không nhấp nhô;
   (b) toàn bộ Vùng 3 thẳng một trục lề trái `LEFT_COL_X`;
   (c) hình vẽ/nhãn đỉnh không đè nhau, nét khuất đứt mảnh đẹp;
   (d) watermark `GA TOÁN HỌC - pca` đủ dấu và không bị đè;
   (e) không có `Circumscribe` hay card AI.
   Có dù chỉ 1 lỗi thẩm mỹ nhỏ -> sửa file lesson, chạy lại `--qa` đến khi 10/10.
4. QA đạt 10/10 -> `python build.py lessons/<ten_bai>.py --final` (xuất `output/<ten_bai>_final.mp4`),
   commit + push lên GitHub, báo cáo thông số video (đường dẫn, thời lượng, độ phân giải, fps, bitrate, dung lượng).

## Cấm tuyệt đối
`Circumscribe`; `SurroundingRectangle` chạy viền; bọc card từng dòng chữ; `arrange(RIGHT)` giữa `Text` và
`MathTex` (dùng `make_inline_row`); nhét tiếng Việt dài vào `MathTex`; bỏ qua bước xem ảnh QA.

## Ghi chú kỹ thuật
- Cần: manim, edge-tts, ffmpeg, LaTeX (texlive), font Be Vietnam Pro (fallback DejaVu Sans).
- `MATH_RATIO = 1.33` (không phải 1.18) để x-height công thức khớp chữ Be Vietnam Pro.
- TTS: nam `vi-VN-NamMinhNeural`, tuần tự, cache SHA-256 trong `audio/<ten_bai>/` (không commit).
- Dung lượng > 48MB tự nén lại (crf 14, rồi 16/18) để GitHub không từ chối.
