from manim import *
from studio_core import *
import math
import numpy as np

use_serif_text()

# --------------------------------------------------------------------------- #
# 1. Mô hình toán học & kiểm chứng chính xác trước khi render
# --------------------------------------------------------------------------- #
LIMIT = 10.0


def c_dose(t: float) -> float:
    """Nồng độ thuốc (mg/L) của 1 liều sau t giờ."""
    if t <= 0.0:
        return 0.0
    return 10.0 * t * math.exp(-t / 2.0)


def c_total(t: float, a: float) -> float:
    """Tổng nồng độ thuốc (mg/L) khi uống liều thứ hai sau a giờ."""
    return c_dose(t) + c_dose(t - a)


def u_star_of(a: float) -> float:
    """Thời điểm u = t - a đạt cực đại của tổng nồng độ."""
    return 2.0 - a / (math.exp(a / 2.0) + 1.0)


def m_peak(a: float) -> float:
    """Giá trị lớn nhất M(a) của tổng nồng độ sau khi uống liều thứ hai."""
    u = u_star_of(a)
    return c_total(u + a, a)


def solve_a0() -> float:
    lo, hi = 0.0, 20.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if m_peak(mid) > LIMIT:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


C_MAX_SINGLE = c_dose(2.0)
A0 = solve_a0()
U0 = u_star_of(A0)
T0 = A0 + U0
C1_AT_T0 = c_dose(T0)
C2_AT_T0 = c_dose(U0)

# Kiểm chứng toàn bộ tính chất toán học
assert np.isclose(C_MAX_SINGLE, 20.0 / math.e, rtol=1e-12)
assert C_MAX_SINGLE < LIMIT
assert np.isclose(m_peak(0.0), 40.0 / math.e, rtol=1e-12)
assert m_peak(0.0) > LIMIT
assert np.isclose(
    m_peak(A0),
    (20.0 / math.e) * (1.0 + math.exp(-A0 / 2.0)) * math.exp(A0 / (2.0 * (math.exp(A0 / 2.0) + 1.0))),
    rtol=1e-12,
)
assert np.isclose(m_peak(A0), LIMIT, atol=1e-10)
assert np.isclose(C1_AT_T0 + C2_AT_T0, LIMIT, atol=1e-10)
assert all(m_peak(a) > m_peak(a + 0.05) for a in np.linspace(0.0, 10.0, 40)), "M(a) phải nghịch biến ngặt"
assert all(u_star_of(a) > 0.0 for a in np.linspace(0.0, 20.0, 50)), "u* phải luôn dương"
assert m_peak(4.581) > LIMIT and m_peak(4.582) < LIMIT
assert round(A0, 1) == 4.6, f"Đáp số làm tròn hàng phần mười phải là 4.6, nhận {A0}"

# --------------------------------------------------------------------------- #
# 2. Toàn văn đề bài (nguyên văn dạng lời đọc) & kịch bản 6 hồi
# --------------------------------------------------------------------------- #
DE_BAI = (
    "Sau khi uống một liều thuốc, nồng độ thuốc trong máu của bệnh nhân sau t giờ được mô hình hóa bởi công thức "
    "Cê t bằng mười t nhân e mũ trừ t trên hai mi-li-gam trên lít, với t lớn hơn hoặc bằng không. "
    "Bệnh nhân uống liều thứ hai giống hệt sau liều đầu a giờ và nồng độ thuốc trong máu bằng tổng nồng độ do hai liều tạo ra. "
    "Để tránh ngộ độc, nồng độ thuốc không được vượt quá mười mi-li-gam trên lít tại bất kỳ thời điểm nào. "
    "Hỏi phải đợi ít nhất bao nhiêu giờ mới được uống liều thứ hai? Làm tròn kết quả đến hàng phần mười."
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề
    ("s1_0", "Uống liều hai quá sớm là quá liều, vậy phải chờ mấy giờ?"),
    ("s1_1", "Đề ngắn và thực tế, mình cùng đọc kỹ từng dữ kiện nhé."),
    (
        "s1_2",
        "Câu ba mươi. Sau khi uống một liều thuốc, nồng độ thuốc trong máu của bệnh nhân sau t giờ "
        "được mô hình hóa bởi công thức Cê t bằng mười t nhân e mũ trừ t trên hai mi-li-gam trên lít, "
        "với t lớn hơn hoặc bằng không.",
    ),
    (
        "s1_3",
        "Bệnh nhân uống liều thứ hai giống hệt sau liều đầu a giờ "
        "và nồng độ thuốc trong máu bằng tổng nồng độ do hai liều tạo ra.",
    ),
    (
        "s1_4",
        "Để tránh ngộ độc, nồng độ thuốc không được vượt quá mười mi-li-gam trên lít tại bất kỳ thời điểm nào. "
        "Hỏi phải đợi ít nhất bao nhiêu giờ mới được uống liều thứ hai? Làm tròn kết quả đến hàng phần mười.",
    ),

    # Hồi 2 - Tóm tắt đề & đồ thị tổng nồng độ
    (
        "s2_1",
        "Tóm tắt lại, một liều thuốc tạo nồng độ Cê t bằng mười t nhân e mũ trừ t trên hai mi-li-gam trên lít.",
    ),
    (
        "s2_2",
        "Liều thứ hai giống hệt uống sau liều đầu a giờ, nên tổng nồng độ trong máu bằng tổng hai đường cong màu xanh và màu cam.",
    ),
    (
        "s2_3",
        "Để không bị ngộ độc, đường tổng màu tím không được vượt quá vạch mười mi-li-gam trên lít. "
        "Ta cần tìm giá trị nhỏ nhất của a, làm tròn đến hàng phần mười.",
    ),

    # Hồi 3 - Bước 1: Kiểm tra liều thứ nhất
    (
        "s3_1",
        "Bước một, kiểm tra riêng liều thứ nhất trước thời điểm uống liều hai. "
        "Lấy đạo hàm Cê phẩy t bằng mười e mũ trừ t trên hai nhân một trừ t phần hai, cho bằng không được t bằng hai giờ.",
    ),
    (
        "s3_2",
        "Đỉnh nồng độ của liều đầu là hai mươi phần e, xấp xỉ bảy phẩy ba mươi sáu mi-li-gam trên lít, nhỏ hơn mười. "
        "Vậy riêng liều thứ nhất luôn an toàn.",
    ),

    # Hồi 3 - Bước 2: Tìm cực đại tổng nồng độ theo a
    (
        "s3_3",
        "Bước hai, xét giai đoạn sau khi uống liều thứ hai, với t lớn hơn hoặc bằng a. "
        "Đặt u bằng t trừ a không âm và đặt k bằng e mũ trừ a trên hai.",
    ),
    (
        "s3_4",
        "Rút gọn tổng hai liều, ta được hàm ép a theo u bằng mười e mũ trừ u trên hai nhân với một cộng k nhân u cộng a k. "
        "Lấy đạo hàm theo u rồi cho bằng không, ta giải ra điểm cực đại u sao bằng hai trừ a chia e mũ a trên hai cộng một.",
    ),
    (
        "s3_5",
        "Vì e mũ a trên hai cộng một luôn lớn hơn a phần hai nên u sao luôn dương. "
        "Thay u sao trở lại, cụm ngoặc rút gọn rất đẹp thành hai lần một cộng k.",
    ),
    (
        "s3_6",
        "Ta thu được công thức đỉnh nồng độ em-mờ a bằng hai mươi phần e nhân một cộng e mũ trừ a trên hai "
        "nhân e mũ a chia hai lần mở ngoặc e mũ a trên hai cộng một đóng ngoặc. "
        "Và thời điểm đạt đỉnh t sao bằng u sao cộng a luôn lớn hơn hai giờ.",
    ),

    # Hồi 4 - Bước 3: Tính đơn điệu của M(a) & giải M(a) = 10
    (
        "s4_1",
        "Bước ba, khảo sát sự biến thiên của em-mờ a để tìm thời gian chờ tối thiểu. "
        "Đạo hàm hàm hợp của em-mờ a theo a chỉ còn Cê phẩy tại u sao cộng a, vì ép a phẩy tại u sao đã bằng không.",
    ),
    (
        "s4_2",
        "Do u sao cộng a lớn hơn hai nên Cê phẩy âm, tức em-mờ a nghịch biến ngặt từ mười bốn phẩy bảy hai về bảy phẩy ba mươi sáu. "
        "Do đó điều kiện em-mờ a không vượt quá mười tương đương a lớn hơn hoặc bằng nghiệm a không.",
    ),
    (
        "s4_3",
        "Dùng phương pháp chia đôi hoặc máy tính cầm tay giải phương trình em-mờ a bằng mười, "
        "ta được a không xấp xỉ bốn phẩy năm tám một chín giờ.",
    ),
    (
        "s4_4",
        "Kiểm chứng trên đồ thị với a bằng bốn phẩy năm tám hai giờ, đường tổng vừa chạm đúng ngưỡng mười "
        "tại t khoảng sáu phẩy mười sáu giờ, gồm hai phẩy tám mươi ba của liều một và bảy phẩy mười bảy của liều hai.",
    ),

    # Hồi 5 - Tổng kết khung tư duy
    (
        "s5_1",
        "Tổng kết cách giải dạng toán cộng chồng liều thuốc như thế này.",
    ),
    (
        "s5_2",
        "Một, kiểm tra cực đại của riêng liều đầu. "
        "Hai, đổi biến u bằng t trừ a để tìm đỉnh em-mờ a của tổng hai liều. "
        "Ba, chứng minh em-mờ a nghịch biến rồi giải phương trình em-mờ a bằng ngưỡng cho trước.",
    ),

    # Hồi 6 - Chốt đáp số & CTA
    (
        "s6_1",
        "Đáp số: làm tròn đến hàng phần mười, bệnh nhân phải đợi ít nhất khoảng bốn phẩy sáu giờ mới được uống liều thứ hai. "
        "Theo dõi kênh Ga Toán Học để luyện thêm nhiều bài toán thực tế nhé.",
    ),
]

INK = TEXT_MAIN
TEXT_SZ = 25


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


# --------------------------------------------------------------------------- #
# 3. Các hàm dựng đồ thị sắc nét dùng chung
# --------------------------------------------------------------------------- #
def make_time_axes(origin_shift=np.array([0.0, 2.15, 0.0]), x_len=6.45, y_len=4.15):
    """Hệ trục (t, C) với t in [0, 12.2], C in [0, 15.6]."""
    axes = studio_axes(
        x_range=[0, 12.2, 2],
        y_range=[0, 15.6, 5],
        x_length=x_len,
        y_length=y_len,
    )
    axes.move_to(origin_shift)

    labels = VGroup()
    t_lab = make_inline_row([M_("t", TEXT_SUB), T("(giờ)", TEXT_SUB)], text_size=18, buff=0.06)
    t_lab.next_to(axes.x_axis.get_end(), DOWN, buff=0.14).align_to(axes.x_axis.get_end(), RIGHT)
    c_lab = make_inline_row([M_("C", TEXT_SUB), T("(mg/L)", TEXT_SUB)], text_size=18, buff=0.06)
    c_lab.next_to(axes.y_axis.get_end(), RIGHT, buff=0.14).shift(DOWN * 0.08)
    o_lab = MathTex("0", font_size=22, color=TEXT_SUB).next_to(axes.c2p(0, 0), DL, buff=0.10)
    labels.add(t_lab, c_lab, o_lab)

    for tx in (2, 4, 6, 8, 10):
        lbl = MathTex(str(tx), font_size=20, color=TEXT_SUB).next_to(axes.c2p(tx, 0), DOWN, buff=0.10)
        labels.add(lbl)
    for ty in (5, 10, 15):
        col = PINK if ty == 10 else TEXT_SUB
        lbl = MathTex(str(ty), font_size=20, color=col).next_to(axes.c2p(0, ty), LEFT, buff=0.10)
        labels.add(lbl)

    # Vùng ngộ độc C > 10 & đường ngưỡng C = 10
    p_l = axes.c2p(0, LIMIT)
    p_r = axes.c2p(11.95, LIMIT)
    p_tr = axes.c2p(11.95, 15.0)
    p_tl = axes.c2p(0, 15.0)
    danger_band = Polygon(p_l, p_r, p_tr, p_tl, fill_color=PINK_FILL, fill_opacity=0.18, stroke_width=0)
    ceil_line = DashedLine(p_l, p_r, color=PINK, stroke_width=2.4, dash_length=0.12, dashed_ratio=0.55)
    danger_txt = make_inline_row([T("Ngưỡng", PINK), M_("10", PINK)], text_size=18, buff=0.07)
    danger_txt.next_to(axes.c2p(11.85, 10.0), UP, buff=0.08).align_to(axes.c2p(11.85, 0), RIGHT)

    return axes, labels, VGroup(danger_band, ceil_line, danger_txt)


def make_legend():
    """Chú giải gọn 3 đường cong đặt phía trên bên phải đồ thị."""
    def item(color, tex):
        seg = Line(LEFT * 0.22, RIGHT * 0.22, color=color, stroke_width=3.8)
        lab = MathTex(tex, font_size=22, color=INK)
        lab.next_to(seg, RIGHT, buff=0.08)
        return VGroup(seg, lab)

    g = VGroup(
        item(BLUE, r"C(t)"),
        item(ORANGE, r"C(t-a)"),
        item(PURPLE, r"S(t)"),
    ).arrange(RIGHT, buff=0.28)
    return g


def make_mini_icon():
    """Biểu tượng đồ thị mini đặt cạnh tiêu đề khi đọc đề Hồi 1."""
    ax_x = Line(ORIGIN, RIGHT * 0.72, color=TEXT_SUB, stroke_width=1.6)
    ax_y = Line(ORIGIN, UP * 0.46, color=TEXT_SUB, stroke_width=1.6)
    lim = DashedLine([0, 0.30, 0], [0.70, 0.30, 0], color=PINK, stroke_width=1.3, dash_length=0.05)

    def pt(t, y):
        return np.array([t / 11.0 * 0.70, y / 15.0 * 0.45, 0.0])

    c1 = VMobject(color=BLUE, stroke_width=1.8).set_points_smoothly(
        [pt(t, c_dose(t)) for t in np.linspace(0, 10.5, 40)]
    )
    c2 = VMobject(color=ORANGE, stroke_width=1.8).set_points_smoothly(
        [pt(t, c_dose(t - A0)) for t in np.linspace(A0, 10.5, 30)]
    )
    cs = VMobject(color=PURPLE, stroke_width=2.1).set_points_smoothly(
        [pt(t, c_total(t, A0)) for t in np.linspace(0, 10.5, 45)]
    )
    dot = Dot(pt(T0, LIMIT), radius=0.032, color=PURPLE)
    return VGroup(ax_x, ax_y, lim, c1, c2, cs, dot)


class NongDoThuocHaiLieuScene(StudioMathScene):
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.16
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus(page, keep):
        return AnimationGroup(*[
            para.animate.set_opacity(1.0 if any(para is k for k in keep) else 0.28)
            for para in page
        ])

    # ------------------------------------------------------------------ #
    # Cảnh mở đầu (cold_open): Liều 2 trượt từ a=2.0 -> a0≈4.582
    # ------------------------------------------------------------------ #
    def cold_open(self):
        axes, labels, ceiling = make_time_axes(origin_shift=np.array([0.0, 2.55, 0.0]), x_len=6.5, y_len=4.45)
        curve1 = smooth_curve(axes, c_dose, 0.0, 11.9, color=BLUE, num_points=420)
        curve1.set_stroke(width=3.6)

        a_tr = ValueTracker(2.0)

        curve2 = always_redraw(lambda: smooth_curve(
            axes, lambda t: c_dose(t - a_tr.get_value()), a_tr.get_value(), 11.9, color=ORANGE, num_points=400
        ).set_stroke(width=3.4))

        def build_total():
            a = a_tr.get_value()
            c_left = smooth_curve(axes, c_dose, 0.0, a, color=PURPLE, num_points=120).set_stroke(width=4.0)
            c_right = smooth_curve(axes, lambda t: c_total(t, a), a, 11.9, color=PURPLE, num_points=320).set_stroke(width=4.2)
            return VGroup(c_left, c_right)

        curve_s = always_redraw(build_total)

        def build_peak():
            a = a_tr.get_value()
            tp = a + u_star_of(a)
            yp = m_peak(a)
            pt = axes.c2p(tp, yp)
            dot_col = PINK if yp > LIMIT + 0.02 else PURPLE
            drop_a = DashedLine(axes.c2p(a, 0), axes.c2p(a, c_dose(a)), color=ORANGE, stroke_width=2.0, dash_length=0.09)
            dot = Dot(pt, radius=0.095, color=dot_col)
            ring = Circle(radius=0.17, color=dot_col, stroke_width=2.0, stroke_opacity=0.65).move_to(pt)
            tag_a = MathTex(rf"a = {a:.1f}".replace(".", "{,}"), font_size=24, color=ORANGE)
            tag_a.next_to(axes.c2p(a, 0), UP, buff=0.14).shift(RIGHT * 0.02)
            bg_a = BackgroundRectangle(tag_a, color=BG, fill_opacity=0.90, buff=0.04)
            tag_y = MathTex(rf"{yp:.1f}".replace(".", "{,}"), font_size=24, color=dot_col)
            tag_y.next_to(dot, UP, buff=0.16)
            bg_y = BackgroundRectangle(tag_y, color=BG, fill_opacity=0.90, buff=0.04)
            return VGroup(drop_a, ring, dot, bg_a, tag_a, bg_y, tag_y)

        peak_dyn = always_redraw(build_peak)
        legend = make_legend().next_to(axes.c2p(11.9, 15.0), UP, buff=0.14).align_to(axes.c2p(11.9, 0), RIGHT)

        hook_group = VGroup(ceiling, axes, labels, legend)
        self.assert_layout_safe(hook_group, "vung2", "hook_graph")

        q_line = make_inline_row(
            [T("Chờ ít nhất"), M_(r"\boldsymbol{a = \;?}", ORANGE), T("giờ?")],
            text_size=40, buff=0.16, weight=BOLD,
        ).move_to([0, -2.55, 0])
        sub_line = make_inline_row(
            [T("Tổng nồng độ không vượt quá", TEXT_SUB), M_(r"10", TEXT_SUB), T("mg/L.", TEXT_SUB)],
            text_size=26, buff=0.10,
        ).next_to(q_line, DOWN, buff=0.28)
        self.assert_layout_safe(VGroup(q_line, sub_line), "vung3", "hook_text")

        # Khung hình đầu tiên đã đầy đủ đồ thị (làm ảnh bìa TikTok sắc nét)
        self.add(ceiling, axes, labels, legend, curve1, curve2, curve_s, peak_dyn, q_line, sub_line)
        self.speak(
            "s1_0",
            a_tr.animate.set_value(A0),
            pause=0.38,
            max_anim=2.6,
        )
        # Đặt nhãn "a = ?" tĩnh ngay tại điểm dừng A0 để khung QA rõ câu hỏi treo
        a_q = MathTex(r"\boldsymbol{a = \;?}", font_size=28, color=ORANGE).next_to(axes.c2p(A0, 0), UP, buff=0.16)
        bg_aq = BackgroundRectangle(a_q, color=BG, fill_opacity=0.94, buff=0.05)
        peak_static = VGroup(
            DashedLine(axes.c2p(A0, 0), axes.c2p(A0, c_dose(A0)), color=ORANGE, stroke_width=2.1, dash_length=0.09),
            Circle(radius=0.17, color=PURPLE, stroke_width=2.2, stroke_opacity=0.75).move_to(axes.c2p(T0, LIMIT)),
            Dot(axes.c2p(T0, LIMIT), radius=0.095, color=PURPLE),
            bg_aq, a_q,
        )
        self.remove(peak_dyn)
        self.add(peak_static)
        self.wait(0.25)
        self.mark_qa("hoi1_hook")

        return VGroup(ceiling, axes, labels, legend, curve1, curve2, curve_s, peak_static, q_line, sub_line)

    def construct(self):
        # ================= HỒI 1: HOOK & ĐỌC ĐỀ =================
        hook_all = self.cold_open()

        title = make_title("Nồng độ thuốc hai liều")
        step1 = make_step_label("Đề bài · Câu 30")

        mini = make_mini_icon()
        mini.next_to(title[0], RIGHT, buff=0.28)
        mini.set_y(TITLE_Y)
        if mini.get_right()[0] > SAFE_X:
            mini.shift(LEFT * (mini.get_right()[0] - SAFE_X))
        assert mini.get_left()[0] > title[0].get_right()[0] + 0.12, "mini_icon đè tiêu đề"
        w = self.watermark
        overlap_w = (
            mini.get_left()[0] < w.get_right()[0] and mini.get_right()[0] > w.get_left()[0]
            and mini.get_bottom()[1] < w.get_top()[1] and mini.get_top()[1] > w.get_bottom()[1]
        )
        assert not overlap_w, "mini_icon đè watermark"

        # Toàn văn đề Câu 30 (đối chiếu từng chữ với ảnh đề & DE_BAI)
        p1 = make_paragraph([
            ("b", "Câu 30. "),
            ("t", "Sau khi uống một liều thuốc, nồng độ thuốc trong máu của bệnh nhân sau "),
            ("m", "t"),
            ("t", " giờ được mô hình hóa bởi công thức"),
            ("br",),
            ("m", r"C(t) = 10te^{-t/2}"),
            ("t", " (mg/L), "),
            ("m", r"t \ge 0"),
            ("t", "."),
        ], text_size=26)
        p2 = make_paragraph([
            ("t", "Bệnh nhân uống liều thứ hai giống hệt sau liều đầu "),
            ("m", "a"),
            ("t", " giờ và nồng độ thuốc trong máu bằng tổng nồng độ do hai liều tạo ra."),
        ], text_size=26)
        p3 = make_paragraph([
            ("t", "Để tránh ngộ độc, nồng độ thuốc không được vượt quá "),
            ("m", "10"),
            ("t", " mg/L tại bất kỳ thời điểm nào. Hỏi phải đợi ít nhất bao nhiêu giờ mới được uống liều thứ hai? (làm tròn kết quả đến hàng phần mười)."),
        ], text_size=26)
        page1 = self.page([p1, p2, p3], [0.42, 0.42, 0.0])
        self.assert_layout_safe(page1, "vung2_3", "hoi1_de_bai")

        # Tách fadeOut sạch các object có updater
        for m in hook_all:
            m.clear_updaters()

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
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT & DỰNG ĐỒ THỊ =================
        axes, labels, ceiling = make_time_axes(origin_shift=np.array([0.0, 2.15, 0.0]), x_len=6.45, y_len=4.15)
        legend = make_legend().next_to(axes.c2p(11.9, 15.0), UP, buff=0.12).align_to(axes.c2p(11.9, 0), RIGHT)
        c1_curve = smooth_curve(axes, c_dose, 0.0, 11.9, color=BLUE, num_points=420).set_stroke(width=3.6)

        a_demo = 3.0
        c2_demo = smooth_curve(axes, lambda t: c_dose(t - a_demo), a_demo, 11.9, color=ORANGE, num_points=360).set_stroke(width=3.4)
        s_demo = VGroup(
            smooth_curve(axes, c_dose, 0.0, a_demo, color=PURPLE, num_points=120).set_stroke(width=3.9),
            smooth_curve(axes, lambda t: c_total(t, a_demo), a_demo, 11.9, color=PURPLE, num_points=320).set_stroke(width=4.1),
        )
        a_demo_drop = DashedLine(axes.c2p(a_demo, 0), axes.c2p(a_demo, c_dose(a_demo)), color=ORANGE, stroke_width=2.0, dash_length=0.09)
        a_demo_lab = MathTex("a", font_size=26, color=ORANGE).next_to(axes.c2p(a_demo, 0), UP, buff=0.12)
        a_demo_bg = BackgroundRectangle(a_demo_lab, color=BG, fill_opacity=0.9, buff=0.04)
        a_demo_mark = VGroup(a_demo_drop, a_demo_bg, a_demo_lab)

        self.assert_layout_safe(VGroup(ceiling, axes, labels, legend), "vung2", "hoi2_graph")

        step2 = make_step_label("Tóm tắt đề")
        r1 = row(T("Liều 1:"), M_(r"C(t) = 10te^{-t/2}", BLUE), T("(mg/L),"), M_(r"t \ge 0."))
        r2 = row(T("Liều 2 sau"), M_("a", ORANGE), T("giờ, tổng:"), M_(r"S(t) = C(t) + C(t-a).", PURPLE))
        r3 = row(T("An toàn khi"), M_(r"S(t) \le 10"), T("với mọi"), M_(r"t \ge 0."))
        g2 = layout_left_column([r1, r2, r3], top_y=-1.24, buff=0.30)
        q_box = make_box(
            VGroup(
                row(T("Tìm thời gian chờ tối thiểu"), M_("a"), size=25),
                row(T("(làm tròn đến hàng phần mười)."), size=23),
            ).arrange(DOWN, buff=0.14),
            border_color=TEAL,
        )
        q_box.move_to([0, -4.55, 0])
        self.assert_layout_safe(VGroup(g2, q_box), "vung3", "hoi2_text")

        self.speak(
            "s2_1",
            FadeOut(page1, shift=UP * 0.25),
            FadeOut(mini, shift=UP * 0.1),
            FadeOut(step1, shift=UP * 0.08),
            smooth_reveal(step2),
            Create(axes),
            FadeIn(labels),
            FadeIn(ceiling),
            FadeIn(legend),
            smooth_write(c1_curve),
            smooth_reveal(r1),
            pause=0.32,
        )
        self.speak(
            "s2_2",
            smooth_write(c2_demo),
            FadeIn(a_demo_mark),
            smooth_write(s_demo),
            smooth_reveal(r2),
            pause=0.32,
        )
        self.speak(
            "s2_3",
            pulse(s_demo),
            smooth_reveal(r3),
            smooth_reveal(q_box),
            pause=0.72,
        )
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3 - BƯỚC 1: KIỂM TRA LIỀU THỨ NHẤT =================
        step31 = make_step_label("Bước 1 · Liều thứ nhất")
        b1_1 = row(T("Với"), M_(r"0 \le t \le a,"), T("trong máu chỉ có liều đầu"), M_("C(t).", BLUE))
        b1_2 = row(M_(r"C'(t) = 10e^{-t/2}\!\left(1 - \dfrac{t}{2}\right) = 0 \iff t = 2."))
        b1_3 = row(T("Cực đại:"), M_(r"C(2) = \dfrac{20}{e} \approx 7{,}36 < 10\text{ mg/L}.", BLUE))
        b1_4 = row(T("Vậy riêng liều thứ nhất luôn an toàn."))
        g31 = layout_left_column([b1_1, b1_2, b1_3, b1_4], top_y=-1.26, buff=0.30)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        t_tr = ValueTracker(0.25)
        dot1_dyn = moving_point_with_projections(axes, c_dose, t_tr, color=BLUE)
        p1_peak = axes.c2p(2.0, C_MAX_SINGLE)
        p1_lab = MathTex(r"\left(2;\,\dfrac{20}{e}\right)", font_size=24, color=BLUE).next_to(p1_peak, UP, buff=0.14).shift(RIGHT * 0.1)
        p1_bg = BackgroundRectangle(p1_lab, color=BG, fill_opacity=0.92, buff=0.04)
        p1_tag = VGroup(p1_bg, p1_lab)

        self.add(dot1_dyn)
        self.speak(
            "s3_1",
            FadeOut(g2, shift=UP * 0.08),
            FadeOut(q_box, shift=UP * 0.08),
            FadeOut(step2, shift=UP * 0.08),
            smooth_reveal(step31),
            c2_demo.animate.set_stroke(opacity=0.14),
            s_demo[0].animate.set_stroke(opacity=0.10),
            s_demo[1].animate.set_stroke(opacity=0.10),
            a_demo_drop.animate.set_stroke(opacity=0.14),
            a_demo_lab.animate.set_opacity(0.14),
            smooth_reveal(b1_1),
            smooth_write(b1_2),
            t_tr.animate.set_value(2.0),
            pause=0.32,
        )
        dot1_dyn.clear_updaters()
        dot1_static = VGroup(
            DashedLine(p1_peak, axes.c2p(2.0, 0), color=BLUE, stroke_width=2.0, dash_length=0.09),
            DashedLine(p1_peak, axes.c2p(0, C_MAX_SINGLE), color=BLUE, stroke_width=2.0, dash_length=0.09),
            Dot(p1_peak, radius=0.09, color=BLUE),
        )
        self.remove(dot1_dyn)
        self.add(dot1_static)
        self.speak(
            "s3_2",
            smooth_reveal(p1_tag),
            smooth_reveal(b1_3),
            smooth_reveal(b1_4),
            pause=0.72,
        )
        self.mark_qa("hoi3_buoc1_lieu1")

        # ================= HỒI 3 - BƯỚC 2: CỰC ĐẠI TỔNG NỒNG ĐỘ =================
        step32 = make_step_label("Bước 2 · Đỉnh tổng nồng độ")
        pin2 = make_pin_note([T("Đặt"), M_(r"u = t - a \ge 0"), T("và"), M_(r"k = e^{-a/2}")])

        # Chú thích u và đỉnh M(a) trên hình với a = 3.0
        t_p_demo = a_demo + u_star_of(a_demo)
        m_p_demo = m_peak(a_demo)
        pt_p_demo = axes.c2p(t_p_demo, m_p_demo)
        drop_p_demo = DashedLine(axes.c2p(t_p_demo, 0), pt_p_demo, color=PURPLE, stroke_width=2.0, dash_length=0.09)
        dot_p_demo = Dot(pt_p_demo, radius=0.09, color=PURPLE)
        lab_p_demo = MathTex(r"M(a)", font_size=24, color=PURPLE).next_to(dot_p_demo, UP, buff=0.14)
        bg_p_demo = BackgroundRectangle(lab_p_demo, color=BG, fill_opacity=0.92, buff=0.04)
        u_arr = DoubleArrow(
            axes.c2p(a_demo, 1.85), axes.c2p(t_p_demo, 1.85),
            buff=0, color=TEXT_MAIN, stroke_width=2.0, tip_length=0.12,
        )
        u_lab = MathTex(r"u^*", font_size=22, color=TEXT_MAIN).next_to(u_arr, UP, buff=0.06)
        u_bg = BackgroundRectangle(u_lab, color=BG, fill_opacity=0.92, buff=0.03)
        peak_marks = VGroup(drop_p_demo, dot_p_demo, bg_p_demo, lab_p_demo, u_arr, u_bg, u_lab)

        b2a_1 = row(T("Với"), M_(r"t \ge a,"), T("đặt"), M_(r"u = t - a \ge 0,\; k = e^{-a/2} \in (0;\,1]."))
        b2a_2 = row(M_(r"f_a(u) = 10(u+a)e^{-(u+a)/2} + 10ue^{-u/2}", PURPLE))
        b2a_3 = row(M_(r"= 10e^{-u/2}\big[(1+k)u + ak\big].", PURPLE))
        b2a_4 = row(M_(r"f_a'(u) = 5e^{-u/2}\big[2(1+k) - ak - (1+k)u\big] = 0."))
        g32a = layout_left_column([b2a_1, b2a_2, b2a_3, b2a_4], top_y=-1.24, buff=0.28)
        b2a_3.shift(RIGHT * 0.42)
        self.assert_layout_safe(g32a, "vung3", "buoc2a")

        self.speak(
            "s3_3",
            FadeOut(g31, shift=UP * 0.08),
            FadeOut(dot1_static),
            FadeOut(p1_tag),
            FadeOut(step31, shift=UP * 0.08),
            smooth_reveal(step32),
            smooth_reveal(pin2),
            c2_demo.animate.set_stroke(opacity=1.0),
            s_demo[0].animate.set_stroke(opacity=1.0),
            s_demo[1].animate.set_stroke(opacity=1.0),
            a_demo_drop.animate.set_stroke(opacity=1.0),
            a_demo_lab.animate.set_opacity(1.0),
            smooth_reveal(b2a_1),
            pause=0.32,
        )
        self.speak(
            "s3_4",
            smooth_write(b2a_2),
            smooth_write(b2a_3),
            smooth_write(b2a_4),
            FadeIn(peak_marks),
            pause=0.32,
        )

        # Màn 2 của Bước 2: rút gọn M(a) sạch sẽ (<= 4 dòng)
        b2b_1 = row(T("Nghiệm:"), M_(r"u^* = 2 - \dfrac{ak}{1+k} = 2 - \dfrac{a}{e^{a/2}+1} > 0."))
        b2b_2 = row(T("Vì"), M_(r"e^{a/2} + 1 > \dfrac{a}{2},"), T("cực đại toàn cục đạt tại"), M_(r"u^*."))
        b2b_3 = row(T("Ta có"), M_(r"(1+k)u^* + ak = 2(1+k),"), T("suy ra:"))
        b2b_4 = row(M_(r"M(a) = \dfrac{20}{e}\!\left(1+e^{-a/2}\right)\!\exp\!\left(\dfrac{a}{2(e^{a/2}+1)}\right).", PURPLE))
        g32b = layout_left_column([b2b_1, b2b_2, b2b_3, b2b_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g32b, "vung3", "buoc2b")

        self.speak(
            "s3_5",
            FadeOut(g32a, shift=UP * 0.08),
            smooth_write(b2b_1),
            smooth_reveal(b2b_2),
            smooth_reveal(b2b_3),
            pause=0.32,
        )
        self.speak(
            "s3_6",
            smooth_write(b2b_4),
            pulse(dot_p_demo),
            pause=0.72,
        )
        self.mark_qa("hoi3_buoc2_cuc_dai")

        # ================= HỒI 4 - BƯỚC 3: ĐỒ THỊ M(a) & GIẢI M(a) = 10 =================
        step4 = make_step_label("Bước 3 · Tìm thời gian chờ a")

        # Dựng đồ thị M(a) theo a in [0, 9.2], y in [0, 16]
        ax_m = studio_axes(
            x_range=[0, 9.2, 2],
            y_range=[0, 16.0, 5],
            x_length=6.45,
            y_length=4.15,
        )
        ax_m.move_to(np.array([0.0, 2.15, 0.0]))

        m_labels = VGroup(
            make_inline_row([M_("a", TEXT_SUB), T("(giờ)", TEXT_SUB)], text_size=18, buff=0.06)
            .next_to(ax_m.x_axis.get_end(), DOWN, buff=0.14).shift(LEFT * 0.22),
            MathTex(r"M(a)", font_size=24, color=PURPLE)
            .next_to(ax_m.y_axis.get_end(), RIGHT, buff=0.14).shift(DOWN * 0.06),
            MathTex("0", font_size=22, color=TEXT_SUB).next_to(ax_m.c2p(0, 0), DL, buff=0.10),
        )
        for tx in (2, 4, 6, 8):
            m_labels.add(MathTex(str(tx), font_size=20, color=TEXT_SUB).next_to(ax_m.c2p(tx, 0), DOWN, buff=0.10))
        for ty in (5, 10, 15):
            col = PINK if ty == 10 else TEXT_SUB
            m_labels.add(MathTex(str(ty), font_size=20, color=col).next_to(ax_m.c2p(0, ty), LEFT, buff=0.10))

        m_ceil = DashedLine(ax_m.c2p(0, LIMIT), ax_m.c2p(9.0, LIMIT), color=PINK, stroke_width=2.4, dash_length=0.12)
        m_asym = DashedLine(ax_m.c2p(0, C_MAX_SINGLE), ax_m.c2p(9.0, C_MAX_SINGLE), color=TEXT_SUB, stroke_width=1.8, stroke_opacity=0.65, dash_length=0.10)
        m_asym_lab = MathTex(r"\frac{20}{e}", font_size=20, color=TEXT_SUB).next_to(ax_m.c2p(9.0, C_MAX_SINGLE), DOWN, buff=0.10).align_to(ax_m.c2p(9.0, 0), RIGHT)
        m_curve = smooth_curve(ax_m, m_peak, 0.0, 9.0, color=PURPLE, num_points=420).set_stroke(width=4.2)

        # Vùng an toàn a >= a0 trên trục hoành
        safe_seg = Line(ax_m.c2p(A0, 0), ax_m.c2p(9.0, 0), color=TEAL, stroke_width=5.5)
        safe_txt = make_inline_row([T("An toàn:", TEAL), M_(r"a \ge a_0", TEAL)], text_size=18, buff=0.07)
        safe_txt.next_to(ax_m.c2p(6.8, 0), UP, buff=0.18)
        m_band = Polygon(
            ax_m.c2p(0, LIMIT), ax_m.c2p(9.0, LIMIT), ax_m.c2p(9.0, 15.6), ax_m.c2p(0, 15.6),
            fill_color=PINK_FILL, fill_opacity=0.16, stroke_width=0,
        )
        m_origin_dot = Dot(ax_m.c2p(0, m_peak(0)), radius=0.07, color=PURPLE)
        _m_orig_txt = MathTex(r"14{,}72", font_size=20, color=PURPLE).next_to(m_origin_dot, DR, buff=0.10).shift(DOWN * 0.14)
        m_origin_lab = VGroup(BackgroundRectangle(_m_orig_txt, color=BG, fill_opacity=0.90, buff=0.03), _m_orig_txt)

        self.assert_layout_safe(VGroup(ax_m, m_labels, m_band), "vung2", "hoi4_m_graph")

        old_graph = VGroup(ceiling, axes, labels, legend, c1_curve, c2_demo, s_demo, a_demo_mark, peak_marks)

        b3_1 = row(T("Vì"), M_(r"f_a'(u^*) = 0"), T("nên"), M_(r"M'(a) = C'(u^* + a) < 0."))
        b3_2 = row(T("Do"), M_(r"u^* + a = 2 + \dfrac{ae^{a/2}}{e^{a/2}+1} > 2"), T("với mọi"), M_(r"a > 0."))
        b3_3 = row(T("Vậy"), M_(r"M(a)"), T("nghịch biến ngặt trên"), M_(r"[0;\,+\infty)."))
        b3_4 = row(T("Giải"), M_(r"M(a) = 10", PURPLE), T("được"), M_(r"a_0 \approx 4{,}5819", PURPLE), T("giờ."))
        g4 = layout_left_column([b3_1, b3_2, b3_3, b3_4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g4, "vung3", "buoc3")

        self.speak(
            "s4_1",
            FadeOut(old_graph, shift=UP * 0.15),
            FadeOut(g32b, shift=UP * 0.08),
            FadeOut(pin2, shift=UP * 0.08),
            FadeOut(step32, shift=UP * 0.08),
            smooth_reveal(step4),
            Create(ax_m),
            FadeIn(m_labels),
            FadeIn(m_band),
            FadeIn(m_ceil),
            FadeIn(m_asym),
            FadeIn(m_asym_lab),
            smooth_write(b3_1),
            pause=0.32,
        )
        self.speak(
            "s4_2",
            smooth_write(m_curve),
            FadeIn(m_origin_dot),
            FadeIn(m_origin_lab),
            smooth_reveal(b3_2),
            smooth_reveal(b3_3),
            pause=0.32,
        )

        a_slide = ValueTracker(0.2)
        dot_m_dyn = always_redraw(lambda: VGroup(
            DashedLine(ax_m.c2p(a_slide.get_value(), 0), ax_m.c2p(a_slide.get_value(), m_peak(a_slide.get_value())),
                       color=PURPLE, stroke_width=2.0, dash_length=0.09),
            Dot(ax_m.c2p(a_slide.get_value(), m_peak(a_slide.get_value())), radius=0.095, color=PURPLE),
        ))
        self.add(dot_m_dyn)
        self.speak(
            "s4_3",
            a_slide.animate.set_value(A0),
            smooth_reveal(b3_4),
            pause=0.72,
        )
        dot_m_dyn.clear_updaters()
        p_cross = ax_m.c2p(A0, LIMIT)
        lbl_a0_m = MathTex(r"a_0 \approx 4{,}58", font_size=24, color=PURPLE).next_to(
            ax_m.c2p(A0, 0), UP, buff=0.16
        ).shift(LEFT * 0.72)
        bg_a0_m = BackgroundRectangle(lbl_a0_m, color=BG, fill_opacity=0.92, buff=0.04)
        cross_static = VGroup(
            DashedLine(ax_m.c2p(A0, 0), p_cross, color=PURPLE, stroke_width=2.2, dash_length=0.09),
            Dot(p_cross, radius=0.10, color=PURPLE),
            bg_a0_m, lbl_a0_m,
            safe_seg,
            safe_txt,
        )
        self.remove(dot_m_dyn)
        self.add(cross_static)
        self.wait(0.25)
        self.mark_qa("hoi4_buoc3_tim_a")

        # ================= HỒI 4 (TIẾP): KIỂM CHỨNG TIẾP XÚC TẠI a_0 =================
        step4b = make_step_label("Bước 3 · Kiểm chứng đồ thị")
        ax_v, lab_v, ceil_v = make_time_axes(origin_shift=np.array([0.0, 2.15, 0.0]), x_len=6.45, y_len=4.15)
        leg_v = make_legend().next_to(ax_v.c2p(11.9, 15.0), UP, buff=0.12).align_to(ax_v.c2p(11.9, 0), RIGHT)
        v_c1 = smooth_curve(ax_v, c_dose, 0.0, 11.9, color=BLUE, num_points=420).set_stroke(width=3.5)
        v_c2 = smooth_curve(ax_v, lambda t: c_dose(t - A0), A0, 11.9, color=ORANGE, num_points=360).set_stroke(width=3.4)
        v_cs = VGroup(
            smooth_curve(ax_v, c_dose, 0.0, A0, color=PURPLE, num_points=120).set_stroke(width=3.9),
            smooth_curve(ax_v, lambda t: c_total(t, A0), A0, 11.9, color=PURPLE, num_points=320).set_stroke(width=4.2),
        )
        p_t0 = ax_v.c2p(T0, LIMIT)
        v_marks = VGroup(
            DashedLine(ax_v.c2p(A0, 0), ax_v.c2p(A0, c_dose(A0)), color=ORANGE, stroke_width=2.0, dash_length=0.09),
            DashedLine(ax_v.c2p(T0, 0), p_t0, color=PURPLE, stroke_width=2.0, dash_length=0.09),
            Dot(ax_v.c2p(T0, C1_AT_T0), radius=0.068, color=BLUE),
            Dot(ax_v.c2p(T0, C2_AT_T0), radius=0.068, color=ORANGE),
            Dot(p_t0, radius=0.098, color=PURPLE),
        )
        lbl_a0 = MathTex(r"a_0 \approx 4{,}58", font_size=22, color=ORANGE).next_to(ax_v.c2p(A0, 0), UP, buff=0.12).shift(LEFT * 0.66)
        lbl_t0 = MathTex(r"(6{,}16;\,10)", font_size=23, color=PURPLE).next_to(p_t0, UP, buff=0.14)
        lbl_c1 = MathTex(r"2{,}83", font_size=20, color=BLUE).next_to(ax_v.c2p(T0, C1_AT_T0), RIGHT, buff=0.14)
        lbl_c2 = MathTex(r"7{,}17", font_size=20, color=ORANGE).next_to(ax_v.c2p(T0, C2_AT_T0), RIGHT, buff=0.14)
        v_labs = VGroup(*[
            VGroup(BackgroundRectangle(m, color=BG, fill_opacity=0.92, buff=0.04), m)
            for m in (lbl_a0, lbl_t0, lbl_c1, lbl_c2)
        ])
        ver_graph = VGroup(ceil_v, ax_v, lab_v, leg_v, v_c1, v_c2, v_cs, v_marks, v_labs)

        v1 = row(T("Tại"), M_(r"a_0 \approx 4{,}582"), T("giờ, tổng chạm đúng"), M_(r"10"), T("mg/L."))
        v2 = row(T("Đỉnh tại"), M_(r"t^* \approx 6{,}16"), T("giờ:"), M_(r"2{,}83 + 7{,}17 = 10{,}00.", PURPLE))
        v3 = row(T("Kiểm tra:"), M_(r"M(4{,}581) \approx 10{,}001 > 10;\; M(4{,}582) \approx 9{,}9999 < 10."))
        v4 = row(T("Làm tròn đến hàng phần mười:"), M_(r"a \approx 4{,}6"), T("giờ."))
        g4b = layout_left_column([v1, v2, v3, v4], top_y=-1.24, buff=0.28)
        self.assert_layout_safe(g4b, "vung3", "kiem_chung")

        m_all = VGroup(ax_m, m_labels, m_band, m_ceil, m_asym, m_asym_lab, m_curve, m_origin_dot, m_origin_lab, cross_static)
        self.speak(
            "s4_4",
            FadeOut(m_all, shift=UP * 0.15),
            FadeOut(g4, shift=UP * 0.08),
            FadeOut(step4, shift=UP * 0.08),
            smooth_reveal(step4b),
            FadeIn(ver_graph),
            smooth_reveal(v1),
            smooth_reveal(v2),
            smooth_reveal(v3),
            smooth_reveal(v4),
            pause=0.72,
        )
        self.mark_qa("hoi4_kiem_chung")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        step5 = make_step_label("Tổng kết")
        s1 = row(T("1. Kiểm tra cực đại của riêng liều thứ nhất."))
        s2 = row(T("2. Đổi biến"), M_(r"u = t - a,"), T("tìm đỉnh"), M_(r"M(a)"), T("của tổng hai liều."))
        s3 = row(T("3. Chứng minh"), M_(r"M(a)"), T("nghịch biến rồi giải"), M_(r"M(a) = 10."))
        g5 = layout_left_column([s1, s2, s3], top_y=-1.45, buff=0.38)
        self.assert_layout_safe(g5, "vung3", "hoi5")

        self.speak(
            "s5_1",
            FadeOut(g4b, shift=UP * 0.08),
            FadeOut(step4b, shift=UP * 0.08),
            smooth_reveal(step5),
            smooth_reveal(s1),
            pause=0.32,
        )
        self.speak(
            "s5_2",
            smooth_reveal(s2),
            smooth_reveal(s3),
            pause=0.72,
        )
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CHỐT ĐÁP SỐ & CTA =================
        step6 = make_step_label("Đáp số")
        ans_box = make_box(
            row(T("Đáp số:", AMBER), M_(r"a \approx 4{,}6"), T("giờ."), size=34),
            border_color=ANS_BORDER, fill_color=ANS_BG,
            pad_x=0.52, pad_y=0.30,
        )
        ans_box.move_to([0, -2.90, 0])
        cta = row(T("Theo dõi Ga Toán Học để luyện thêm toán thực tế.", TEXT_SUB), size=22)
        cta.move_to([0, -6.85, 0])
        self.assert_layout_safe(ans_box, "vung3", "ans_box")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak(
            "s6_1",
            FadeOut(g5, shift=UP * 0.08),
            FadeOut(step5, shift=UP * 0.08),
            smooth_reveal(step6),
            smooth_reveal(ans_box),
            smooth_reveal(cta),
            pulse(v_marks[4]),
            pause=0.72,
        )
        self.mark_qa("hoi6_dap_so")
