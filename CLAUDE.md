# Studio Master - Sổ tay video giải toán dọc 9:16

Framework dùng chung cho mọi dạng toán phổ thông (hình học 3D, Oxyz, hình phẳng, hàm số, tích phân,
đại số, xác suất, toán thực tế). Khung 1080x1920, 60fps, nền Pastel Editorial Light.

## Quy tắc làm việc
- Được phép xem chữ ký hàm `studio_core/` nếu gặp lỗi tham số, chỉ không sửa code trong `studio_core/`
  (trừ khi có lỗi framework thực sự). Bảng chữ ký chính xác nằm ở mục "Chữ ký hàm" bên dưới.
- Mỗi bài mới CHỈ tạo 1 file `lessons/<ten_bai>.py`: `from manim import *` + `from studio_core import *`,
  khai báo `DE_BAI = "toàn văn đề dạng lời đọc"`, `SEGMENTS = [("id", "lời thoại"), ...]` (id `s1_*` = Hồi 1,
  `s2_*` = Hồi 2, ...) và 1 lớp kế thừa `StudioMathScene`.
- Chỉ build bằng `build.py`, không gọi `manim` trực tiếp (build.py sinh TTS + đặt biến môi trường).

## API nhanh (studio_core)
- `theme`: màu `BG, TEXT_MAIN, TEXT_SUB, NOTE_GRAY, HAIRLINE, BLUE/ORANGE/PURPLE/PINK(+_FILL, _FILL_OPACITY), TEAL, AMBER, ANS_BG, ANS_BORDER`;
  vùng `Z1_HEADER, Z2_STAGE, Z3_SOLUTION, Z4_BOTTOM_SAFE`, `LEFT_COL_X, MAX_ROW_W`.
- `typography`: chữ Việt mặc định serif `Latin Modern Roman` như LaTeX (`use_serif_text()` chỉ còn để tương thích ngược),
  `make_paragraph([...])` (đoạn văn tự xuống dòng), `make_title("Sentence case")` / `make_title("Hàm số $y = x^3$")`, `make_step_label("Bước 2 · ...")`, `make_pin_note([...])`,
  `make_inline_row([("t","chữ",c),("m",r"LaTeX",c)])`, `layout_left_column`, `align_equation_chain`,
  `make_box` (câu hỏi / chốt bước / đáp án), `smooth_write(mob)` (viết mượt), `smooth_reveal(mob)` (hiện mượt).
- `math_kit`: `labeled_dot, studio_right_angle, studio_angle, dimension_brace, equal_ticks`,
  `AxonometricProjector` (`p, cuboid, wireframe, face, shadow, ellipse, circle_edges, axes_xyz`),
  `OrthoCamera3D` (`p, depth, rotated, depth_sort, sorted_faces, edge, wireframe, face, shadow, axes_xyz`),
  `right_angle_3d, coord_projections_3d, sphere_3d, frustum_or_cone_3d`, `lerp_points`,
  `studio_axes, smooth_curve, sweeping_integral_area, moving_point_with_projections`, `pulse, flash_edge`.
- `base_scene`: `self.speak(seg_id, *anims, pause=0.32|0.72)`, `self.assert_layout_safe(mob, "vung1..4", name)`,
  `self.mark_qa(tag)`. Pause 0.72 khi chuyển bước/hồi và trước đáp án cuối.

## Quy trình bắt buộc cho MỌI video
1. Viết `lessons/<ten_bai>.py` đủ 6 hồi (mục "Cấu trúc 6 hồi" bên dưới); đặt `self.mark_qa(...)` cuối mỗi Hồi/Bước và gọi
   `self.assert_layout_safe(...)` cho mọi nhóm Vùng 3.
2. Chạy `python build.py lessons/<ten_bai>.py --qa` (render QA `540x960 @ 15fps`).
3. Mở xem TẤT CẢ ảnh `assets/<ten_bai>/qa_*.png`, kiểm 7 tiêu chí (a)–(g):
   (a) chữ-LaTeX thẳng baseline, không nhấp nhô;
   (b) toàn bộ Vùng 3 thẳng một trục lề trái `LEFT_COL_X`;
   (c) hình vẽ/nhãn đỉnh không đè nhau, nét khuất đứt mảnh đẹp;
   (d) huy hiệu `GA TOÁN HỌC - pca` góc trên phải đủ dấu, rõ nét, đúng màu, không bị đè;
   (e) không có `Circumscribe` hay card AI;
   (f) header đúng phong cách sách in (Sentence case 1 màu, nhãn bước xám, kẻ mảnh), không dải "|", mỗi dòng ≤ 2 màu;
   (g) riêng bài 3D/Oxyz: không trùng đỉnh/chồng cạnh (tránh góc nhìn suy biến), đúng nét liền/nét đứt khuất,
       góc vuông 3D đúng phối cảnh (`right_angle_3d`), tiếp xúc hình cầu & đường sinh silhouette chuẩn,
       đường gióng Oxyz và mặt cắt 2D khớp tuyệt đối với khối 3D (bài không phải 3D: ghi "không áp dụng").
   Có dù chỉ 1 lỗi thẩm mỹ nhỏ -> sửa file lesson, chạy lại `--qa` đến khi sạch 100% lỗi ở cả 7 tiêu chí.
4. QA sạch 100% -> `python build.py lessons/<ten_bai>.py --final` (xuất `output/<ten_bai>_final.mp4`),
   commit + push lên GitHub, báo cáo thông số video (đường dẫn, thời lượng, độ phân giải, fps, bitrate, dung lượng).

## Luật bắt buộc bổ sung
- Sau khi push bản `--final` lên GitHub xong, LUÔN dán trực tiếp 2 đường link đầy đủ ở cuối báo cáo để người dùng bấm tải ngay trên điện thoại (`build.py --final` đã in sẵn):
  * Tải 1 chạm: `https://github.com/<owner>/<repo>/raw/<branch>/output/<ten_bai>_final.mp4`
  * Mở thư mục: `https://github.com/<owner>/<repo>/tree/<branch>/output`
- Chống lỗi biên dịch LaTeX: TUYỆT ĐỐI KHÔNG gõ tiếng Việt có dấu bên trong `\text{...}` của `MathTex`; chỉ dùng ký hiệu không dấu (như `S_{th}`, `S_{tr}`) hoặc tách chữ tiếng Việt sang `Text` trong `make_inline_row`.

## Phong cách trình bày: sách in Toán tối giản (không "template AI")
Mục tiêu: như thầy giáo viết bảng/sách in, không phải slide quảng cáo.
1. **Header**
   - Tiêu đề Sentence case (chỉ viết hoa chữ đầu và tên riêng), 1 màu mực `#1E293B` duy nhất, ngắn 2–6 chữ,
     căn lề trái `LEFT_COL_X`, chừa thoáng 2 bên. CẤM ALL CAPS, CẤM ghép 2 màu, CẤM dấu "&" / dấu ":" nối 2 vế
     (`make_title` tự báo lỗi). Công thức trong tiêu đề kẹp giữa `$...$` (mỗi cụm tính 1 chữ), vd
     `make_title(r"Bảng đèn LED $5 \times 5$")`: chữ serif đậm cỡ 42 + `MathTex` đậm, thẳng baseline, cùng 1 màu.
   - Nhãn bước siêu nhỏ màu xám `#64748B` ngay trên tiêu đề nếu cần (`make_step_label`), vd "Bước 2 · Hàm độ cao";
     đổi nhãn bằng `FadeOut(cũ), smooth_reveal(mới)` khi chuyển hồi/bước. Tiêu đề giữ nguyên cả video.
   - 1 đường kẻ ngang mảnh `#CBD5E1` (đã có sẵn trong `make_title`) tách header với hình vẽ.
2. **Không còn dải tóm tắt kiểu "A | B | C | D"** (`make_strip_summary` đã bị xóa).
   - Không nhồi nhiều điều kiện/ký hiệu nhiều màu lên một thanh ngang.
   - Dữ kiện đã thể hiện trên hình vẽ thì KHÔNG lặp lại thành chữ phía trên.
   - Nếu thật sự cần ghim 1 ràng buộc cốt lõi: `make_pin_note` - 1 cụm tự nhiên tối đa 7-8 chữ (mỗi phần "m" tính 1 chữ),
     1 màu xám đậm `#475569`, căn lề trái, cách mép ít nhất 80px (hàm tự báo lỗi nếu vượt).
3. **Huy hiệu & watermark**: góc trên phải là huy hiệu `GA TOÁN HỌC - pca` (chữ đậm cỡ 20: "GA TOÁN HỌC" xanh `#1D4ED8`,
   "-" xám, "pca" cam `#EA580C`; nền trắng, viền xanh nhạt `#BFDBFE` bo tròn; opacity 1, rõ và sáng);
   logo chìm giữa khung opacity 0.03 (khoảng 0.025-0.035) để không cắt nét công thức. Không tự ý tăng lại.
4. **Màu chữ & văn phong**
   - Không pha 3-4 màu trong cùng 1 dòng; tối đa mực chính + 1 màu nhấn. Mỗi bước chỉ nhấn màu cho đúng 1 đối tượng
     đang giảng (trùng màu với đối tượng đó trên hình); phần còn lại dùng mực `#1E293B`.
   - Viết như câu trên bảng: "Ta có a = 5, b = 3 nên c = 4", "Thay x = ±4 được ...", "Vậy d ≈ 0,88 m".
     Tránh gạch ý "•" cộc lốc liên tiếp, tránh dòng tiêu đề bước màu teal lặp lại trong Vùng 3 (đã có nhãn bước ở header).
   - CTA và chữ phụ dùng `TEXT_SUB`, kết câu bằng dấu chấm, không dồn dấu "!".

## Cấu trúc 6 hồi bắt buộc cho mọi bài
1. **Hồi 1 – Hook 3s & ĐỌC TRỌN VẸN đề**: câu thoại đầu tiên (`s1_0`) là 1 câu Hook hot trend 10–16 chữ hợp dạng bài
   (cảnh báo bẫy / trực giác 3D–Oxyz / đề dài hóa gọn / tối ưu thực tế / mẹo lật ngược).
   CẤM mở bài kiểu "Xin chào các bạn...", "Hôm nay chúng ta cùng giải...". Đồng thời viết mượt tiêu đề
   (`smooth_write`) rồi trích toàn văn đề bằng `make_paragraph` (chia 1-2 trang trong vùng `"vung2_3"`),
   đọc tới đâu làm sáng đoạn đó, các đoạn khác mờ 0.28. Không dùng ảnh chụp đề.
   - **Đọc nguyên văn TOÀN BỘ đề, từng chữ, đến hết câu hỏi cuối cùng, rồi mới tóm tắt.** Lời thoại `s1_*` (sau Hook)
     đọc đúng chữ trên màn hình (chỉ đổi ký hiệu sang lời đọc: `5 \times 5` -> "năm nhân năm", `(4;4)` -> "ô bốn bốn");
     CẤM lược bớt, gộp ý, diễn giải, "tóm tắt", "tóm lại", "tức là", "nghĩa là" trong Hồi 1.
   - Mỗi đoạn `make_paragraph` ứng với 1 (hoặc vài) đoạn thoại `s1_*` đọc trọn đoạn đó; được thêm cụm nối rất ngắn giữa
     các đoạn ("Yêu cầu thứ nhất.") nhưng không được thay câu đề bằng lời kể lại.
   - Khai báo `DE_BAI = "..."` là BẮT BUỘC: toàn văn đề ở dạng đọc thành lời (đúng như sẽ đọc trong `s1_*`).
     `build.py` tự kiểm: có `DE_BAI`, Hook là đoạn đầu, Hook 10–16 chữ và không có cụm sáo rỗng, mọi `s1_*` đứng trước
     Hồi 2, không có từ tóm tắt trong Hồi 1, và từng câu của `DE_BAI` xuất hiện nguyên văn đúng thứ tự trong thoại
     Hồi 1 — sai là dừng build. `build.py` không so được chữ trên màn hình với `DE_BAI`: tự đối chiếu từng đoạn
     `make_paragraph` với đoạn thoại tương ứng trước khi build (ví dụ đúng: màn hình "kích thước $5 \times 5$ gồm 25 ô
     vuông nhỏ" -> đọc "kích thước năm nhân năm gồm hai mươi lăm ô vuông nhỏ"; SAI: đọc "bảng năm nhân năm, 25 ô").
   - **Câu Hook viết như người thật nói**: cụ thể, ngắn, thách người xem đoán hoặc chỉ ra bẫy, vd "Đoán nhanh nhé. Ô này
     cùng màu ô góc với xác suất bao nhiêu?", "Đa số tìm cực trị nhầm chỗ ở bài này.", "Đề dài cả trang, nhưng mấu chốt
     chỉ nằm ở một ô.". CẤM khen bài và cụm sáo rỗng: "rất thú vị", "rất hay", "hôm nay", "cùng nhau", "hãy cùng",
     "đừng bỏ lỡ", "bí kíp", "siêu dễ" (`build.py` chặn). Sau Hook được 1 câu nối ngắn trung tính trước khi đọc đề
     ("Đề hơi dài, mình cùng đọc kỹ nhé."), không tóm tắt hay gợi ý lời giải trong câu nối.
   - **Cảnh mở đầu bằng hình (khuyến khích, không bắt buộc)** — dùng khi bài có hình/đối tượng đẹp để khoe. Trong lúc
     đọc Hook (2–3 giây, trước khi hiện tiêu đề), ngay khung đầu tiên đã có hình (làm ảnh bìa TikTok), rồi:
     *hình đang chuyển động* -> *đột ngột dừng ở đúng đại lượng cần tìm, đánh dấu "?"* -> *1 dòng câu hỏi chữ to
     (`make_inline_row`, cỡ ~42, đậm) ở Vùng 3 + 1 dòng phụ `TEXT_SUB`*. Sau đó thu nhỏ hình lên header bên phải tiêu đề
     (≈0.8 đơn vị, không đè tiêu đề/huy hiệu, có kiểm bằng code) để giữ "câu hỏi treo" suốt lúc đọc đề; `FadeOut` ở Hồi 2.
     Hình trong cảnh mở đầu phải ĐÚNG với đề/lời giải (có `assert`), không vẽ cho vui. Gợi ý theo dạng: bảng/ô màu đổi
     loạn rồi khựng lại; khối 3D xoay 20–30° rồi 1 cạnh/mặt cắt sáng lên; điểm chạy trên đồ thị dừng ở cực trị;
     vùng tích phân tô lan rồi số dừng ở "?"; đồ vật xáo trộn rồi rút 1 cái (xác suất). Mẫu: `cold_open()` trong
     `lessons/led_5x5_chuyen_mau.py`. Bài không có hình hợp thì mở bằng Hook + `smooth_write(tiêu đề)` như cũ.
2. **Hồi 2 – Tóm tắt & dựng hình** (chỉ bắt đầu SAU khi đã đọc xong câu hỏi cuối của đề): ẩn mượt đề
   (`FadeOut(..., shift=UP*0.3)`), đổi nhãn bước "Tóm tắt đề", thoại `s2_1` mở bằng "Tóm tắt lại, ...";
   dựng hình vẽ/bảng ở Vùng 2 gắn đủ thông số + vài câu tóm tắt ngắn ở Vùng 3 + hộp câu hỏi (`make_box`).
3. **Hồi 3–4 – Định hướng & giải chi tiết 5 nấc, không nhảy cóc**: mỗi bước tính đi đủ
   *lý do ngắn -> công thức tổng quát -> đối chiếu thông số trên hình -> thay số cụ thể -> rút gọn từng bước -> chốt kết quả*.
   Bài hình không gian 3D / chóp cụt / khối tròn xoay luôn bổ sung góc nhìn mặt cắt 2D phóng to.
   Tối đa 4–5 dòng mỗi màn hình Vùng 3.
4. **Hồi 5 – Tổng kết khung tư duy**: 2–3 câu chốt cách nghĩ dùng lại được cho dạng bài.
5. **Hồi 6 – Chốt đáp án & CTA (bắt buộc)**: hộp đáp án `make_box(..., border_color=ANS_BORDER, fill_color=ANS_BG)`
   + dòng CTA `TEXT_SUB` ở Vùng 4 + 1 câu thoại tự nhiên mời theo dõi kênh **Ga Toán Học**, kết câu bằng dấu chấm.

## Chuyển động bài giảng
- Chuyển động "viết mượt": chữ và công thức xuất hiện bằng `smooth_write(mob)` (= `Write(mob, rate_func=smooth)`,
  `MathTex` mặc định `lag_ratio=0.06`) thay vì `Write` mặc định `linear` của Manim; nhiều dòng dùng `LaggedStart`.
- Chuyển bước bằng `FadeOut(..., shift=UP*0.08)` / `smooth_reveal(...)` (= `FadeIn(..., shift=UP*0.08, rate_func=smooth)`).
  Hạn chế `FadeIn` khô cho chữ.
- Mọi con số, tọa độ, phép tính, mũi tên đều viết bằng `MathTex` (kể cả số đơn lẻ trong câu: `M_("5")`).
- Dấu câu sau công thức: đưa vào trong LaTeX (`"5 + 9 = 14."`, `"5{:}"`) để không bị hở khoảng trước dấu.

## Chuẩn dựng hình 3D & Oxyz chính xác tuyệt đối
- Tính 100% đỉnh, chân đường cao, tâm, tiếp điểm, giao tuyến bằng tọa độ thực R^3 (`np.array`) và chạy `assert`
  hình học (vuông góc `abs(np.dot(u, v)) < 1e-9`, tiếp xúc, khoảng cách, thuộc mặt phẳng) trước khi render.
  CẤM ước lượng tọa độ 2D trên hình 3D; mọi điểm vẽ đều qua `proj.p(x, y, z)`.
- Góc vuông trong không gian: BẮT BUỘC `right_angle_3d(proj, đỉnh, u, v)` (hình bình hành đúng phối cảnh).
  CẤM dùng `studio_right_angle` 2D cho góc trên mặt nghiêng 3D.
- Điểm trong Oxyz: BẮT BUỘC `coord_projections_3d(proj, M)` (đường gióng đứt M -> H(x0, y0, 0) -> 2 trục, M -> Oz).
- Khối 3D phức tạp: `OrthoCamera3D` + tô mặt theo `depth_sort`/`sorted_faces` (mặt xa vẽ trước) + `shadow` đáy
  + nét khuất `edge(..., hidden=True)` (DashedLine mảnh). Khối tròn xoay: `frustum_or_cone_3d` (nón / trụ / nón cụt,
  đường sinh biên tiếp xúc chính xác) và `sphere_3d` (đường bao + xích đạo trước liền sau đứt) để không sai
  tiếp tuyến silhouette hay xuyên thành.
- Khuyến khích xoay nhẹ góc nhìn 15–30° (`ValueTracker` + `always_redraw(lambda: ... cam.rotated(t.get_value()))`)
  hoặc tô sáng mặt phẳng thiết diện trên khối 3D trước khi tách sang mặt cắt 2D phóng to, giữ nguyên màu và ký hiệu điểm.
- Chọn góc nhìn sao cho không có 2 đỉnh trùng ảnh hay 2 cạnh chồng nhau (kiểm bằng khoảng cách ảnh 2D > 0.15).

## Cấm tuyệt đối
`Circumscribe`; `SurroundingRectangle` chạy viền; tiêu đề ALL CAPS 2 màu nối "&"; dải tóm tắt ngăn bằng "|";
bọc card từng dòng chữ; `arrange(RIGHT)` giữa `Text` và
`MathTex` (dùng `make_inline_row`); nhét tiếng Việt dài vào `MathTex`; bỏ qua bước xem ảnh QA.

## Ghi chú kỹ thuật
- Cần: manim, edge-tts, ffmpeg, LaTeX (texlive, có font OpenType `Latin Modern Roman`), font Be Vietnam Pro
  cho watermark (fallback DejaVu Sans).
- Chữ Việt mặc định `Latin Modern Roman` với `MATH_RATIO = 1.27` (x-height khớp Computer Modern);
  nếu tự đổi sang sans bằng `use_text_font(SANS_FONT, SANS_MATH_RATIO)` thì `MATH_RATIO = 1.33`.
- Nền kem `#FAF8F4` + lưới siêu mảnh `#E5E7EB` (bước 0.5, opacity 0.45).
- Giọng mặc định: `rate="+8%"`, `pitch="-2Hz"`, `pause=0.32` (câu thường) và `0.72` (chuyển bước/hồi).
- TTS: nam `vi-VN-NamMinhNeural`, tuần tự, cache SHA-256 trong `audio/<ten_bai>/` (không commit).
- Audio mastering: `highpass 75 Hz`, `EQ +2.2 dB @ 3.2 kHz`, `loudnorm -14 LUFS` (TP -1.5), `AAC 256k` 48 kHz.
- Video: QA `540x960 @ 15fps`; final `1080x1920 @ 60fps`, x264 `crf 12`; nếu > 48 MB tự nén lại `crf 14`, rồi `16`/`18`
  để GitHub không từ chối.

## Chữ ký hàm (studio_core)
`theme`: hằng số `BG="#FAF8F4"`, `TEXT_MAIN="#1E293B"`, `TEXT_SUB="#64748B"`, `NOTE_GRAY="#475569"`, `TEAL`, `AMBER`, `ANS_BG`, `ANS_BORDER`, `HAIRLINE`, `GRID`;
`SAFE_X=3.85`, `LEFT_COL_X=-3.78`, `MAX_ROW_W=7.56`; vùng (tuple y_thấp, y_cao):
`Z1_HEADER=(6.08, 7.95)`, `Z2_STAGE=(-0.64, 5.76)`, `Z3_SOLUTION=(-5.76, -0.96)`, `Z4_BOTTOM_SAFE=(-8.0, -5.92)`;
vùng ghép `"vung2_3"=(-5.76, 5.76)` chỉ cho trang toàn văn đề bài;
`resolve_vi_font()`, `build_background()`, `build_watermark()`.

`typography` (`STEP_LABEL_Y=7.12`, `TITLE_Y=6.48`, `HEADER_RULE_Y=6.00`, `PIN_Y=5.50`, `FONT_VI="Latin Modern Roman"`, `MATH_RATIO=1.27`):
- `make_inline_row(parts, text_size=30, math_size=None, buff=0.13, weight=NORMAL)` - `parts` = list `("t"|"m", nội_dung, màu)` (BẮT BUỘC đủ 3 phần tử)
- `make_title(title)` - 1 chuỗi Sentence case 2–6 chữ (mỗi cụm `$...$` tính 1 chữ), đậm cỡ 42, 1 màu `TEXT_MAIN`;
  trả VGroup(chữ hoặc hàng chữ+MathTex, đường kẻ `HAIRLINE` y=6.00); báo lỗi nếu ALL CAPS, có "&" hoặc ":" ngoài `$...$`
- `make_step_label(label)` - Text 22px `TEXT_SUB` ở y=7.12, căn lề trái
- `layout_left_column(rows, top_y=-1.18, buff=0.30, indent=0.0)` - dòng rộng quá `MAX_ROW_W` tự co chữ
- `align_equation_chain(eq_rows, anchor_sign="=", top_y=None, buff=0.30, math_size=36, color=TEXT_MAIN)`
- `use_serif_text()` - không còn bắt buộc (serif đã là mặc định), giữ cho lesson cũ; `use_text_font(font, math_ratio)` để đổi font
- `smooth_write(mob, lag_ratio=None, **kwargs)` -> `Write(mob, rate_func=smooth, ...)`; `MathTex` mặc định `lag_ratio=0.06`
- `smooth_reveal(mob, **kwargs)` -> `FadeIn(mob, shift=UP*0.08, rate_func=smooth)`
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
- `OrthoCamera3D(origin=(0,0,0), scale=1.0, azim=-58deg, elev=22deg)`: chiếu trực chuẩn thật, Oz thẳng đứng;
  thuộc tính `right, up, view_dir`; `p(x,y,z)`, `pts`, `depth(pt3)` (lớn = gần mắt), `rotated(d_azim, d_elev)`,
  `depth_sort([(pts3, mob), ...])`, `sorted_faces(faces3, color, opacity)`, `edge`, `wireframe`, `face`,
  `shadow(pts3, opacity, floor_z=None)`, `axes_xyz(length, color, font_size)`
- `right_angle_3d(proj, vertex, u_dir, v_dir, size=0.25, color=TEXT_SUB, stroke_width=2.0, check=True)` - báo lỗi nếu u, v không vuông góc
- `coord_projections_3d(proj, pt3, color=TEXT_SUB, show_axes_ticks=True)` -> VGroup có `.foot`, `.ticks`
- `sphere_3d(proj, center, radius, color=BLUE, fill_color=BLUE_FILL, fill_opacity=0.22, show_equator=True)` -> `.outline`, `.equator`, `.center_dot`
- `frustum_or_cone_3d(proj, base_center, r_bot, height, r_top=0.0, color=BLUE, fill_color=BLUE_FILL, fill_opacity=0.14)`
  -> `.fill`, `.base`, `.top`, `.generators`, `.tangent_params`, `.tangent_points` (trục song song Oz)
  (mọi hàm `proj` nhận cả `AxonometricProjector` lẫn `OrthoCamera3D`)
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
