from manim import *
from studio_core import *
import math
import numpy as np

use_serif_text()

# --------------------------------------------------------------------------- #
# 1. Mô hình toán học & kiểm chứng chính xác trước khi render
# --------------------------------------------------------------------------- #
HALF_W = 19.0
HEIGHT = 19.0
S_TOTAL = 2.0 / 3.0 * (2.0 * HALF_W) * HEIGHT  # 1444 / 3 m^2

PRICE_LED = 2.0    # triệu đồng / m^2
PRICE_WING = 6.0   # triệu đồng / m^2
PRICE_TOP = 10.0   # triệu đồng / m^2


def y_parab(x: float) -> float:
    """Phương trình parabol (P): y = 19 - x^2 / 19."""
    return HEIGHT - (x * x) / HALF_W


def area_led(x: float) -> float:
    """Diện tích màn hình LED ABCD: S1(x) = 2xy = 38x - 2x^3 / 19."""
    return 2.0 * x * y_parab(x)


def area_top(x: float) -> float:
    """Diện tích phần vòm trên (giữa P và CD): S3(x) = 4x^3 / 57."""
    return 4.0 * (x ** 3) / 57.0


def area_wing(x: float) -> float:
    """Diện tích hai cánh bên (dưới CD, ngoài LED): S2(x) = S - S1 - S3."""
    return S_TOTAL - area_led(x) - area_top(x)


def cost_t(x: float) -> float:
    """Tổng chi phí thi công theo 3 diện tích (triệu đồng)."""
    return PRICE_LED * area_led(x) + PRICE_WING * area_wing(x) + PRICE_TOP * area_top(x)


def cost_closed(x: float) -> float:
    """Dạng rút gọn nhờ cấp số cộng 2 - 6 - 10: T(x) = 2888 + 40x^3/57 - 152x."""
    return 2888.0 + (40.0 / 57.0) * (x ** 3) - 152.0 * x


def cost_deriv(x: float) -> float:
    """T'(x) = 40x^2/19 - 152."""
    return (40.0 / 19.0) * (x * x) - 152.0


X0 = HALF_W / math.sqrt(5.0)
Y0 = y_parab(X0)
T_MIN = cost_t(X0)
T_MIN_EXACT = 2888.0 - 5776.0 / (3.0 * math.sqrt(5.0))
T_MIN_ROUND = round(T_MIN)
S1_OPT = area_led(X0)
S2_OPT = area_wing(X0)
S3_OPT = area_top(X0)

# Kiểm chứng toàn bộ tính chất toán học
assert np.isclose(S_TOTAL, 1444.0 / 3.0, rtol=1e-12)
assert np.isclose(y_parab(-HALF_W), 0.0, atol=1e-12)
assert np.isclose(y_parab(HALF_W), 0.0, atol=1e-12)
assert np.isclose(y_parab(0.0), HEIGHT, atol=1e-12)
assert np.isclose(Y0, 15.2, atol=1e-12), f"y0 phải là 15.2, nhận {Y0}"
assert np.isclose(cost_deriv(X0), 0.0, atol=1e-10)
assert np.isclose(S1_OPT + S2_OPT + S3_OPT, S_TOTAL, rtol=1e-12)
assert np.isclose(T_MIN, T_MIN_EXACT, rtol=1e-12)
assert abs(T_MIN - 2026.964757) < 1e-5, f"T_min lệch: {T_MIN}"
assert T_MIN_ROUND == 2027, f"Làm tròn T_min phải là 2027, nhận {T_MIN_ROUND}"
for _xs in np.linspace(0.05, HALF_W - 0.05, 30):
    assert np.isclose(cost_t(_xs), cost_closed(_xs), rtol=1e-12), "Sai khác giữa cost_t và cost_closed"
    assert cost_t(_xs) >= T_MIN - 1e-9, f"T({_xs}) < T_min"

# --------------------------------------------------------------------------- #
# 2. Toàn văn đề bài (nguyên văn dạng lời đọc) & kịch bản 6 hồi
# --------------------------------------------------------------------------- #
_DB_1 = (
    "Tại quảng trường trung tâm, ban tổ chức đại nhạc hội Countdown đón Tết Dương lịch "
    "ngày một tháng một năm hai nghìn không trăm hai mươi bảy dựng một cổng chào sân khấu "
    "có mặt tiền dạng hình phẳng giới hạn bởi mặt đất và một đường pa-ra-bon Pê đối xứng qua trục thẳng đứng. "
    "Chân cổng rộng ba mươi tám mét, đỉnh vòm cao mười chín mét so với mặt đất."
)
_DB_2 = (
    "Bên trong cổng, người ta lắp một màn hình LED hình chữ nhật A Bê Cê Đê nội tiếp để đếm ngược "
    "tới khoảnh khắc không giờ ngày một tháng một năm hai nghìn không trăm hai mươi bảy, "
    "cạnh đáy A Bê nằm trên mặt đất, hai đỉnh Cê, Đê nằm trên Pê. "
    "Phần mặt cổng còn lại được đường thẳng Cê Đê chia thành hai khu vực:"
)
_DB_3 = "Màn hình LED A Bê Cê Đê: đơn giá hai triệu đồng trên mét vuông."
_DB_4 = (
    "Hai cánh bên, phần dưới đường thẳng Cê Đê, nằm ngoài màn hình LED: "
    "lắp mành đèn sao băng vàng với đơn giá sáu triệu đồng trên mét vuông."
)
_DB_5 = (
    "Phần vòm trên, giữa pa-ra-bon Pê và đường thẳng Cê Đê: "
    "lắp cụm đèn laser Countdown với đơn giá mười triệu đồng trên mét vuông."
)
_DB_6 = "Đơn giá ba khu vực tạo thành cấp số cộng đẹp mắt: hai, sáu, mười triệu đồng trên mét vuông."
_DB_7 = (
    "Hỏi tổng chi phí thi công toàn bộ mặt cổng chào nhỏ nhất bằng bao nhiêu triệu đồng? "
    "Làm tròn kết quả đến hàng đơn vị."
)

DE_BAI = " ".join([_DB_1, _DB_2, _DB_3, _DB_4, _DB_5, _DB_6, _DB_7])

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề
    ("s1_0", "Lắp màn hình LED sao cho chi phí dựng cổng chào Countdown này nhỏ nhất?"),
    ("s1_1", "Bài toán đặc biệt đón năm mới hai nghìn không trăm hai mươi bảy, mình cùng đọc kỹ đề nhé."),
    ("s1_2", _DB_1),
    ("s1_3", _DB_2),
    ("s1_4", f"{_DB_3} {_DB_4}"),
    ("s1_5", f"{_DB_5} {_DB_6}"),
    ("s1_6", _DB_7),

    # Hồi 2 - Tóm tắt & gắn hệ trục Oxy
    (
        "s2_1",
        "Tóm tắt lại, mặt tiền cổng chào là vùng giới hạn bởi mặt đất và đường pa-ra-bon Pê "
        "rộng ba mươi tám mét, cao mười chín mét.",
    ),
    (
        "s2_2",
        "Màn hình LED A Bê Cê Đê có đơn giá hai triệu đồng một mét vuông. "
        "Hai cánh bên sao băng vàng giá sáu triệu, còn vòm trên đèn laser giá mười triệu một mét vuông.",
    ),
    (
        "s2_3",
        "Đơn giá ba khu vực lập thành cấp số cộng hai, sáu, mười. "
        "Ta cần tìm tổng chi phí thi công nhỏ nhất, làm tròn đến hàng đơn vị.",
    ),

    # Hồi 3 - Bước 1: Phương trình parabol & tổng diện tích
    (
        "s3_1",
        "Bước một, chọn hệ trục O ích i với gốc O tại trung điểm chân cổng, trục O i là trục đối xứng. "
        "Khi đó đỉnh cổng là không, mười chín và hai chân cổng ở cộng trừ mười chín, không.",
    ),
    (
        "s3_2",
        "Thay vào dạng i bằng mười chín trừ a ích bình, ta được a bằng một phần mười chín, "
        "nên pa-ra-bon Pê có phương trình i bằng mười chín trừ ích bình trên mười chín.",
    ),
    (
        "s3_3",
        "Tổng diện tích mặt cổng S bằng tích phân từ âm mười chín đến mười chín của Pê, "
        "tức hai phần ba đáy nhân chiều cao, bằng một nghìn bốn trăm bốn mươi bốn phần ba mét vuông.",
    ),

    # Hồi 3 - Bước 2a: Ba diện tích thành phần
    (
        "s3_4",
        "Bước hai, gọi Cê có tọa độ ích, i với ích thuộc khoảng không đến mười chín. "
        "Màn hình LED A Bê Cê Đê rộng hai ích, cao i, nên diện tích S một bằng ba mươi tám ích trừ hai ích mũ ba phần mười chín.",
    ),
    (
        "s3_5",
        "Phần vòm trên cao mười chín trừ i, tức ích bình phần mười chín, và rộng hai ích. "
        "Nên diện tích S ba bằng hai phần ba nhân hai ích nhân ích bình phần mười chín, gọn là bốn ích mũ ba phần năm mươi bảy.",
    ),

    # Hồi 3 - Bước 2b: Mẹo cấp số cộng 2 - 6 - 10
    (
        "s3_6",
        "Do đơn giá hai, sáu, mười tạo cấp số cộng với công sai bốn, "
        "ta tách Tê bằng sáu lần tổng ba diện tích, cộng bốn lần hiệu S ba trừ S một.",
    ),
    (
        "s3_7",
        "Tổng ba diện tích đúng bằng S cố định, nên ta loại gọn được S hai. "
        "Thay S, S một và S ba vào, ta thu được hàm Tê ích bằng hai nghìn tám trăm tám mươi tám cộng bốn mươi ích mũ ba phần năm mươi bảy trừ một trăm năm mươi hai ích.",
    ),

    # Hồi 4 - Bước 3: Khảo sát T(x) & tìm cực tiểu
    (
        "s4_1",
        "Bước ba, đạo hàm Tê phẩy ích bằng bốn mươi phần mười chín nhân ích bình trừ một trăm năm mươi hai. "
        "Cho bằng không, ta giải ra ích bình bằng ba trăm sáu mươi mốt phần năm.",
    ),
    (
        "s4_2",
        "Trên khoảng không đến mười chín, nghiệm dương duy nhất là ích không bằng mười chín trên căn năm, "
        "xấp xỉ tám phẩy năm mươi mét, ứng với chiều cao màn hình LED i không bằng mười lăm phẩy hai mét.",
    ),
    (
        "s4_3",
        "Vì Tê phẩy đổi dấu từ âm sang dương qua ích không, nên Tê đạt giá trị nhỏ nhất ngay tại ích không.",
    ),
    (
        "s4_4",
        "Thay ích không vào hàm chi phí, ta được giá trị chính xác hai nghìn tám trăm tám mươi tám trừ năm nghìn bảy trăm bảy mươi sáu căn năm trên mười lăm, "
        "xấp xỉ hai nghìn không trăm hai mươi sáu phẩy chín mươi sáu triệu đồng.",
    ),

    # Hồi 5 - Tổng kết khung tư duy
    (
        "s5_1",
        "Tổng kết cách xử lý cực nhanh cho dạng toán cổng pa-ra-bon chia ba vùng.",
    ),
    (
        "s5_2",
        "Một, đặt gốc O tại trung điểm chân cổng để lập Pê và tính tổng diện tích S. "
        "Hai, tận dụng cấp số cộng đơn giá để khử vùng hai cánh bên. "
        "Ba, đạo hàm hàm bậc ba tìm cực tiểu.",
    ),

    # Hồi 6 - Khoảnh khắc dừng nhịp cuối năm 2026 & Cao trào Countdown 2027
    (
        "s6_1",
        "Làm tròn hai nghìn không trăm hai mươi sáu phẩy chín mươi sáu đến hàng đơn vị...",
    ),
    (
        "s6_2",
        "Đáp số chính là hai nghìn không trăm hai mươi bảy! Chúc các bạn một năm mới hai nghìn không trăm hai mươi bảy thật bùng nổ, học giỏi, "
        "thi đỗ nguyện vọng một. Hẹn gặp lại trên kênh Ga Toán Học!",
    ),
]

# --------------------------------------------------------------------------- #
# 3. Bảng màu lễ hội Countdown Tết Dương lịch 01/01/2027 (nền xanh đêm)
# --------------------------------------------------------------------------- #
NYE_BG = "#060F24"
NYE_TOP = "#030712"
NYE_MID = "#071430"
NYE_BOT = "#0B1D40"
NYE_GRID = "#1D3663"

IVORY = "#F8FAFC"
SILVER_SUB = "#CBD5E1"
MUTED_DIM = "#64748B"

GOLD_BRIGHT = "#FDE68A"
GOLD = "#FBBF24"
GOLD_DEEP = "#D97706"
CRIMSON = "#F87171"
CRIMSON_DEEP = "#EF4444"
LED_CYAN = "#38BDF8"
LED_FILL = "#082147"
CARD_BG = "#0A1A36"
AXIS_COL = "#94A3B8"

TEXT_SZ = 25


def T(s, c=IVORY):
    return ("t", s, c)


def M_(s, c=IVORY):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


# --------------------------------------------------------------------------- #
# 4. Wrapper typography & hình học thích ứng nền tối (không sửa studio_core)
# --------------------------------------------------------------------------- #
def nye_title(title_str: str) -> VGroup:
    tg = make_title(title_str)
    tg[0].set_color(GOLD_BRIGHT)
    tg[1].set_stroke(color=GOLD_DEEP, width=1.4, opacity=0.68)
    return tg


def nye_step_label(label: str) -> Text:
    lb = make_step_label(label)
    lb.set_color(SILVER_SUB)
    return lb


def nye_pin_note(parts) -> VGroup:
    pn = make_pin_note(parts)
    pn.set_color(SILVER_SUB)
    return pn


def nye_dim_brace(p1, p2, label_tex: str, offset: float = 0.32, color: str = SILVER_SUB, font_size: float = 24) -> VGroup:
    br = dimension_brace(p1, p2, label_tex, offset=offset, color=color, font_size=font_size)
    br[2].set_fill(NYE_BG, opacity=0.92).set_stroke(width=0)
    return br


def nye_axes(x_range, y_range, x_length: float, y_length: float) -> Axes:
    ax = studio_axes(x_range, y_range, x_length, y_length)
    ax.set_color(AXIS_COL)
    return ax


def tag_with_bg(mob, bg_color=NYE_BG, opacity=0.90, buff=0.05) -> VGroup:
    bg = BackgroundRectangle(mob, color=bg_color, fill_opacity=opacity, buff=buff, stroke_width=0)
    return VGroup(bg, mob)


# --------------------------------------------------------------------------- #
# 5. Pháo hoa, nền đêm Countdown & ánh sáng sân khấu (không có họa tiết Tết Âm)
# --------------------------------------------------------------------------- #
def make_diamond_star(pos, radius=0.09, color=GOLD_BRIGHT, opacity=0.85) -> Polygon:
    x, y = pos[0], pos[1]
    r, ri = radius, radius * 0.28
    pts = [
        [x, y + r, 0], [x + ri, y + ri, 0],
        [x + r, y, 0], [x + ri, y - ri, 0],
        [x, y - r, 0], [x - ri, y - ri, 0],
        [x - r, y, 0], [x - ri, y + ri, 0],
    ]
    return Polygon(*pts, fill_color=color, fill_opacity=opacity, stroke_width=0)


def make_firework_burst(
    center,
    radius=0.85,
    primary=GOLD,
    secondary=GOLD_BRIGHT,
    n_rays=16,
    opacity=0.85,
    stroke_w=2.4,
    dot_r=0.042,
) -> VGroup:
    """Pháo hoa vector bùng nổ nhiều tầng (tia + đầu sáng + vòng tia trong)."""
    cx, cy = center[0], center[1]
    c = np.array([cx, cy, 0.0])
    g = VGroup()
    # Hào quang tâm rất nhẹ
    for r_mul, op_mul in ((0.42, 0.14), (0.24, 0.22)):
        g.add(Circle(
            radius=radius * r_mul,
            fill_color=primary, fill_opacity=opacity * op_mul, stroke_width=0,
        ).move_to(c))
    # Vòng tia chính
    for k in range(n_rays):
        ang = 2.0 * math.pi * k / n_rays
        d = np.array([math.cos(ang), math.sin(ang), 0.0])
        r_in = radius * (0.20 if k % 2 == 0 else 0.30)
        r_out = radius * (1.0 if k % 2 == 0 else 0.78)
        col = primary if k % 2 == 0 else secondary
        g.add(Line(
            c + d * r_in, c + d * r_out,
            color=col, stroke_width=stroke_w * (1.0 if k % 2 == 0 else 0.72),
            stroke_opacity=opacity * (0.95 if k % 2 == 0 else 0.80),
        ))
        g.add(Dot(
            c + d * r_out, radius=dot_r * (1.0 if k % 2 == 0 else 0.75),
            color=GOLD_BRIGHT if k % 2 == 0 else col, fill_opacity=opacity,
        ))
    # Vòng tia nhỏ xen kẽ bên trong
    n_inner = max(8, n_rays // 2)
    for k in range(n_inner):
        ang = 2.0 * math.pi * (k + 0.5) / n_inner
        d = np.array([math.cos(ang), math.sin(ang), 0.0])
        g.add(Dot(c + d * radius * 0.50, radius=dot_r * 0.60, color=secondary, fill_opacity=opacity * 0.85))
    return g


def build_nye_background() -> VGroup:
    """Nền đêm Countdown sang trọng: gradient xanh đêm, lưới mảnh, glow vàng-đỏ, laser nhẹ, bụi vàng, pháo hoa xa."""
    bg = VGroup()

    # Gradient nền 16 dải mượt
    n_bands = 16
    top_rgb = np.array([3, 7, 18], dtype=float)
    mid_rgb = np.array([7, 20, 48], dtype=float)
    bot_rgb = np.array([11, 29, 64], dtype=float)
    y_hi, y_lo = 8.15, -8.15
    band_h = (y_hi - y_lo) / n_bands + 0.02
    for i in range(n_bands):
        t = i / (n_bands - 1)
        if t < 0.55:
            u = t / 0.55
            rgb = (1.0 - u) * top_rgb + u * mid_rgb
        else:
            u = (t - 0.55) / 0.45
            rgb = (1.0 - u) * mid_rgb + u * bot_rgb
        hex_c = "#{:02x}{:02x}{:02x}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))
        yc = y_hi - (i + 0.5) * (y_hi - y_lo) / n_bands
        bg.add(Rectangle(width=9.3, height=band_h, fill_color=hex_c, fill_opacity=1.0, stroke_width=0).move_to([0, yc, 0]))

    # Ánh sáng ambient vàng kim – đỏ ở góc cao & hậu cảnh sân khấu (không làm loá Vùng 3)
    glows = [
        ([-3.2, 4.8, 0], 3.4, GOLD_DEEP, 0.055),
        ([3.3, 4.4, 0], 3.3, "#DC2626", 0.055),
        ([0.0, 2.2, 0], 3.8, "#0284C7", 0.05),
        ([0.0, -7.2, 0], 3.2, GOLD_DEEP, 0.045),
    ]
    for pos, rmax, col, op_peak in glows:
        for step, frac in ((1.0, 0.35), (0.68, 0.55), (0.40, 0.85)):
            bg.add(Circle(
                radius=rmax * step, fill_color=col, fill_opacity=op_peak * frac, stroke_width=0,
            ).move_to(pos))

    # Lưới kiến trúc đêm siêu mảnh
    grid = VGroup()
    g_style = dict(color=NYE_GRID, stroke_width=0.75, stroke_opacity=0.20)
    step = 0.6
    for i in range(-8, 9):
        x = i * step
        grid.add(Line([x, -8.1, 0], [x, 8.1, 0], **g_style))
    for j in range(-14, 15):
        y = j * step
        grid.add(Line([-4.6, y, 0], [4.6, y, 0], **g_style))
    bg.add(grid)

    # Tia đèn laser sân khấu mờ chiếu chéo từ 2 cạnh ngoài lên trời
    lasers = [
        ([-4.5, -0.8, 0], [1.6, 8.0, 0], GOLD, 3.2, 0.06),
        ([-4.5, -2.0, 0], [-0.8, 8.0, 0], GOLD_BRIGHT, 2.0, 0.055),
        ([4.5, -0.8, 0], [-1.8, 8.0, 0], CRIMSON_DEEP, 3.2, 0.06),
        ([4.5, -2.0, 0], [0.9, 8.0, 0], CRIMSON, 2.0, 0.05),
    ]
    for p1, p2, col, sw, op in lasers:
        bg.add(Line(p1, p2, color=col, stroke_width=sw, stroke_opacity=op))

    # Pháo hoa xa trang trí hậu cảnh (opacity dịu suốt bài học)
    bg.add(make_firework_burst([-3.35, 5.15, 0], radius=0.88, primary=GOLD, secondary=GOLD_BRIGHT, n_rays=14, opacity=0.24, stroke_w=1.8, dot_r=0.03))
    bg.add(make_firework_burst([3.35, 4.75, 0], radius=0.78, primary=CRIMSON, secondary=GOLD_BRIGHT, n_rays=12, opacity=0.22, stroke_w=1.8, dot_r=0.028))
    bg.add(make_firework_burst([0.35, 5.55, 0], radius=0.58, primary=GOLD_BRIGHT, secondary=IVORY, n_rays=10, opacity=0.15, stroke_w=1.5, dot_r=0.024))

    # Hạt bụi vàng & sao 4 cánh lấp lánh (né Vùng đọc chữ để công thức và đề bài sắc nét)
    rng = np.random.default_rng(2027)
    for _ in range(52):
        x = float(rng.uniform(-4.35, 4.35))
        y = float(rng.uniform(-7.8, 7.8))
        # Giữ vùng chữ chính thông thoáng
        if -5.85 < y < 4.95 and abs(x) < 3.92:
            continue
        r = float(rng.uniform(0.014, 0.032))
        col = GOLD_BRIGHT if rng.random() < 0.72 else (CRIMSON if rng.random() < 0.35 else IVORY)
        op = float(rng.uniform(0.28, 0.78))
        bg.add(Dot([x, y, 0], radius=r, color=col, fill_opacity=op))

    for pos, sz, col in (
        ([-4.08, 6.9, 0], 0.10, GOLD_BRIGHT),
        ([4.05, 6.0, 0], 0.085, GOLD),
        ([-4.12, 2.8, 0], 0.09, GOLD_BRIGHT),
        ([4.12, 2.3, 0], 0.08, CRIMSON),
        ([-3.95, -6.5, 0], 0.09, GOLD_BRIGHT),
        ([3.95, -6.8, 0], 0.10, GOLD),
        ([-2.1, 5.45, 0], 0.075, GOLD_BRIGHT),
        ([2.15, 5.55, 0], 0.075, GOLD),
    ):
        bg.add(make_diamond_star(pos, radius=sz, color=col, opacity=0.72))

    bg.set_z_index(-100)
    return bg


# --------------------------------------------------------------------------- #
# 6. Dựng cổng chào parabol Countdown chính xác tỉ lệ thực 1:1
# --------------------------------------------------------------------------- #
ARCH_ORIGIN = np.array([0.0, 1.02, 0.0])
ARCH_SCALE = 0.158  # 19 * 0.158 = 3.002 (rộng 6.004, cao 3.002 -> đỉnh y = 4.022)


def ap(x: float, y: float, origin=ARCH_ORIGIN, scale=ARCH_SCALE) -> np.ndarray:
    return np.array([origin[0] + x * scale, origin[1] + y * scale, 0.0])


def build_parab_points(x0: float, x1: float, n: int = 80, origin=ARCH_ORIGIN, scale=ARCH_SCALE):
    return [ap(u, y_parab(u), origin, scale) for u in np.linspace(x0, x1, n)]


def build_arch_regions(
    x: float,
    origin=ARCH_ORIGIN,
    scale=ARCH_SCALE,
    led_op=0.90,
    wing_op=0.28,
    top_op=0.34,
    show_decor=True,
    clock_time="00:00",
    clock_date="01/01/2027",
    clock_color=GOLD_BRIGHT,
) -> dict:
    """Dựng 3 vùng màu chính xác của cổng chào ứng với hoành độ C(x, y)."""
    x = float(np.clip(x, 1.5, HALF_W - 0.8))
    y = y_parab(x)

    # 1. Cánh trái & cánh phải (sao băng vàng, 6 tr/m^2)
    l_pts = [ap(-HALF_W, 0.0, origin, scale), ap(-x, 0.0, origin, scale), ap(-x, y, origin, scale)]
    l_pts.extend(build_parab_points(-x, -HALF_W, n=42, origin=origin, scale=scale)[1:])
    r_pts = [ap(x, 0.0, origin, scale), ap(HALF_W, 0.0, origin, scale)]
    r_pts.extend(build_parab_points(HALF_W, x, n=42, origin=origin, scale=scale)[1:])

    left_wing = Polygon(*l_pts, fill_color=GOLD, fill_opacity=wing_op, stroke_color=GOLD, stroke_width=1.4, stroke_opacity=0.65)
    right_wing = Polygon(*r_pts, fill_color=GOLD, fill_opacity=wing_op, stroke_color=GOLD, stroke_width=1.4, stroke_opacity=0.65)

    wing_decor = VGroup()
    if show_decor:
        # Tia sao băng dọc rơi trong 2 cánh bên (cắt chính xác dưới parabol)
        for frac in (0.20, 0.44, 0.68):
            for sign in (-1.0, 1.0):
                ux = sign * (x + frac * (HALF_W - x))
                top_u = y_parab(ux)
                if top_u > 1.2:
                    p_hi = ap(ux, top_u - 0.35, origin, scale)
                    p_lo = ap(ux, max(0.35, top_u * 0.25), origin, scale)
                    wing_decor.add(Line(p_hi, p_lo, color=GOLD_BRIGHT, stroke_width=1.5, stroke_opacity=0.58))
                    wing_decor.add(Dot(p_lo, radius=0.028, color=GOLD_BRIGHT, fill_opacity=0.90))

    wings = VGroup(left_wing, right_wing, wing_decor)

    # 2. Vòm trên (đèn laser Countdown, 10 tr/m^2)
    t_pts = build_parab_points(-x, x, n=64, origin=origin, scale=scale)
    t_pts.extend([ap(x, y, origin, scale), ap(-x, y, origin, scale)])
    top_poly = Polygon(*t_pts, fill_color=CRIMSON_DEEP, fill_opacity=top_op, stroke_color=CRIMSON, stroke_width=1.6, stroke_opacity=0.75)

    top_decor = VGroup()
    if show_decor:
        apex = ap(0.0, HEIGHT, origin, scale)
        n_beams = 7
        for i in range(n_beams):
            u = -x * 0.86 + (2.0 * x * 0.86) * i / (n_beams - 1)
            top_decor.add(Line(apex, ap(u, y + 0.05, origin, scale), color=CRIMSON, stroke_width=1.35, stroke_opacity=0.55))
        top_decor.add(Dot(apex, radius=0.055, color=GOLD_BRIGHT))

    top_arch = VGroup(top_poly, top_decor)

    # 3. Màn hình LED ABCD (2 tr/m^2)
    pA, pB = ap(-x, 0.0, origin, scale), ap(x, 0.0, origin, scale)
    pC, pD = ap(x, y, origin, scale), ap(-x, y, origin, scale)
    led_w = float(pB[0] - pA[0])
    led_h = float(pC[1] - pB[1])
    led_rect = Polygon(pA, pB, pC, pD, fill_color=LED_FILL, fill_opacity=led_op, stroke_color=LED_CYAN, stroke_width=3.0)
    led_bezel = Rectangle(
        width=max(0.1, led_w - 0.14), height=max(0.1, led_h - 0.14),
        fill_opacity=0, stroke_color=GOLD, stroke_width=1.0, stroke_opacity=0.45,
    ).move_to((pA + pC) / 2.0)

    clock_g = VGroup()
    if show_decor and led_w > 0.85 and led_h > 0.65:
        t_txt = Text(clock_time, font=SANS_FONT, font_size=40, color=clock_color, weight=BOLD)
        d_txt = Text(clock_date, font=SANS_FONT, font_size=18, color=SILVER_SUB, weight=BOLD)
        t_glow = t_txt.copy().set_stroke(color=GOLD, width=6, opacity=0.22).set_fill(opacity=0)
        main_t = VGroup(t_glow, t_txt)
        disp = VGroup(main_t, d_txt).arrange(DOWN, buff=0.14)
        max_cw = led_w * 0.80
        max_ch = led_h * 0.62
        if disp.width > max_cw:
            disp.scale_to_fit_width(max_cw)
        if disp.height > max_ch:
            disp.scale_to_fit_height(max_ch)
        disp.move_to((pA + pC) / 2.0)
        clock_g.add(disp)

    led_screen = VGroup(led_rect, led_bezel, clock_g)

    # Đường viền parabol (P) phát sáng vàng kim
    p_pts = build_parab_points(-HALF_W, HALF_W, n=120, origin=origin, scale=scale)
    parab_glow = VMobject(color=GOLD_BRIGHT, stroke_width=8.5, stroke_opacity=0.18).set_points_smoothly(p_pts)
    parab_line = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(p_pts)
    ground_line = Line(ap(-21.2, 0.0, origin, scale), ap(21.2, 0.0, origin, scale), color=SILVER_SUB, stroke_width=2.2)

    cd_line = DashedLine(pD, pC, color=CRIMSON, stroke_width=1.8, dash_length=0.10, stroke_opacity=0.90)

    return {
        "wings": wings,
        "top_arch": top_arch,
        "led": led_screen,
        "parab_glow": parab_glow,
        "parab_line": parab_line,
        "ground": ground_line,
        "cd_line": cd_line,
        "pts": {"A": pA, "B": pB, "C": pC, "D": pD},
        "y": y,
    }


def make_mini_arch_icon() -> VGroup:
    """Biểu tượng cổng chào mini phát sáng cạnh tiêu đề Hồi 1."""
    sc = 0.019
    org = np.array([0.0, 0.0, 0.0])
    pts = [np.array([u * sc, y_parab(u) * sc, 0.0]) for u in np.linspace(-HALF_W, HALF_W, 45)]
    arch = VMobject(color=GOLD, stroke_width=2.4).set_points_smoothly(pts)
    ground = Line([-0.40, 0, 0], [0.40, 0, 0], color=SILVER_SUB, stroke_width=1.4)
    w = 2.0 * X0 * sc
    h = Y0 * sc
    led = Rectangle(width=w, height=h, fill_color=LED_FILL, fill_opacity=0.90, stroke_color=LED_CYAN, stroke_width=1.6)
    led.move_to([0, h / 2.0, 0])
    top_dot = Dot([0, HEIGHT * sc, 0], radius=0.032, color=GOLD_BRIGHT)
    g = VGroup(arch, led, ground, top_dot)
    g.shift(-g.get_center() + org)
    return g


def make_arch_axes(origin=ARCH_ORIGIN, scale=ARCH_SCALE) -> VGroup:
    """Hệ trục Oxy gọn gàng gắn trên cổng chào."""
    ox = Arrow(ap(-21.2, 0.0, origin, scale), ap(21.8, 0.0, origin, scale), buff=0, color=AXIS_COL, stroke_width=2.0, tip_length=0.14)
    oy = Arrow(ap(0.0, -0.5, origin, scale), ap(0.0, 22.8, origin, scale), buff=0, color=AXIS_COL, stroke_width=2.0, tip_length=0.14)
    lx = MathTex("x", font_size=22, color=SILVER_SUB).next_to(ox.get_end(), RIGHT, buff=0.08)
    ly = MathTex("y", font_size=22, color=SILVER_SUB).next_to(oy.get_end(), UP, buff=0.06)
    lo = MathTex("O", font_size=20, color=SILVER_SUB).next_to(ap(0, 0, origin, scale), DL, buff=0.06)
    return VGroup(ox, oy, lx, ly, lo)


def make_region_legend() -> VGroup:
    """Chú giải 3 khu vực đơn giá gọn đẹp đặt dưới header."""
    def item(col, txt, price_tex):
        sw = Square(side_length=0.17, fill_color=col, fill_opacity=0.72, stroke_color=col, stroke_width=1.2)
        lab = make_inline_row([T(txt, SILVER_SUB), M_(price_tex, col)], text_size=18, buff=0.06)
        lab.next_to(sw, RIGHT, buff=0.08)
        return VGroup(sw, lab)

    return VGroup(
        item(LED_CYAN, "LED:", r"2"),
        item(GOLD, "Cánh:", r"6"),
        item(CRIMSON, "Vòm:", r"10"),
        make_inline_row([M_(r"(\text{tr/m}^2)", SILVER_SUB)], text_size=16),
    ).arrange(RIGHT, buff=0.22)


# --------------------------------------------------------------------------- #
# 7. Lớp Scene chính
# --------------------------------------------------------------------------- #
class CongChaoCountdown2027Scene(StudioMathScene):
    def setup(self):
        super().setup()
        self.remove(self.background)
        self.camera.background_color = NYE_BG
        self.nye_bg = build_nye_background()
        self.add(self.nye_bg)
        self.center_watermark.set_opacity(0.025)

    def page(self, paragraphs, gaps, top=None):
        cursor = (Z2_STAGE[1] - 0.14) if top is None else top
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, cursor - para.get_top()[1], 0])
            cursor = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus(page, keep):
        return AnimationGroup(*[
            para.animate.set_opacity(1.0 if any(para is k for k in keep) else 0.28)
            for para in page
        ])

    # ------------------------------------------------------------------ #
    # Cảnh mở đầu (cold_open): Cổng chào Countdown 2027 sống động ngay khung 1
    # ------------------------------------------------------------------ #
    def cold_open(self):
        org = np.array([-0.18, 0.88, 0.0])
        sc = 0.155  # rộng 5.89, cao 2.945 -> đỉnh 3.825
        x_tr = ValueTracker(4.8)

        # Đường bao parabol + mặt đất cố định
        p_pts = build_parab_points(-HALF_W, HALF_W, n=120, origin=org, scale=sc)
        parab_glow = VMobject(color=GOLD_BRIGHT, stroke_width=9.0, stroke_opacity=0.20).set_points_smoothly(p_pts)
        parab_line = VMobject(color=GOLD, stroke_width=3.8).set_points_smoothly(p_pts)
        ground = Line(ap(-20.6, 0.0, org, sc), ap(20.6, 0.0, org, sc), color=GOLD_DEEP, stroke_width=2.4, stroke_opacity=0.85)

        # Huy hiệu nhỏ phía trên cổng chào
        top_badge = Text("COUNTDOWN  01 / 01 / 2027", font=SANS_FONT, font_size=24, color=GOLD_BRIGHT, weight=BOLD)
        top_badge.move_to([0, 4.92, 0])
        top_glow = top_badge.copy().set_stroke(color=GOLD, width=6, opacity=0.22).set_fill(opacity=0)

        def build_dynamic_arch():
            reg = build_arch_regions(
                x_tr.get_value(), origin=org, scale=sc,
                led_op=0.88, wing_op=0.28, top_op=0.34,
                show_decor=True, clock_time="00:00", clock_date="01/01/2027", clock_color=GOLD_BRIGHT,
            )
            return VGroup(reg["wings"], reg["top_arch"], reg["led"])

        dyn_arch = always_redraw(build_dynamic_arch)

        dim_w = nye_dim_brace(ap(-HALF_W, 0, org, sc), ap(HALF_W, 0, org, sc), r"38\text{ m}", offset=-0.46, color=SILVER_SUB, font_size=23)
        dim_h = Line(ap(HALF_W + 1.1, 0, org, sc), ap(HALF_W + 1.1, HEIGHT, org, sc), color=SILVER_SUB, stroke_width=1.6, stroke_opacity=0.65)
        h_tick_b = Line(ap(HALF_W + 0.6, 0, org, sc), ap(HALF_W + 1.6, 0, org, sc), color=SILVER_SUB, stroke_width=1.4, stroke_opacity=0.65)
        h_tick_t = Line(ap(0.4, HEIGHT, org, sc), ap(HALF_W + 1.6, HEIGHT, org, sc), color=SILVER_SUB, stroke_width=1.1, stroke_opacity=0.40)
        h_lab = MathTex(r"19\text{ m}", font_size=21, color=SILVER_SUB).next_to(dim_h, RIGHT, buff=0.07)
        dim_h_g = VGroup(dim_h, h_tick_b, DashedLine(h_tick_t.get_start(), h_tick_t.get_end(), color=SILVER_SUB, stroke_width=1.1, stroke_opacity=0.45, dash_length=0.10), h_lab)

        stage_check = VGroup(ground, parab_line, dim_w, dim_h_g, top_badge)
        self.assert_layout_safe(stage_check, "vung2", "hook_stage")

        q_line = make_inline_row(
            [T("Chi phí nhỏ nhất", IVORY), M_(r"\boldsymbol{= \;?}", GOLD_BRIGHT)],
            text_size=40, buff=0.16, weight=BOLD,
        ).move_to([0, -2.25, 0])
        sub_line = make_inline_row(
            [T("Cổng chào Countdown", SILVER_SUB), M_(r"01/01/2027.", GOLD)],
            text_size=26, buff=0.10,
        ).next_to(q_line, DOWN, buff=0.28)
        self.assert_layout_safe(VGroup(q_line, sub_line), "vung3", "hook_text")

        # Khung hình đầu tiên đã đầy đủ (làm ảnh bìa TikTok nổi bật)
        self.add(top_glow, top_badge, dyn_arch, ground, parab_glow, parab_line, dim_w, dim_h_g, q_line, sub_line)
        self.speak(
            "s1_0",
            Succession(
                x_tr.animate.set_value(13.8),
                x_tr.animate.set_value(X0),
            ),
            pause=0.35,
            max_anim=2.6,
        )
        # Đóng băng ở vị trí tối ưu X0 để tránh glitch khi FadeOut
        dyn_arch.clear_updaters()
        static_arch = build_dynamic_arch()
        self.remove(dyn_arch)
        self.add(static_arch)
        q_mark = MathTex(r"\boldsymbol{?}", font_size=34, color=GOLD_BRIGHT)
        q_tag = tag_with_bg(q_mark, NYE_BG, 0.90, 0.06).move_to(ap(X0, Y0, org, sc) + UR * 0.28)
        self.play(FadeIn(q_tag, scale=0.8), run_time=0.25)
        self.mark_qa("hoi1_hook")

        return VGroup(top_glow, top_badge, static_arch, ground, parab_glow, parab_line, dim_w, dim_h_g, q_tag, q_line, sub_line)

    def construct(self):
        # ================= HỒI 1: HOOK & ĐỌC NGUYÊN VĂN ĐỀ =================
        hook_all = self.cold_open()

        title = nye_title(r"Cổng chào $2027$")
        step1 = nye_step_label("Đề bài · Countdown 2027")

        mini = make_mini_arch_icon()
        mini.next_to(title[0], RIGHT, buff=0.24)
        mini.set_y(TITLE_Y)
        if mini.get_right()[0] > SAFE_X:
            mini.shift(LEFT * (mini.get_right()[0] - SAFE_X))
        assert mini.get_left()[0] > title[0].get_right()[0] + 0.10, "mini_icon đè tiêu đề"
        w = self.watermark
        overlap_w = (
            mini.get_left()[0] < w.get_right()[0] and mini.get_right()[0] > w.get_left()[0]
            and mini.get_bottom()[1] < w.get_top()[1] and mini.get_top()[1] > w.get_bottom()[1]
        )
        assert not overlap_w, "mini_icon đè watermark"

        # Trang 1 đề bài (nguyên văn theo image.png)
        p1 = make_paragraph([
            ("b", "Chủ đề: ", GOLD_BRIGHT),
            ("b", "Giây cuối cùng từ 2026 bước sang 2027", IVORY),
            ("br",),
            ("t", "Tại quảng trường trung tâm, ban tổ chức đại nhạc hội ", IVORY),
            ("b", "Countdown đón Tết Dương lịch 01/01/2027 ", GOLD_BRIGHT),
            ("t", "dựng một cổng chào sân khấu có mặt tiền dạng hình phẳng giới hạn bởi mặt đất và một ", IVORY),
            ("b", "đường parabol ", IVORY),
            ("m", r"(P)", GOLD),
            ("t", " đối xứng qua trục thẳng đứng. Chân cổng rộng ", IVORY),
            ("m", r"38\text{ m}", GOLD_BRIGHT),
            ("t", ", đỉnh vòm cao ", IVORY),
            ("m", r"19\text{ m}", GOLD_BRIGHT),
            ("t", " so với mặt đất.", IVORY),
        ], text_size=26, color=IVORY)
        p2 = make_paragraph([
            ("t", "Bên trong cổng, người ta lắp một ", IVORY),
            ("b", "màn hình LED hình chữ nhật ", LED_CYAN),
            ("m", r"ABCD", LED_CYAN),
            ("t", " nội tiếp để đếm ngược tới khoảnh khắc ", IVORY),
            ("b", "00:00 — 01/01/2027 ", GOLD_BRIGHT),
            ("t", "(cạnh đáy ", IVORY),
            ("m", r"AB", IVORY),
            ("t", " nằm trên mặt đất, hai đỉnh ", IVORY),
            ("m", r"C, D", IVORY),
            ("t", " nằm trên ", IVORY),
            ("m", r"(P)", GOLD),
            ("t", "). Phần mặt cổng còn lại được đường thẳng ", IVORY),
            ("m", r"CD", IVORY),
            ("t", " chia thành hai khu vực:", IVORY),
        ], text_size=26, color=IVORY)
        page1 = self.page([p1, p2], [0.55, 0.0], top=Z2_STAGE[1] - 0.50)
        self.assert_layout_safe(page1, "vung2_3", "hoi1_de_trang1")

        self.speak(
            "s1_1",
            FadeOut(hook_all, shift=UP * 0.2),
            smooth_write(title[0]),
            Create(title[1]),
            smooth_reveal(step1),
            smooth_reveal(mini),
            smooth_reveal(page1),
            pause=0.32,
        )
        self.speak("s1_2", self.focus(page1, [p1]), pause=0.32)
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.55)
        self.mark_qa("hoi1_de_trang1")

        # Trang 2 đề bài (3 khu vực đơn giá, ghi chú cấp số cộng & câu hỏi)
        p3 = make_paragraph([
            ("b", "• Màn hình LED (", LED_CYAN),
            ("m", r"ABCD", LED_CYAN),
            ("b", "): ", LED_CYAN),
            ("t", "đơn giá ", IVORY),
            ("b", "2 triệu đồng/", GOLD_BRIGHT),
            ("m", r"\text{m}^2", GOLD_BRIGHT),
            ("t", ".", IVORY),
        ], text_size=26, color=IVORY, indent=0.14)
        p4 = make_paragraph([
            ("b", "• Hai cánh bên ", GOLD),
            ("t", "(phần dưới đường thẳng ", SILVER_SUB),
            ("m", r"CD", SILVER_SUB),
            ("t", ", nằm ngoài màn hình LED): lắp mành đèn sao băng vàng với đơn giá ", IVORY),
            ("b", "6 triệu đồng/", GOLD_BRIGHT),
            ("m", r"\text{m}^2", GOLD_BRIGHT),
            ("t", ".", IVORY),
        ], text_size=26, color=IVORY, indent=0.14)
        p5 = make_paragraph([
            ("b", "• Phần vòm trên ", CRIMSON),
            ("t", "(giữa parabol ", SILVER_SUB),
            ("m", r"(P)", SILVER_SUB),
            ("t", " và đường thẳng ", SILVER_SUB),
            ("m", r"CD", SILVER_SUB),
            ("t", "): lắp cụm đèn laser Countdown với đơn giá ", IVORY),
            ("b", "10 triệu đồng/", GOLD_BRIGHT),
            ("m", r"\text{m}^2", GOLD_BRIGHT),
            ("t", ".", IVORY),
        ], text_size=26, color=IVORY, indent=0.14)
        p6 = make_paragraph([
            ("i", "(Đơn giá 3 khu vực tạo thành cấp số cộng đẹp mắt: 2 – 6 – 10 triệu đồng/", GOLD_BRIGHT),
            ("m", r"\text{m}^2", GOLD_BRIGHT),
            ("i", ")", GOLD_BRIGHT),
        ], text_size=24, color=GOLD_BRIGHT)
        p7 = make_paragraph([
            ("t", "Hỏi tổng chi phí thi công toàn bộ mặt cổng chào ", IVORY),
            ("b", "nhỏ nhất ", GOLD_BRIGHT),
            ("t", "bằng bao nhiêu ", IVORY),
            ("b", "triệu đồng", GOLD_BRIGHT),
            ("t", "? ", IVORY),
            ("i", "(Làm tròn kết quả đến hàng đơn vị).", SILVER_SUB),
        ], text_size=27, color=IVORY)
        page2 = self.page([p3, p4, p5, p6, p7], [0.38, 0.38, 0.50, 0.52, 0.0], top=Z2_STAGE[1] - 0.30)
        self.assert_layout_safe(page2, "vung2_3", "hoi1_de_trang2")

        self.speak(
            "s1_4",
            FadeOut(page1, shift=UP * 0.2),
            smooth_reveal(page2),
            self.focus(page2, [p3, p4]),
            pause=0.32,
        )
        self.speak("s1_5", self.focus(page2, [p5, p6]), pause=0.32)
        self.speak("s1_6", self.focus(page2, [p7]), pause=0.72)
        self.mark_qa("hoi1_de_trang2")

        # ================= HỒI 2: TÓM TẮT & DỰNG HÌNH =================
        step2 = nye_step_label("Tóm tắt đề")
        arch_reg2 = build_arch_regions(X0, origin=ARCH_ORIGIN, scale=ARCH_SCALE, show_decor=True, clock_time="00:00", clock_date="01/01/2027")
        axes2 = make_arch_axes(ARCH_ORIGIN, ARCH_SCALE)
        pts2 = arch_reg2["pts"]
        dot_A = labeled_dot(pts2["A"], "A", DL, LED_CYAN, bg_color=NYE_BG, buff=0.10, font_size=24)
        dot_B = labeled_dot(pts2["B"], "B", DR, LED_CYAN, bg_color=NYE_BG, buff=0.10, font_size=24)
        dot_C = labeled_dot(pts2["C"], "C", UR, LED_CYAN, bg_color=NYE_BG, buff=0.10, font_size=24)
        dot_D = labeled_dot(pts2["D"], "D", UL, LED_CYAN, bg_color=NYE_BG, buff=0.10, font_size=24)
        lab_V = tag_with_bg(MathTex(r"(0;\,19)", font_size=20, color=GOLD_BRIGHT), NYE_BG, 0.90, 0.04).next_to(ap(0, HEIGHT), UR, buff=0.06)
        lab_L = MathTex(r"-19", font_size=19, color=SILVER_SUB).next_to(ap(-HALF_W, 0), DOWN, buff=0.10)
        lab_R = MathTex(r"19", font_size=19, color=SILVER_SUB).next_to(ap(HALF_W, 0), DOWN, buff=0.10)
        dim_w2 = nye_dim_brace(ap(-HALF_W, 0), ap(HALF_W, 0), r"38\text{ m}", offset=-0.56, color=SILVER_SUB, font_size=22)
        legend2 = make_region_legend().move_to([0, 5.38, 0])

        arch_group2 = VGroup(
            arch_reg2["wings"], arch_reg2["top_arch"], arch_reg2["led"],
            arch_reg2["ground"], axes2, arch_reg2["parab_glow"], arch_reg2["parab_line"],
            arch_reg2["cd_line"], dot_A, dot_B, dot_C, dot_D, lab_V, lab_L, lab_R, dim_w2, legend2,
        )
        self.assert_layout_safe(arch_group2, "vung2", "hoi2_arch")

        r1 = row(T("Parabol"), M_(r"(P)", GOLD), T("rộng"), M_(r"38\text{ m},"), T("cao"), M_(r"19\text{ m}."))
        r2 = row(T("Đơn giá:"), M_(r"2;\; 6;\; 10", GOLD_BRIGHT), T("triệu đồng/"), M_(r"\text{m}^2."))
        r3 = row(T("Ba mức giá lập cấp số cộng công sai"), M_(r"d = 4.", GOLD_BRIGHT))
        g2 = layout_left_column([r1, r2, r3], top_y=-1.20, buff=0.28)
        q_box = make_box(
            VGroup(
                row(T("Tìm tổng chi phí nhỏ nhất", IVORY), M_(r"T_{\min}", GOLD_BRIGHT), size=25),
                row(T("(triệu đồng, làm tròn hàng đơn vị).", SILVER_SUB), size=22),
            ).arrange(DOWN, buff=0.14),
            border_color=GOLD, fill_color=CARD_BG, fill_opacity=0.94,
        ).move_to([0, -4.55, 0])
        self.assert_layout_safe(VGroup(g2, q_box), "vung3", "hoi2_text")

        self.speak(
            "s2_1",
            FadeOut(page2, shift=UP * 0.25),
            FadeOut(mini, shift=UP * 0.1),
            FadeOut(step1, shift=UP * 0.08),
            smooth_reveal(step2),
            FadeIn(legend2),
            Create(axes2),
            FadeIn(arch_reg2["ground"]),
            Create(arch_reg2["parab_line"]),
            FadeIn(arch_reg2["parab_glow"]),
            FadeIn(VGroup(lab_V, lab_L, lab_R, dim_w2)),
            smooth_reveal(r1),
            pause=0.32,
        )
        self.speak(
            "s2_2",
            FadeIn(arch_reg2["wings"]),
            FadeIn(arch_reg2["top_arch"]),
            FadeIn(arch_reg2["led"]),
            FadeIn(arch_reg2["cd_line"]),
            FadeIn(VGroup(dot_A, dot_B, dot_C, dot_D)),
            smooth_reveal(r2),
            pause=0.32,
        )
        self.speak(
            "s2_3",
            pulse(arch_reg2["led"]),
            smooth_reveal(r3),
            smooth_reveal(q_box),
            pause=0.72,
        )
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3 - BƯỚC 1: PARABOL (P) & TỔNG DIỆN TÍCH S =================
        step31 = nye_step_label("Bước 1 · Parabol (P)")
        assert step31.get_right()[0] < self.watermark.get_left()[0] - 0.15, "step31 chạm watermark"
        pin1 = nye_pin_note([T("Gốc"), M_("O"), T("tại trung điểm chân cổng")])

        # Quét miền tổng diện tích S từ -19 đến 19
        sweep_tr = ValueTracker(-HALF_W)

        def build_sweep():
            b = sweep_tr.get_value()
            if b <= -HALF_W + 0.2:
                return VMobject()
            us = np.linspace(-HALF_W, b, 90)
            pts = [ap(-HALF_W, 0)] + [ap(u, y_parab(u)) for u in us] + [ap(b, 0)]
            return Polygon(*pts, fill_color=GOLD, fill_opacity=0.30, stroke_width=0)

        sweep_area = always_redraw(build_sweep)
        s_badge = tag_with_bg(
            MathTex(r"S = \dfrac{1444}{3}\text{ m}^2", font_size=26, color=GOLD_BRIGHT),
            NYE_BG, 0.92, 0.09,
        ).move_to(ap(0, 8.2))
        s_badge.set_z_index(12)

        b1_1 = row(T("Chọn"), M_(r"O"), T("là trung điểm chân cổng, đỉnh"), M_(r"(0;\,19)."))
        b1_2 = row(M_(r"(P): y = 19 - ax^2"), T("qua"), M_(r"(19;\,0) \implies a = \dfrac{1}{19}."))
        b1_3 = row(T("Vậy"), M_(r"(P): y = 19 - \dfrac{x^2}{19}", GOLD_BRIGHT), M_(r"(-19 \le x \le 19)."))
        b1_4 = row(T("Tổng DT:"), M_(r"S = \int_{-19}^{19}\!\left(19 - \dfrac{x^2}{19}\right)dx = \dfrac{1444}{3}\text{ m}^2.", GOLD))
        g31 = layout_left_column([b1_1, b1_2, b1_3, b1_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak(
            "s3_1",
            FadeOut(g2, shift=UP * 0.08),
            FadeOut(q_box, shift=UP * 0.08),
            FadeOut(step2, shift=UP * 0.08),
            FadeOut(legend2, shift=UP * 0.06),
            smooth_reveal(step31),
            smooth_reveal(pin1),
            FadeOut(VGroup(arch_reg2["wings"], arch_reg2["top_arch"], arch_reg2["led"], arch_reg2["cd_line"])),
            FadeOut(VGroup(dot_A, dot_B, dot_C, dot_D)),
            smooth_reveal(b1_1),
            pulse(lab_V),
            pause=0.32,
        )
        self.speak(
            "s3_2",
            smooth_write(b1_2),
            smooth_write(b1_3),
            flash_edge(arch_reg2["parab_line"], GOLD_BRIGHT),
            pause=0.32,
        )
        self.add(sweep_area)
        self.speak(
            "s3_3",
            sweep_tr.animate.set_value(HALF_W),
            smooth_write(b1_4),
            smooth_reveal(s_badge),
            pause=0.72,
        )
        sweep_area.clear_updaters()
        sweep_static = build_sweep()
        self.remove(sweep_area)
        self.add(sweep_static)
        self.mark_qa("hoi3_buoc1_parabol")

        # ================= HỒI 3 - BƯỚC 2a: BA DIỆN TÍCH THÀNH PHẦN =================
        step32 = nye_step_label("Bước 2 · Lập hàm chi phí")
        pin2 = nye_pin_note([T("Đặt"), M_(r"C(x;\,y)"), T("với"), M_(r"0 < x < 19")])

        # Dựng lại rõ nét các vùng S1 (LED) và S3 (vòm trên)
        arch_reg3 = build_arch_regions(X0, origin=ARCH_ORIGIN, scale=ARCH_SCALE, led_op=0.88, wing_op=0.20, top_op=0.40, show_decor=False)
        pts3 = arch_reg3["pts"]
        dC3 = labeled_dot(pts3["C"], r"C(x;y)", UR, LED_CYAN, bg_color=NYE_BG, buff=0.08, font_size=21)
        dD3 = labeled_dot(pts3["D"], "D", UL, LED_CYAN, bg_color=NYE_BG, buff=0.08, font_size=21)
        dA3 = labeled_dot(pts3["A"], "A", DL, LED_CYAN, bg_color=NYE_BG, buff=0.08, font_size=21)
        dB3 = labeled_dot(pts3["B"], "B", DR, LED_CYAN, bg_color=NYE_BG, buff=0.08, font_size=21)
        lbl_s1 = tag_with_bg(MathTex(r"S_1", font_size=29, color=LED_CYAN), LED_FILL, 0.92, 0.06).move_to(ap(0, Y0 * 0.48))
        lbl_s3 = tag_with_bg(MathTex(r"S_3", font_size=24, color=CRIMSON), NYE_BG, 0.88, 0.04).move_to(ap(0, Y0 + (HEIGHT - Y0) * 0.46))
        lbl_s2l = tag_with_bg(MathTex(r"S_2", font_size=22, color=GOLD_BRIGHT), NYE_BG, 0.88, 0.04).move_to(ap(-11.8, 4.2))
        lbl_s2r = tag_with_bg(MathTex(r"S_2", font_size=22, color=GOLD_BRIGHT), NYE_BG, 0.88, 0.04).move_to(ap(11.8, 4.2))
        s_tags = VGroup(lbl_s1, lbl_s3, lbl_s2l, lbl_s2r)
        s_tags.set_z_index(12)

        b2a_1 = row(T("Đặt"), M_(r"C(x;\,y)"), T("với"), M_(r"0 < x < 19,\; y = 19 - \dfrac{x^2}{19}."))
        b2a_2 = row(T("LED:"), M_(r"S_1 = 2xy = 38x - \dfrac{2x^3}{19}.", LED_CYAN))
        b2a_3 = row(T("Vòm trên cao"), M_(r"19 - y = \dfrac{x^2}{19},"), T("rộng"), M_(r"2x:"))
        b2a_4 = row(M_(r"S_3 = \dfrac{2}{3}\cdot 2x \cdot \dfrac{x^2}{19} = \dfrac{4x^3}{57}.", CRIMSON))
        g32a = layout_left_column([b2a_1, b2a_2, b2a_3, b2a_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g32a, "vung3", "buoc2a")

        self.speak(
            "s3_4",
            FadeOut(g31, shift=UP * 0.08),
            FadeOut(sweep_static),
            FadeOut(s_badge),
            FadeOut(pin1, shift=UP * 0.08),
            FadeOut(step31, shift=UP * 0.08),
            smooth_reveal(step32),
            smooth_reveal(pin2),
            FadeIn(VGroup(arch_reg3["wings"], arch_reg3["top_arch"], arch_reg3["led"], arch_reg3["cd_line"])),
            FadeIn(VGroup(dA3, dB3, dC3, dD3, lbl_s1, lbl_s2l, lbl_s2r)),
            smooth_reveal(b2a_1),
            smooth_write(b2a_2),
            pause=0.32,
        )
        self.speak(
            "s3_5",
            FadeIn(lbl_s3),
            smooth_reveal(b2a_3),
            smooth_write(b2a_4),
            pulse(lbl_s1),
            pause=0.55,
        )
        self.mark_qa("hoi3_buoc2a_dientich")

        # ================= HỒI 3 - BƯỚC 2b: MẸO CẤP SỐ CỘNG 2 - 6 - 10 =================
        b2b_1 = row(T("Vì"), M_(r"2,\; 6,\; 10", GOLD_BRIGHT), T("là cấp số cộng:"))
        b2b_2 = row(M_(r"T = 2S_1 + 6S_2 + 10S_3 = 6(S_1+S_2+S_3) + 4(S_3-S_1)"))
        b2b_3 = row(M_(r"= 6\cdot\dfrac{1444}{3} + 4\!\left(\dfrac{4x^3}{57} - 38x + \dfrac{2x^3}{19}\right)."))
        b2b_4 = row(M_(r"T(x) = 2888 + \dfrac{40}{57}x^3 - 152x", GOLD_BRIGHT), T("(triệu đồng)."))
        g32b = layout_left_column([b2b_1, b2b_2, b2b_3, b2b_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g32b, "vung3", "buoc2b")

        self.speak(
            "s3_6",
            FadeOut(g32a, shift=UP * 0.08),
            smooth_reveal(b2b_1),
            smooth_write(b2b_2),
            pause=0.32,
        )
        self.speak(
            "s3_7",
            smooth_write(b2b_3),
            smooth_write(b2b_4),
            pulse(arch_reg3["wings"]),
            pause=0.72,
        )
        self.mark_qa("hoi3_buoc2b_chiphi")

        # ================= HỒI 4 - BƯỚC 3: ĐỒ THỊ T(x) & CỰC TIỂU 2026,96 =================
        step4 = nye_step_label("Bước 3 · Cực tiểu")
        assert step4.get_right()[0] < self.watermark.get_left()[0] - 0.15, "step4 chạm watermark"
        old_arch_all = VGroup(
            arch_reg3["wings"], arch_reg3["top_arch"], arch_reg3["led"],
            arch_reg3["cd_line"], arch_reg2["ground"], axes2,
            arch_reg2["parab_glow"], arch_reg2["parab_line"],
            lab_V, lab_L, lab_R, dim_w2, dA3, dB3, dC3, dD3, s_tags,
        )

        # Đồ thị T(x) trên [0, 19], y ∈ [1600, 5000]
        ax_t = nye_axes(x_range=[0, 19.6, 5], y_range=[1600, 5050, 1000], x_length=6.45, y_length=4.05)
        ax_t.move_to([0.0, 2.02, 0.0])

        t_labels = VGroup(
            make_inline_row([M_("x", SILVER_SUB), T("(m)", SILVER_SUB)], text_size=18, buff=0.05)
            .next_to(ax_t.x_axis.get_end(), UP, buff=0.14).shift(LEFT * 0.12),
            make_inline_row([M_("T(x)", GOLD_BRIGHT), T("(tr)", SILVER_SUB)], text_size=18, buff=0.05)
            .next_to(ax_t.y_axis.get_end(), RIGHT, buff=0.12).shift(DOWN * 0.04),
        )
        for tx in (0, 5, 10, 15, 19):
            t_labels.add(MathTex(str(tx), font_size=18, color=SILVER_SUB).next_to(ax_t.c2p(tx, 1600), DOWN, buff=0.09))
        for ty in (2000, 3000, 4000, 5000):
            t_labels.add(MathTex(str(ty), font_size=18, color=SILVER_SUB).next_to(ax_t.c2p(0, ty), LEFT, buff=0.09))

        t_curve = smooth_curve(ax_t, cost_t, 0.0, 19.0, color=GOLD, num_points=420).set_stroke(width=4.0)
        t_glow = t_curve.copy().set_stroke(color=GOLD_BRIGHT, width=8.5, opacity=0.16)
        p_t0 = ax_t.c2p(0, cost_t(0))
        dot_t0 = Dot(p_t0, radius=0.06, color=SILVER_SUB)
        lbl_t0 = tag_with_bg(MathTex(r"2888", font_size=19, color=SILVER_SUB), NYE_BG, 0.90, 0.04).next_to(p_t0, UR, buff=0.08).shift(RIGHT * 0.04)

        self.assert_layout_safe(VGroup(ax_t, t_labels), "vung2", "hoi4_t_graph")

        b3_1 = row(M_(r"T'(x) = \dfrac{40}{19}x^2 - 152 = 0 \iff x^2 = \dfrac{361}{5}."))
        b3_2 = row(T("Với"), M_(r"x \in (0;\,19):"), M_(r"x_0 = \dfrac{19}{\sqrt{5}} \approx 8{,}50\text{ m}", GOLD_BRIGHT), M_(r"(y_0 = 15{,}2\text{ m})."))
        b3_3 = row(M_(r"T'(x)"), T("đổi dấu"), M_(r"(-) \to (+)"), T("nên"), M_(r"T(x)"), T("nhỏ nhất tại"), M_(r"x_0."))
        b3_4 = row(M_(r"T_{\min} = 2888 - \dfrac{5776\sqrt{5}}{15} \approx 2026{,}96", GOLD_BRIGHT), T("triệu đồng."))
        g4 = layout_left_column([b3_1, b3_2, b3_3, b3_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g4, "vung3", "buoc3")

        self.speak(
            "s4_1",
            FadeOut(old_arch_all, shift=UP * 0.15),
            FadeOut(g32b, shift=UP * 0.08),
            FadeOut(pin2, shift=UP * 0.08),
            FadeOut(step32, shift=UP * 0.08),
            smooth_reveal(step4),
            Create(ax_t),
            FadeIn(t_labels),
            smooth_write(t_curve),
            FadeIn(t_glow),
            FadeIn(VGroup(dot_t0, lbl_t0)),
            smooth_write(b3_1),
            pause=0.32,
        )

        tx_slide = ValueTracker(1.2)
        mover_t = always_redraw(lambda: VGroup(
            DashedLine(ax_t.c2p(tx_slide.get_value(), 1600), ax_t.c2p(tx_slide.get_value(), cost_t(tx_slide.get_value())), color=GOLD_BRIGHT, stroke_width=1.8, dash_length=0.09),
            Dot(ax_t.c2p(tx_slide.get_value(), cost_t(tx_slide.get_value())), radius=0.095, color=GOLD_BRIGHT),
        ))
        self.add(mover_t)

        self.speak(
            "s4_2",
            tx_slide.animate.set_value(X0),
            smooth_write(b3_2),
            pause=0.32,
        )
        mover_t.clear_updaters()
        p_min = ax_t.c2p(X0, T_MIN)
        tan_min = Line(ax_t.c2p(X0 - 3.6, T_MIN), ax_t.c2p(X0 + 3.6, T_MIN), color=CRIMSON, stroke_width=2.4)
        min_static = VGroup(
            DashedLine(ax_t.c2p(X0, 1600), p_min, color=GOLD_BRIGHT, stroke_width=2.0, dash_length=0.09),
            DashedLine(ax_t.c2p(0, T_MIN), p_min, color=GOLD_BRIGHT, stroke_width=1.8, dash_length=0.09),
            tan_min,
            Circle(radius=0.18, color=GOLD_BRIGHT, stroke_width=2.2, stroke_opacity=0.65).move_to(p_min),
            Dot(p_min, radius=0.10, color=GOLD_BRIGHT),
            tag_with_bg(MathTex(r"x_0 \approx 8{,}50", font_size=20, color=GOLD_BRIGHT), NYE_BG, 0.90, 0.04).next_to(ax_t.c2p(X0, 1600), UP, buff=0.10),
            tag_with_bg(MathTex(r"2026{,}96", font_size=21, color=GOLD_BRIGHT), NYE_BG, 0.90, 0.04).next_to(p_min, UP, buff=0.22),
        )
        self.remove(mover_t)
        self.add(min_static)

        self.speak(
            "s4_3",
            smooth_reveal(b3_3),
            pulse(min_static[4]),
            pause=0.32,
        )
        self.speak(
            "s4_4",
            smooth_write(b3_4),
            pulse(min_static[6]),
            pause=0.72,
        )
        self.mark_qa("hoi4_buoc3_cuc_tieu")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        step5 = nye_step_label("Tổng kết")
        graph_all = VGroup(ax_t, t_labels, t_curve, t_glow, dot_t0, lbl_t0, min_static)

        # Quay lại cổng chào tối ưu với đồng hồ 23:59:59 — giây cuối năm 2026!
        arch_pre = build_arch_regions(
            X0, origin=ARCH_ORIGIN, scale=ARCH_SCALE,
            led_op=0.90, wing_op=0.28, top_op=0.34,
            show_decor=True, clock_time="23:59:59", clock_date="31/12/2026", clock_color=CRIMSON,
        )
        opt_arch_pre = VGroup(
            arch_pre["wings"], arch_pre["top_arch"], arch_pre["led"],
            arch_pre["ground"], arch_pre["parab_glow"], arch_pre["parab_line"], arch_pre["cd_line"],
        )
        opt_dims = VGroup(
            nye_dim_brace(ap(-X0, 0), ap(X0, 0), r"2x_0 \approx 16{,}99\text{ m}", offset=-0.46, color=LED_CYAN, font_size=21),
            tag_with_bg(MathTex(r"y_0 = 15{,}2\text{ m}", font_size=21, color=GOLD_BRIGHT), NYE_BG, 0.90, 0.05).next_to(ap(X0, Y0), UR, buff=0.06),
        )

        sum1 = row(T("1. Đặt gốc"), M_("O"), T("tại tâm chân cổng, lập"), M_("(P)"), T("và tính"), M_("S."))
        sum2 = row(T("2. Tận dụng CSC"), M_("2 - 6 - 10", GOLD_BRIGHT), T("để khử vùng"), M_("S_2."))
        sum3 = row(T("3. Khảo sát hàm bậc ba"), M_("T(x)"), T("tìm cực tiểu"), M_(r"\approx 2026{,}96.", GOLD_BRIGHT))
        g5 = layout_left_column([sum1, sum2, sum3], top_y=-1.45, buff=0.38)
        self.assert_layout_safe(g5, "vung3", "hoi5")

        self.speak(
            "s5_1",
            FadeOut(graph_all, shift=UP * 0.15),
            FadeOut(g4, shift=UP * 0.08),
            FadeOut(step4, shift=UP * 0.08),
            smooth_reveal(step5),
            FadeIn(opt_arch_pre),
            FadeIn(opt_dims),
            smooth_reveal(sum1),
            pause=0.32,
        )
        self.speak(
            "s5_2",
            smooth_reveal(sum2),
            smooth_reveal(sum3),
            pause=0.72,
        )
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CAO TRÀO COUNTDOWN 2027 & PHÁO HOA BÙNG NỔ =================
        step6 = nye_step_label("Đáp số · Năm mới 2027")
        assert step6.get_right()[0] < self.watermark.get_left()[0] - 0.15, "step6 chạm watermark"

        # Khoảnh khắc dừng nhịp: 23:59:59 -> 2026,96 ≈ ?
        tick_row = make_inline_row(
            [M_(r"2026{,}96", CRIMSON), T("≈", SILVER_SUB), M_(r"\boldsymbol{?}", GOLD_BRIGHT)],
            text_size=44, buff=0.22, weight=BOLD,
        ).move_to([0, -2.55, 0])
        tick_sub = make_inline_row(
            [T("Giây cuối cùng của năm", SILVER_SUB), M_(r"2026...", SILVER_SUB)],
            text_size=24, buff=0.08,
        ).next_to(tick_row, DOWN, buff=0.28)
        self.assert_layout_safe(VGroup(tick_row, tick_sub), "vung3", "hoi6_pause")

        self.speak(
            "s6_1",
            FadeOut(g5, shift=UP * 0.08),
            FadeOut(step5, shift=UP * 0.08),
            smooth_reveal(step6),
            smooth_reveal(tick_row),
            smooth_reveal(tick_sub),
            pulse(opt_arch_pre[2]),
            pause=0.85,
        )

        # ---- 00:00 — 01/01/2027: BÙNG NỔ PHÁO HOA & SỐ 2027 PHÁT SÁNG VÀNG KIM ----
        arch_2027 = build_arch_regions(
            X0, origin=ARCH_ORIGIN, scale=ARCH_SCALE,
            led_op=0.94, wing_op=0.40, top_op=0.46,
            show_decor=True, clock_time="00:00", clock_date="01/01/2027", clock_color=GOLD_BRIGHT,
        )
        opt_arch_2027 = VGroup(
            arch_2027["wings"], arch_2027["top_arch"], arch_2027["led"],
            arch_2027["ground"], arch_2027["parab_glow"], arch_2027["parab_line"], arch_2027["cd_line"],
        )

        # Pháo hoa lớn bùng nổ rực rỡ trên bầu trời
        fw_group = VGroup(
            make_firework_burst([-3.10, 4.95, 0], radius=1.22, primary=GOLD, secondary=GOLD_BRIGHT, n_rays=18, opacity=0.92, stroke_w=2.8, dot_r=0.044),
            make_firework_burst([3.15, 4.65, 0], radius=1.18, primary=CRIMSON, secondary=GOLD_BRIGHT, n_rays=18, opacity=0.92, stroke_w=2.8, dot_r=0.044),
            make_firework_burst([-1.65, 5.20, 0], radius=0.78, primary=GOLD_BRIGHT, secondary=IVORY, n_rays=14, opacity=0.82, stroke_w=2.2, dot_r=0.034),
            make_firework_burst([1.85, 5.15, 0], radius=0.80, primary=LED_CYAN, secondary=GOLD_BRIGHT, n_rays=14, opacity=0.78, stroke_w=2.2, dot_r=0.034),
            make_firework_burst([0.0, 5.05, 0], radius=0.95, primary=GOLD, secondary=CRIMSON, n_rays=16, opacity=0.86, stroke_w=2.4, dot_r=0.038),
            # Pháo hoa nhỏ 2 bên dưới khung
            make_firework_burst([-3.55, -2.55, 0], radius=0.62, primary=GOLD, secondary=GOLD_BRIGHT, n_rays=12, opacity=0.60, stroke_w=1.8, dot_r=0.028),
            make_firework_burst([3.55, -2.75, 0], radius=0.62, primary=CRIMSON, secondary=GOLD_BRIGHT, n_rays=12, opacity=0.60, stroke_w=1.8, dot_r=0.028),
        )
        # Tia laser chúc mừng phóng lên từ hai góc cổng
        cele_lasers = VGroup(
            Line(ap(-19, 0), [-4.2, 5.6, 0], color=GOLD_BRIGHT, stroke_width=2.8, stroke_opacity=0.22),
            Line(ap(19, 0), [4.2, 5.6, 0], color=CRIMSON, stroke_width=2.8, stroke_opacity=0.22),
            Line(ap(-19, 0), [-0.8, 5.7, 0], color=GOLD, stroke_width=2.0, stroke_opacity=0.18),
            Line(ap(19, 0), [0.8, 5.7, 0], color=GOLD, stroke_width=2.0, stroke_opacity=0.18),
        )

        # Con số 2027 khổng lồ phát sáng vàng kim
        approx_line = make_inline_row([T("Làm tròn:", SILVER_SUB), M_(r"2026{,}96 \approx", SILVER_SUB)], text_size=24, buff=0.10)
        num_2027 = Text("2027", font=SANS_FONT, font_size=92, color=GOLD_BRIGHT, weight=BOLD)
        glow_outer = num_2027.copy().set_stroke(color=GOLD_DEEP, width=14, opacity=0.28).set_fill(opacity=0)
        glow_inner = num_2027.copy().set_stroke(color=GOLD, width=6, opacity=0.52).set_fill(opacity=0)
        hero_2027 = VGroup(glow_outer, glow_inner, num_2027)
        unit_txt = Text("triệu đồng", font=FONT_VI, font_size=24, color=GOLD_BRIGHT)
        box_content = VGroup(approx_line, hero_2027, unit_txt).arrange(DOWN, buff=0.10)
        ans_box = make_box(
            box_content,
            border_color=GOLD_BRIGHT, fill_color="#0A1B3D", fill_opacity=0.95,
            pad_x=0.68, pad_y=0.24,
        ).move_to([0, -2.50, 0])

        wish_lines = VGroup(
            Text("Chúc các bạn năm mới 2027 bùng nổ,", font=FONT_VI, font_size=25, color=IVORY, weight=BOLD),
            Text("học giỏi, thi đỗ nguyện vọng 1!", font=FONT_VI, font_size=25, color=GOLD_BRIGHT, weight=BOLD),
        ).arrange(DOWN, buff=0.12).move_to([0, -4.92, 0])
        self.assert_layout_safe(VGroup(ans_box, wish_lines), "vung3", "hoi6_ans_wish")

        # Tên kênh GA TOÁN HỌC nổi bật ở màn hình kết (Vùng 4)
        channel_txt = make_inline_row(
            [T("Hẹn gặp lại trên kênh", SILVER_SUB), T("GA TOÁN HỌC", GOLD_BRIGHT)],
            text_size=22, buff=0.10, weight=BOLD,
        )
        channel_box = make_box(
            channel_txt,
            border_color=GOLD, fill_color="#0A1B3D", fill_opacity=0.95,
            pad_x=0.30, pad_y=0.15,
        ).move_to([0, -6.82, 0])
        self.assert_layout_safe(channel_box, "vung4", "hoi6_channel")

        # Chạy animation bùng nổ pháo hoa & 2027 phóng to phát sáng
        fw_anims = [
            FadeIn(b, scale=0.12, run_time=0.95, rate_func=rush_from)
            for b in fw_group
        ]
        self.speak(
            "s6_2",
            FadeOut(VGroup(tick_row, tick_sub, opt_dims), shift=UP * 0.10),
            FadeTransform(opt_arch_pre, opt_arch_2027),
            FadeIn(cele_lasers),
            LaggedStart(*fw_anims, lag_ratio=0.10),
            GrowFromCenter(ans_box, rate_func=smooth),
            smooth_reveal(wish_lines),
            smooth_reveal(channel_box),
            max_anim=2.6,
            pause=0.35,
        )
        self.play(
            hero_2027.animate.scale(1.07),
            rate_func=there_and_back,
            run_time=0.75,
        )
        self.wait(0.45)
        self.mark_qa("hoi6_dap_so")
