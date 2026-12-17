# Studio Master - Sổ tay video giải toán dọc 9:16

Framework dùng chung cho mọi dạng toán phổ thông (hình học 3D, Oxyz, hình phẳng, hàm số, tích phân,
đại số, xác suất, toán thực tế). Khung 1080x1920, 60fps, nền Pastel Editorial Light.

## Quy tắc làm việc
- Được phép xem chữ ký hàm `studio_core/` nếu gặp lỗi tham số, chỉ không sửa code trong `studio_core/`
  (trừ khi có lỗi framework thực sự). Bảng chữ ký chính xác nằm ở mục "Chữ ký hàm" bên dưới.
- Mỗi bài mới CHỈ tạo 1 file `lessons/<ten_bai>.py`: `from manim import *` + `from studio_core import *`,
  khai báo `SEGMENTS = [("id", "lời thoại"), ...]` và 1 lớp kế thừa `StudioMathScene`.
- Chỉ build bằng `build.py`, không gọi `manim` trực tiếp (build.py sinh TTS + đặt biến môi trường).

## API nhanh (studio_core)
- `theme`: màu `BG, TEXT_MAIN, TEXT_SUB, NOTE_GRAY, HAIRLINE, BLUE/ORANGE/PURPLE/PINK(+_FILL, _FILL_OPACITY), TEAL, AMBER, ANS_BG, ANS_BORDER`;
  vùng `Z1_HEADER, Z2_STAGE, Z3_SOLUTION, Z4_BOTTOM_SAFE`, `LEFT_COL_X, MAX_ROW_W`.
- `typography`: `use_serif_text()` (chữ Việt serif Latin Modern như LaTeX), `make_paragraph([...])` (đoạn văn tự xuống dòng),
  `make_title("Sentence case")`, `make_step_label("Bước 2 · ...")`, `make_pin_note([...])`,
  `make_inline_row([("t","chữ",c),("m",r"LaTeX",c)])`, `layout_left_column`, `align_equation_chain`,
  `make_box` (câu hỏi / chốt bước / đáp án).
- `math_kit`: `labeled_dot, studio_right_angle, studio_angle, dimension_brace, equal_ticks`,
  `AxonometricProjector` (`p, cuboid, wireframe, face, shadow, ellipse, circle_edges, axes_xyz`), `lerp_points`,
  `studio_axes, smooth_curve, sweeping_integral_area, moving_point_with_projections`, `pulse, flash_edge`.
- `base_scene`: `self.speak(seg_id, *anims, pause=0.32|0.72)`, `self.assert_layout_safe(mob, "vung1..4", name)`,
  `self.mark_qa(tag)`. Pause 0.72 khi chuyển bước/hồi và trước đáp án cuối.

## Quy trình bắt buộc cho MỌI video
1. Viết `lessons/<ten_bai>.py` đủ 5 hồi; đặt `self.mark_qa(...)` cuối mỗi Hồi/Bước và gọi
   `self.assert_layout_safe(...)` cho mọi nhóm Vùng 3.
2. Chạy `python build.py lessons/<ten_bai>.py --qa`.
3. Mở xem TẤT CẢ ảnh `assets/<ten_bai>/qa_*.png`, kiểm 5 tiêu chí:
   (a) chữ-LaTeX thẳng baseline, không nhấp nhô;
   (b) toàn bộ Vùng 3 thẳng một trục lề trái `LEFT_COL_X`;
   (c) hình vẽ/nhãn đỉnh không đè nhau, nét khuất đứt mảnh đẹp;
   (d) watermark `GA TOÁN HỌC - pca` đủ dấu, chữ phẳng mờ, không bị đè;
   (e) không có `Circumscribe` hay card AI;
   (f) header đúng phong cách sách in (Sentence case 1 màu, nhãn bước xám, kẻ mảnh), không dải "|", mỗi dòng ≤ 2 màu.
   Có dù chỉ 1 lỗi thẩm mỹ nhỏ -> sửa file lesson, chạy lại `--qa` đến khi 10/10.
4. QA đạt 10/10 -> `python build.py lessons/<ten_bai>.py --final` (xuất `output/<ten_bai>_final.mp4`),
   commit + push lên GitHub, báo cáo thông số video (đường dẫn, thời lượng, độ phân giải, fps, bitrate, dung lượng).

## Luật bắt buộc bổ sung
- Sau khi push bản `--final` lên GitHub xong, LUÔN dán trực tiếp 2 đường link đầy đủ ở cuối báo cáo để người dùng bấm tải ngay trên điện thoại (`build.py --final` đã in sẵn):
  * Tải 1 chạm: `https://github.com/<owner>/<repo>/raw/<branch>/output/<ten_bai>_final.mp4`
  * Mở thư mục: `https://github.com/<owner>/<repo>/tree/<branch>/output`
- Chống lỗi biên dịch LaTeX: TUYỆT ĐỐI KHÔNG gõ tiếng Việt có dấu bên trong `\text{...}` của `MathTex`; chỉ dùng ký hiệu không dấu (như `S_{th}`, `S_{tr}`) hoặc tách chữ tiếng Việt sang `Text` trong `make_inline_row`.

## Phong cách trình bày: sách in Toán tối giản (không "template AI")
Mục tiêu: như thầy giáo viết bảng/sách in, không phải slide quảng cáo.
1. **Header**
   - Tiêu đề Sentence case (chỉ viết hoa chữ đầu và tên riêng), 1 màu mực `#1E293B` duy nhất, ngắn 4-6 chữ,
     căn lề trái `LEFT_COL_X`, chừa thoáng 2 bên. CẤM ALL CAPS, CẤM ghép 2 màu, CẤM dấu "&" / dấu ":" nối 2 vế.
   - Nhãn bước siêu nhỏ màu xám `#64748B` ngay trên tiêu đề nếu cần (`make_step_label`), vd "Bước 2 · Hàm độ cao";
     đổi nhãn bằng `FadeOut(cũ), FadeIn(mới)` khi chuyển hồi/bước. Tiêu đề giữ nguyên cả video.
   - 1 đường kẻ ngang mảnh `#CBD5E1` (đã có sẵn trong `make_title`) tách header với hình vẽ.
2. **Không còn dải tóm tắt kiểu "A | B | C | D"** (`make_strip_summary` đã bị xóa).
   - Không nhồi nhiều điều kiện/ký hiệu nhiều màu lên một thanh ngang.
   - Dữ kiện đã thể hiện trên hình vẽ thì KHÔNG lặp lại thành chữ phía trên.
   - Nếu thật sự cần ghim 1 ràng buộc cốt lõi: `make_pin_note` - 1 cụm tự nhiên tối đa 7-8 chữ (mỗi phần "m" tính 1 chữ),
     1 màu xám đậm `#475569`, căn lề trái, cách mép ít nhất 80px (hàm tự báo lỗi nếu vượt).
3. **Watermark tinh gọn**: nhãn `GA TOÁN HỌC - pca` góc trên phải là chữ phẳng nhỏ, mảnh, không khung pill, opacity 0.5;
   logo chìm giữa khung opacity 0.03 (khoảng 0.025-0.035) để không cắt nét công thức. Không tự ý tăng lại.
4. **Màu chữ & văn phong**
   - Không pha 3-4 màu trong cùng 1 dòng; tối đa mực chính + 1 màu nhấn. Mỗi bước chỉ nhấn màu cho đúng 1 đối tượng
     đang giảng (trùng màu với đối tượng đó trên hình); phần còn lại dùng mực `#1E293B`.
   - Viết như câu trên bảng: "Ta có a = 5, b = 3 nên c = 4", "Thay x = ±4 được ...", "Vậy d ≈ 0,88 m".
     Tránh gạch ý "•" cộc lốc liên tiếp, tránh dòng tiêu đề bước màu teal lặp lại trong Vùng 3 (đã có nhãn bước ở header).
   - CTA và chữ phụ dùng `TEXT_SUB`, kết câu bằng dấu chấm, không dồn dấu "!".

## Cấu trúc & chuyển động bài giảng
1. **Trích đề nguyên văn** (Hồi 1): gõ lại toàn văn đề bằng `make_paragraph` (chia 1-2 trang trong vùng `"vung2_3"`),
   hiện bằng `Write`, rồi đọc tới đâu làm nổi đoạn đó (các đoạn khác mờ ~0.28). Không dùng ảnh chụp đề.
2. **Tóm tắt đề** (Hồi 2): hình vẽ/bảng ở Vùng 2 + vài câu tóm tắt ngắn ở Vùng 3 + hộp câu hỏi.
3. **Giải** (Hồi 3 theo Bước), **kết luận** (Hồi 4), **đáp số** (Hồi 5).
- Chuyển động "viết mượt": chữ và công thức xuất hiện bằng `Write` (từng nét), nhiều dòng dùng `LaggedStart`;
  chuyển bước bằng `FadeOut(..., shift=UP*0.08)` / `FadeIn(..., shift=UP*0.08)`. Hạn chế `FadeIn` khô cho chữ.
- Mọi con số, tọa độ, phép tính, mũi tên đều viết bằng `MathTex` (kể cả số đơn lẻ trong câu: `M_("5")`).
- Dấu câu sau công thức: đưa vào trong LaTeX (`"5 + 9 = 14."`, `"5{:}"`) để không bị hở khoảng trước dấu.

## Cấm tuyệt đối
`Circumscribe`; `SurroundingRectangle` chạy viền; tiêu đề ALL CAPS 2 màu nối "&"; dải tóm tắt ngăn bằng "|";
watermark dạng pill/khung bo tròn; bọc card từng dòng chữ; `arrange(RIGHT)` giữa `Text` và
`MathTex` (dùng `make_inline_row`); nhét tiếng Việt dài vào `MathTex`; bỏ qua bước xem ảnh QA.

## Ghi chú kỹ thuật
- Cần: manim, edge-tts, ffmpeg, LaTeX (texlive), font Be Vietnam Pro (fallback DejaVu Sans).
- `MATH_RATIO = 1.33` (không phải 1.18) để x-height công thức khớp chữ Be Vietnam Pro.
- Giọng mặc định mới: `rate="+8%"`, `pitch="-2Hz"`, `pause=0.32` (câu thường) và `0.72` (chuyển bước/hồi).
- TTS: nam `vi-VN-NamMinhNeural` (rate `+8%`, pitch `-2Hz`; pause mặc định 0.32s), tuần tự, cache SHA-256 trong `audio/<ten_bai>/` (không commit).
- Dung lượng > 48MB tự nén lại (crf 14, rồi 16/18) để GitHub không từ chối.

## Chữ ký hàm (studio_core)
`theme`: hằng số `BG="#FAF8F4"`, `TEXT_MAIN="#1E293B"`, `TEXT_SUB="#64748B"`, `NOTE_GRAY="#475569"`, `TEAL`, `AMBER`, `ANS_BG`, `ANS_BORDER`, `HAIRLINE`, `GRID`;
`SAFE_X=3.85`, `LEFT_COL_X=-3.78`, `MAX_ROW_W=7.56`; vùng (tuple y_trên, y_dưới):
`Z1_HEADER=(6.08, 7.95)`, `Z2_STAGE=(-0.64, 5.76)`, `Z3_SOLUTION=(-5.76, -0.96)`, `Z4_BOTTOM_SAFE=(-8.0, -5.92)`;
vùng ghép `"vung2_3"=(-5.76, 5.76)` chỉ cho trang toàn văn đề bài;
`resolve_vi_font()`, `build_background()`, `build_watermark()`.

`typography` (`STEP_LABEL_Y=7.12`, `TITLE_Y=6.48`, `HEADER_RULE_Y=6.00`, `PIN_Y=5.50`, `MATH_RATIO=1.33`):
- `make_inline_row(parts, text_size=30, math_size=None, buff=0.13, weight=NORMAL)` - `parts` = list `("t"|"m", nội_dung, màu)` (BẮT BUỘC đủ 3 phần tử)
- `make_title(title)` - 1 chuỗi Sentence case 2-6 chữ, 1 màu `TEXT_MAIN`; trả VGroup(chữ, đường kẻ `HAIRLINE` y=6.00); báo lỗi nếu ALL CAPS
- `make_step_label(label)` - Text 22px `TEXT_SUB` ở y=7.12, căn lề trái
- `layout_left_column(rows, top_y=-1.18, buff=0.30, indent=0.0)` - dòng rộng quá `MAX_ROW_W` tự co chữ
- `align_equation_chain(eq_rows, anchor_sign="=", top_y=None, buff=0.30, math_size=36, color=TEXT_MAIN)`
- `use_serif_text()` - gọi 1 lần ngay sau import; `SERIF_FONT="Latin Modern Roman"`, `MATH_RATIO` đổi thành 1.27
- `make_paragraph(parts, width=MAX_ROW_W, text_size=26, pitch=None, color=TEXT_MAIN, weight=NORMAL, indent=0.0)` -
  `parts` = `("t"|"i"|"b"|"m", nội_dung[, màu])` hoặc `("br",)`; trả VGroup các dòng, lề trái `LEFT_COL_X + indent`
- `make_pin_note(parts)` - `parts` = list `("t"|"m", nội_dung)`, màu bị khóa `NOTE_GRAY`; ≤ 8 chữ; y=5.50, lề trái
- `make_box(content, border_color=TEAL, fill_color="#FFFFFF", fill_opacity=0.94, pad_x=0.35, pad_y=0.22)` - `content` là Mobject (VGroup), căn giữa x=0

`math_kit`:
- `labeled_dot(pos, label, direction=UP+RIGHT, color=TEXT_MAIN, bg_color=BG, buff=0.24, font_size=34)` -> VGroup có `.dot`, `.label`
- `studio_right_angle(line1, line2, length=0.26, color=TEXT_SUB)` - nhận 2 ĐƯỜNG THẲNG (Line), đỉnh = giao điểm
- `studio_angle(line1, line2, label="", radius=0.45, color=ORANGE, font_size=28)`
- `dimension_brace(p1, p2, label_tex, offset=0.32, color=TEXT_SUB, font_size=30)`
- `equal_ticks(p1, p2, count=1, color=TEXT_MAIN, length=0.16, gap=0.09)`
- `AxonometricProjector(origin=(0,0,0), scale=1.0, angle_x=210deg, angle_y=-30deg, ratios=(1,1,1))`: `p(x,y,z)`, `pts`, `edge(a,b,color,hidden)`,
  `wireframe(vertices, edges, hidden_edges=(), color)`, `cuboid(dx,dy,dz,color,fill_color,show_hidden)`, `face(pts3,color,opacity)`,
  `shadow(pts3,opacity)`, `ellipse(center,r,color,plane,fill_color,fill_opacity)`, `circle_edges(center,r,color,plane)`, `axes_xyz(length,color,font_size)`
- `lerp_points(pts_3d, pts_2d, alpha)`
- `studio_axes(x_range, y_range, x_length, y_length)` -> Axes
- `smooth_curve(axes, func, x_min, x_max, color=BLUE, num_points=450)`
- `sweeping_integral_area(axes, f_top, f_bot, a, tracker, color=BLUE_FILL, opacity=0.40)`
- `moving_point_with_projections(axes, func, x_tracker, color=PURPLE)`
- `pulse(mob)`, `flash_edge(mob, color=None)` - trả về Animation (dùng trong `self.speak`)

`base_scene.StudioMathScene`:
- `speak(seg_id, *anims, pause=0.32, max_anim=1.45)` - animation tối đa `max_anim` giây (0.75 x thoại)
- `assert_layout_safe(mob, zone="vung3", name="object")`
- `mark_qa(tag)`

## Luật khóa cứng: push video và vị trí link
- BẮT BUỘC push video: sau khi chạy `--final`, chạy `git add -f output/<ten_bai>_final.mp4`, kiểm tra `git ls-files output/<ten_bai>_final.mp4` có kết quả, rồi mới commit và push lên GitHub.
- BẮT BUỘC vị trí link: DÒNG CUỐI CÙNG của tin nhắn báo cáo kết thúc (sau mọi gạch đầu dòng giải thích) PHẢI in trực tiếp 2 dòng:
  - Tải video 1 chạm: `https://github.com/anhphung2700/math-video-studio/raw/<branch>/output/<ten_bai>_final.mp4`
  - Mở thư mục output: `https://github.com/anhphung2700/math-video-studio/tree/<branch>/output`
- Luật lõi: giọng mặc định `rate="+8%"`, `pitch="-2Hz"`, `pause=0.32`; cấm tuyệt đối tiếng Việt có dấu trong `\text{...}` của `MathTex`.
