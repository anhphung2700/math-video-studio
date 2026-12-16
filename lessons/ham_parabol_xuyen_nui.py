from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    ("S01", "Một đường hầm xuyên núi có vòm cắt ngang hình pa-ra-bon, với bốn câu hỏi thực tế rất hay."),
    ("S02", "Cùng phân tích trọn vẹn từng mệnh đề và phát hiện một cái bẫy cực tinh vi ở ý xê."),
    ("S03", "Tại cửa vào phía Bắc, mặt cắt lòng hầm hình pa-ra-bon rộng đáy mười hai mét, cao nhất chín mét."),
    ("S04", "Ý a đặt dầm ngang cao năm mét, ốp phần trên giá một phẩy năm triệu mỗi mét vuông, hỏi tốn ba mươi sáu triệu."),
    ("S05", "Ý bê có thùng xe rộng bốn mét đi chính giữa, hỏi điều kiện không chạm vòm là hát nhỏ hơn tám."),
    ("S06", "Ý xê xét đoạn chuyển tiếp dài ba mươi mét, thiết diện luôn đồng dạng với mặt cắt cửa vào."),
    ("S07", "Đỉnh vòm hạ từ chín mét xuống sáu mét theo cung pa-ra-bon đỉnh tại ích bằng không, hỏi thể tích một nghìn năm trăm hai mươi mét khối."),
    ("S08", "Ý dê xét hầm chính dài một trăm mét, đào ngoài rộng mười lăm, cao mười mét, bê tông hai phẩy năm triệu, hỏi tốn bảy tỷ."),
    ("S09", "Chìa khóa là đặt hệ trục ô u vê đối xứng ngay trung điểm đáy để phương trình pa-ra-bon gọn nhất."),
    ("S10", "Đỉnh ở độ cao chín và qua hai điểm cộng trừ sáu, nên vê bằng chín trừ một phần tư u bình."),
    ("S11", "Ngoài ra, diện tích mọi hình pa-ra-bon luôn bằng hai phần ba tích đáy nhân chiều cao."),
    ("S12", "Xét ý a, cho vê bằng năm, ta tìm được hai đầu thanh dầm tại u bằng cộng trừ bốn."),
    ("S13", "Phần ốp phía trên là hình pa-ra-bon nhỏ, rộng đáy tám mét và cao bốn mét so với thanh dầm."),
    ("S14", "Diện tích ốp bằng hai phần ba nhân tám nhân bốn, đúng bằng sáu mươi tư phần ba mét vuông."),
    ("S15", "Nhân đơn giá một phẩy năm triệu được ba mươi hai triệu đồng, khác ba mươi sáu triệu, nên mệnh đề a sai."),
    ("S16", "Sang ý bê, thùng xe rộng bốn mét đi chính giữa nên hai mép nằm tại u bằng cộng trừ hai."),
    ("S17", "Thay u bằng hai vào phương trình vòm, ta được độ cao tại mép xe đúng bằng tám mét."),
    ("S18", "Để thùng xe đi lọt không chạm vòm thì chiều cao hát phải nhỏ hơn tám, nên ý bê đúng."),
    ("S19", "Với ý xê, ta nhìn mặt cắt dọc theo trục hầm dài ba mươi mét từ cửa vào phía Bắc."),
    ("S20", "Đường đỉnh vòm là pa-ra-bon đỉnh tại không, chín và đi qua ba mươi, sáu nên y bằng chín trừ ích bình chia ba trăm."),
    ("S21", "Mặt cắt cửa vào có diện tích bảy mươi hai mét vuông, mọi thiết diện tại ích đều đồng dạng tỉ số y phần chín."),
    ("S22", "Diện tích tỉ lệ bình phương kích thước, nên ét theo ích bằng tám phần chín lần y bình phương."),
    ("S23", "Để tích phân gọn nhẹ, đặt tê bằng ích chia ba mươi, khi đó y bằng ba nhân ba trừ tê bình."),
    ("S24", "Quét diện tích dọc ba mươi mét, thể tích bằng hai trăm bốn mươi nhân tích phân từ không đến một của chín trừ sáu tê bình cộng tê mũ bốn."),
    ("S25", "Tính ra ngay kết quả bằng hai trăm bốn mươi nhân ba mươi sáu phần năm, đúng bằng một nghìn bảy trăm hai mươi tám mét khối."),
    ("S26", "Chú ý bẫy: nếu nhầm đỉnh vòm hạ theo đường thẳng nét đứt mới ra một nghìn năm trăm hai mươi, vậy ý xê sai."),
    ("S27", "Cuối cùng xét ý dê, mặt cắt đào ngoài rộng mười lăm, cao mười mét có diện tích đúng một trăm mét vuông."),
    ("S28", "Trừ đi lòng hầm bảy mươi hai mét vuông, phần vỏ bê tông có diện tích mặt cắt bằng hai mươi tám mét vuông."),
    ("S29", "Nhân chiều dài hầm chính một trăm mét được hai nghìn tám trăm mét khối bê tông cần đổ."),
    ("S30", "Với đơn giá hai phẩy năm triệu, tổng chi phí đúng bảy nghìn triệu tức bảy tỷ đồng, nên mệnh đề dê đúng."),
    ("S31", "Ba điểm cốt lõi cần nhớ: gắn hệ trục đối xứng và tận dụng công thức hai phần ba đáy nhân cao."),
    ("S32", "Luôn kiểm tra kỹ hình dạng đường sinh đỉnh vòm để không rơi vào bẫy tuyến tính ở ý xê."),
    ("S33", "Chốt đáp án cuối cùng: a sai, bê đúng, xê sai và dê đúng."),
    ("S34", "Cùng theo dõi kênh Ga Toán Học để xem thêm các bài toán hay nhé."),
]

INK = TEXT_MAIN
P_ = 0.72   # PAUSE_STEP
N_ = 0.32   # PAUSE_NORMAL

# ---- Hình 1: hệ Ouv ----
O1 = np.array([0.0, 1.30, 0.0])


def pt1(u, v):
    return O1 + np.array([0.43 * u, 0.30 * v, 0.0])


def v1(u):
    return 9.0 - 0.25 * u ** 2


def v2(u):
    return 10.0 - (8.0 / 45.0) * u ** 2


# ---- Hình 2: hệ Oxy ----
O2 = np.array([-3.05, 1.35, 0.0])


def pt2(x, y):
    return O2 + np.array([0.195 * x, 0.295 * y, 0.0])


def y_par(x):
    return 9.0 - x ** 2 / 300.0


def y_lin(x):
    return 9.0 - x / 10.0


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, **kw):
    kw.setdefault("text_size", 27)
    return make_inline_row(list(parts), **kw)


def head(s):
    return make_inline_row([("t", s, TEAL)], weight=BOLD)


def band1(top, bot, a, b, color, op, n=180):
    us = np.linspace(a, b, n)
    pts = [pt1(u, top(u)) for u in us] + [pt1(u, bot(u)) for u in us[::-1]]
    return Polygon(*pts, fill_color=color, fill_opacity=op, stroke_width=0)


def tick(s, pos, direction, color=TEXT_SUB, size=26, buff=0.12):
    m = MathTex(s, font_size=size, color=color)
    m.next_to(pos, direction, buff=buff)
    m.set_stroke(BG, width=5, background=True)
    return m


class Page:
    """Một trang Vùng 3: mọi dòng khóa trục lề trái LEFT_COL_X."""

    def __init__(self, scene, name):
        self.scene, self.name, self.rows = scene, name, []

    def add(self, r):
        self.rows.append(r)
        layout_left_column(self.rows, buff=0.22)
        try:
            self.scene.assert_layout_safe(VGroup(*self.rows), "vung3", self.name)
        except ValueError:
            print("DEBUG rows:", [(round(x.get_top()[1], 2), round(x.get_bottom()[1], 2), round(x.width, 2)) for x in self.rows])
            raise
        return r

    def group(self):
        return VGroup(*self.rows)

    def clear_anim(self):
        g = self.group()
        self.rows = []
        return FadeOut(g)


class HamParabolXuyenNuiScene(StudioMathScene):
    def construct(self):
        # ------------------------------------------------------------------ #
        # Dựng sẵn Hình 1
        # ------------------------------------------------------------------ #
        axes1 = studio_axes(x_range=[-8.6, 8.6, 50], y_range=[-0.5, 11.2, 50],
                            x_length=17.2 * 0.43, y_length=11.7 * 0.30)
        axes1.shift(O1 - axes1.c2p(0, 0))
        assert np.allclose(axes1.c2p(3, 4), pt1(3, 4), atol=1e-6)
        axes2 = studio_axes(x_range=[0, 33, 100], y_range=[0, 10.4, 100],
                            x_length=33 * 0.195, y_length=10.4 * 0.295)
        axes2.shift(O2 - axes2.c2p(0, 0))
        assert np.allclose(axes2.c2p(30, 6), pt2(30, 6), atol=1e-6)

        P1 = smooth_curve(axes1, v1, -6, 6, color=BLUE).set_stroke(width=3.6)
        P2 = smooth_curve(axes1, v2, -7.5, 7.5, color=ORANGE).set_stroke(width=2.8)
        P2_dash = DashedVMobject(P2.copy(), num_dashes=80, dashed_ratio=0.55)
        P2_solid = P2.copy().set_stroke(width=2.6)
        ground = Line(pt1(-7.0, 0), pt1(7.0, 0), color=TEXT_SUB, stroke_width=2.2)
        cav = band1(v1, lambda u: 0.0, -6, 6, BLUE_FILL, 0.12)

        lab_u = MathTex("u", font_size=30, color=TEXT_SUB).move_to(pt1(8.3, 0) + UP * 0.26)
        lab_v = MathTex("v", font_size=30, color=TEXT_SUB).move_to(pt1(0, 11.0) + RIGHT * 0.26)
        lab_O = MathTex("O", font_size=28, color=TEXT_SUB).next_to(pt1(0, 0), DL, buff=0.06)
        ax1_all = VGroup(axes1, lab_u, lab_v, lab_O)
        tk_u6 = VGroup(tick("-6", pt1(-6, 0), DOWN), tick("6", pt1(6, 0), DOWN))
        tk_u75 = VGroup(tick(r"-7{,}5", pt1(-7.5, 0), DOWN), tick(r"7{,}5", pt1(7.5, 0), DOWN))
        tk_v9 = tick("9", pt1(0, 9), DL, size=26, buff=0.07)
        tk_v10 = tick("10", pt1(0, 10), UL, size=26, buff=0.05)
        tk_v5 = tick("5", pt1(0, 5), DL, size=26, buff=0.07)
        tk_v8 = tick("8", pt1(0, 8), DL, size=26, buff=0.07)
        tk_u2 = VGroup(tick("-2", pt1(-2, 0), DOWN), tick("2", pt1(2, 0), DOWN))
        dots_axis = VGroup(*[Dot(pt1(*q), radius=0.06, color=BLUE)
                             for q in [(-6, 0), (6, 0), (0, 9)]])

        # ------------------------------------------------------------------ #
        # Tiêu đề, dải tóm tắt
        # ------------------------------------------------------------------ #
        title = make_title("Đường hầm parabol", "xuyên núi")
        strip = make_strip_summary([
            M_("P_1", BLUE), T("12×9"), T("|", TEXT_SUB), T("a) cao 5"), T("|", TEXT_SUB),
            T("b) rộng 4"), T("|", TEXT_SUB), T("c) 30 m: 9→6"), T("|", TEXT_SUB),
            M_("P_2", ORANGE), T("15×10, dài 100 m")])
        self.assert_layout_safe(title, "vung1", "title")
        self.assert_layout_safe(strip, "vung2", "strip")
        self.add(title)

        # ================================================================== #
        # HỒI 1
        # ================================================================== #
        q_row = row(T("Xét tính Đúng – Sai của 4 mệnh đề a, b, c, d", INK), text_size=28)
        if q_row.width > 6.7:
            q_row.scale_to_fit_width(6.7)
        q_box = make_box(VGroup(q_row), border_color=TEAL)
        q_box.move_to([0, -3.0, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        fig_h1 = VGroup(ground, cav, P1)
        self.assert_layout_safe(fig_h1, "vung2", "hinh1_nen")
        self.speak("S01", LaggedStart(Create(ground), FadeIn(cav), Create(P1), FadeIn(q_box),
                                      lag_ratio=0.3), pause=N_)
        cta1 = row(T("Tích phân ứng dụng • Diện tích & Thể tích", TEAL), text_size=26)
        if cta1.width > 7.2:
            cta1.scale_to_fit_width(7.2)
        cta1.move_to([0, -6.9, 0])
        self.assert_layout_safe(cta1, "vung4", "cta1")
        self.speak("S02", pulse(P1), FadeIn(cta1), pause=P_)
        self.mark_qa("hoi1")

        # ================================================================== #
        # HỒI 2
        # ================================================================== #
        br12 = dimension_brace(pt1(-6, 0), pt1(6, 0), r"12\text{ m}", offset=-0.35, color=BLUE, font_size=28)
        br9 = dimension_brace(pt1(0, 0), pt1(0, 9), r"9\text{ m}", offset=0.30, color=BLUE, font_size=28)
        br9[2].shift(UP * 0.75)
        br9[3].shift(UP * 0.75)
        pg = Page(self, "hoi2")
        r1 = pg.add(row(T("Cửa vào (parabol): đáy 12 m, cao 9 m")))
        self.assert_layout_safe(VGroup(br12, br9), "vung2", "brace")
        self.speak("S03", FadeOut(q_box), FadeOut(cta1), FadeIn(br12), FadeIn(br9), FadeIn(r1), pause=N_)

        beam_a = Line(pt1(-4, 5), pt1(4, 5), color=ORANGE, stroke_width=4)
        cap_a = band1(v1, lambda u: 5.0, -4, 4, ORANGE_FILL, 0.30)
        r2 = pg.add(row(T("a) Dầm cao 5 m, ốp trên 1,5 tr/m² → 36 tr?")))
        self.speak("S04", Create(beam_a), FadeIn(cap_a), FadeIn(r2), pause=N_)

        truck_fr = Polygon(pt1(-2, 0), pt1(2, 0), pt1(2, 3), pt1(-2, 3),
                           color=PURPLE, stroke_width=2.2, fill_opacity=0)
        r3 = pg.add(row(T("b) Xe rộng 4 m đi giữa, không chạm → h < 8?")))
        self.speak("S05", Create(truck_fr), FadeIn(r3), pause=P_)
        self.mark_qa("hoi2a")

        # --- ý c ---
        r1 = None
        old = pg.clear_anim()
        r1 = pg.add(row(T("c) Đoạn chuyển tiếp 30 m, thiết diện đồng dạng")))
        self.speak("S06", old, FadeOut(beam_a), FadeOut(cap_a), FadeOut(truck_fr), FadeIn(r1), pause=N_)
        r2 = pg.add(row(T("Đỉnh parabol (x=0): 9 m → 6 m,"), M_(r"V = 1520\text{ m}^3\,?")))
        self.speak("S07", FadeIn(r2), pause=N_)

        # --- ý d ---
        br15 = dimension_brace(pt1(-7.5, 0), pt1(7.5, 0), r"15\text{ m}", offset=-0.85, color=ORANGE, font_size=28)
        lab10 = MathTex(r"10\text{ m}", font_size=28, color=ORANGE).move_to(pt1(0, 10) + UP * 0.3)
        lab10.set_stroke(BG, width=5, background=True)
        r3 = pg.add(row(T("d) Hầm chính 100 m, đào ngoài 15 m × 10 m")))
        r4 = pg.add(row(T("Bê tông 2,5 tr/m³ → tổng 7 tỷ đồng?")))
        self.assert_layout_safe(VGroup(P2_dash, br15, lab10, br12, br9, P1, ground), "vung2", "hinh1_d")
        self.speak("S08", Create(P2_dash), FadeIn(br15), FadeIn(lab10), FadeIn(r3), FadeIn(r4), pause=P_)
        self.mark_qa("hoi2b")

        # ================================================================== #
        # HỒI 3
        # ================================================================== #
        old = pg.clear_anim()
        self.add(strip)
        lh = pg.add(head("Định hướng"))
        r1 = pg.add(row(T("Gắn hệ trục Ouv đối xứng tại đáy cửa vào")))
        self.assert_layout_safe(VGroup(ax1_all, strip, P1, tk_u6, tk_v9), "vung2", "hinh1_oxy")
        self.speak("S09", old, FadeOut(P2_dash), FadeOut(br15), FadeOut(lab10), FadeOut(br12), FadeOut(br9),
                   FadeIn(strip), Create(axes1), FadeIn(VGroup(lab_u, lab_v, lab_O)),
                   FadeIn(dots_axis), FadeIn(tk_u6), FadeIn(tk_v9), FadeIn(lh), FadeIn(r1), pause=N_)

        r2 = pg.add(row(M_("P_1", BLUE), M_(r"v = 9 - a u^2 \Rightarrow v = 9 - \frac{1}{4}u^2")))
        self.speak("S10", flash_edge(P1, BLUE), FadeIn(r2), pause=N_)

        r3 = pg.add(row(T("Công thức nhanh:"), M_(r"S = \frac{2}{3}"), T("· đáy · cao")))
        self.speak("S11", Succession(cav.animate.set_fill(BLUE_FILL, 0.55),
                                     cav.animate.set_fill(BLUE_FILL, 0.12)),
                   FadeIn(r3), pause=P_)
        self.mark_qa("hoi3")

        # ================================================================== #
        # BƯỚC 1 - Ý a
        # ================================================================== #
        old = pg.clear_anim()
        lh = pg.add(head("Bước 1: Xét mệnh đề a)"))
        r1 = pg.add(row(M_(r"v = 5 \Leftrightarrow 9 - \frac{1}{4}u^2 = 5 \Leftrightarrow u = \pm 4")))
        dA = labeled_dot(pt1(-4, 5), "(-4;5)", LEFT, ORANGE, font_size=24, buff=0.12)
        dB = labeled_dot(pt1(4, 5), "(4;5)", RIGHT, ORANGE, font_size=24, buff=0.12)
        self.speak("S12", old, FadeOut(dots_axis), Create(beam_a), FadeIn(tk_v5), FadeIn(dA), FadeIn(dB),
                   FadeIn(lh), FadeIn(r1), pause=N_)

        br8 = dimension_brace(pt1(-4, 5), pt1(4, 5), r"8\text{ m}", offset=-0.30, color=ORANGE, font_size=26)
        br8[2].shift(RIGHT * 1.05)
        br8[3].shift(RIGHT * 1.05)
        br4 = dimension_brace(pt1(0, 5), pt1(0, 9), r"4\text{ m}", offset=-0.55, color=ORANGE, font_size=26)
        r2 = pg.add(row(T("Phần trên dầm: rộng 8 m, cao 9 - 5 = 4 m")))
        self.speak("S13", FadeIn(br8), FadeIn(br4), FadeIn(r2), pause=N_)

        u_t = ValueTracker(-4.0)
        sweep_a = always_redraw(lambda: band1(v1, lambda u: 5.0, -4, max(u_t.get_value(), -3.999),
                                              ORANGE_FILL, 0.38, n=140))
        self.remove(cap_a)
        self.add(sweep_a)
        r3 = pg.add(row(M_(r"S_{op} = \int_{-4}^{4}\left(4 - \frac{1}{4}u^2\right)du = "
                           r"\frac{2}{3}\cdot 8\cdot 4 = \frac{64}{3}\text{ m}^2")))
        self.speak("S14", u_t.animate.set_value(4.0), FadeIn(r3), pause=N_)
        sweep_a.clear_updaters()

        r4 = pg.add(row(M_(r"C_a = \frac{64}{3}\cdot 1{,}5 = 32"), T("triệu đồng"), M_(r"\neq 36"),
                          T("triệu"), T("→ a) SAI", ORANGE)))
        self.speak("S15", FadeIn(r4), pause=P_)
        self.mark_qa("buoc1_a")

        # ================================================================== #
        # BƯỚC 2 - Ý b
        # ================================================================== #
        old = pg.clear_anim()
        lh = pg.add(head("Bước 2: Xét mệnh đề b)"))
        r1 = pg.add(row(T("Xe rộng 4 m đi chính giữa"), M_(r"\Rightarrow"), T("hai mép tại"),
                          M_(r"u = \pm 2")))

        def truck_build(hv):
            return Polygon(pt1(-2, 0), pt1(2, 0), pt1(2, hv), pt1(-2, hv), color=PURPLE,
                           stroke_width=3.0, fill_color=PURPLE_FILL, fill_opacity=0.40)

        h_t = ValueTracker(3.0)
        truck_static = truck_build(3.0)
        h_lab = MathTex("h", font_size=30, color=PURPLE)
        h_lab.move_to(pt1(2.55, 1.5))
        self.speak("S16", old, FadeOut(sweep_a), FadeOut(beam_a), FadeOut(br8), FadeOut(br4),
                   FadeOut(dA), FadeOut(dB), FadeOut(tk_v5),
                   FadeIn(truck_static), FadeIn(h_lab), FadeIn(tk_u2), FadeIn(lh), FadeIn(r1), pause=N_)
        self.remove(truck_static)
        truck = always_redraw(lambda: truck_build(h_t.get_value()))
        self.add(truck)
        h_lab.add_updater(lambda m: m.move_to(pt1(2.55, h_t.get_value() / 2)))

        gio8 = DashedLine(pt1(-2, 8), pt1(2, 8), color=PURPLE, stroke_width=2.4, dash_length=0.1)
        dots8 = VGroup(Dot(pt1(-2, 8), radius=0.075, color=PURPLE), Dot(pt1(2, 8), radius=0.075, color=PURPLE))
        r2 = pg.add(row(M_(r"v(\pm 2) = 9 - \frac{1}{4}\cdot 2^2 = 8\text{ m}")))
        self.speak("S17", h_t.animate.set_value(7.92), Create(gio8), FadeIn(dots8), FadeIn(tk_v8),
                   FadeIn(r2), pause=N_)

        r3 = pg.add(row(T("Trên"), M_(r"[-2;\,2],\ v(u) \geq 8\text{ m}")))
        r4 = pg.add(row(T("Không chạm vòm"), M_(r"\Leftrightarrow h < 8"), T("→ b) ĐÚNG", TEAL)))
        self.speak("S18", pulse(dots8), FadeIn(r3), FadeIn(r4), pause=P_)
        self.mark_qa("buoc2_b")

        # ================================================================== #
        # BƯỚC 3a - Ý c
        # ================================================================== #
        truck.clear_updaters()
        h_lab.clear_updaters()
        fig1_list = [axes1, lab_u, lab_v, lab_O, P1, ground, cav, truck, h_lab, gio8, dots8, tk_v8, tk_u2, tk_u6, tk_v9]
        old = pg.clear_anim()
        lh = pg.add(head("Bước 3: Xét mệnh đề c)"))
        fig2_axes = VGroup(axes2,
                           MathTex(r"x\,(\mathrm{m})", font_size=26, color=TEXT_SUB).move_to(pt2(33, 0) + UP * 0.3 + LEFT * 0.1),
                           MathTex(r"y\,(\mathrm{m})", font_size=26, color=TEXT_SUB).move_to(pt2(0, 10.4) + RIGHT * 0.7),
                           MathTex("O", font_size=26, color=TEXT_SUB).next_to(pt2(0, 0), DL, buff=0.06),
                           tick("30", pt2(30, 0), DOWN), tick("0", pt2(0, 0), DOWN, buff=0.1).shift(RIGHT * 0.2),
                           tick("6", pt2(0, 6), LEFT), tick("9", pt2(0, 9), LEFT))
        self.assert_layout_safe(fig2_axes, "vung2", "hinh2_axes")
        self.speak("S19", old, *[FadeOut(m) for m in fig1_list],
                   Create(axes2), FadeIn(fig2_axes[1:]), FadeIn(lh), pause=N_)
        self.remove(*fig1_list)

        curve2 = smooth_curve(axes2, y_par, 0, 30, color=BLUE).set_stroke(width=3.8)
        line2 = DashedLine(pt2(0, 9), pt2(30, 6), color=ORANGE, stroke_width=2.6, dash_length=0.12)
        tang = Line(pt2(-1.2, 9), pt2(2.5, 9), color=TEXT_SUB, stroke_width=1.6, stroke_opacity=0.55)
        ends2 = VGroup(Dot(pt2(0, 9), radius=0.075, color=BLUE), Dot(pt2(30, 6), radius=0.075, color=BLUE))
        self.assert_layout_safe(VGroup(fig2_axes, curve2, line2), "vung2", "hinh2")
        r1 = pg.add(row(T("Đỉnh"), M_(r"(0;9)"), T("qua"), M_(r"(30;6):\ y(x) = 9 - k x^2")))
        r2 = pg.add(row(M_(r"9 - 900k = 6 \Rightarrow y(x) = 9 - \frac{x^2}{300}")))
        self.speak("S20", Create(curve2), Create(line2), FadeIn(tang), FadeIn(ends2), FadeIn(r1), FadeIn(r2), pause=N_)

        xs0 = 16.0
        slice_s = Line(pt2(xs0, 0), pt2(xs0, y_par(xs0)), color=PURPLE, stroke_width=4)
        slice_dot = Dot(pt2(xs0, y_par(xs0)), radius=0.07, color=PURPLE)
        lab_y = MathTex("y(x)", font_size=26, color=PURPLE).move_to(pt2(xs0, 5.2) + RIGHT * 0.5)
        lab_S = MathTex("S(x)", font_size=26, color=PURPLE).move_to(pt2(xs0, 3.5) + RIGHT * 0.5)
        for lb in (lab_y, lab_S):
            lb.set_stroke(BG, width=5, background=True)
        slice_grp = VGroup(slice_s, slice_dot)
        r3 = pg.add(row(M_(r"S_0 = \frac{2}{3}\cdot 12\cdot 9 = 72\text{ m}^2,"), T("tỉ số đồng dạng"),
                          M_(r"\frac{y}{9}")))
        self.speak("S21", Create(slice_s), FadeIn(slice_dot), FadeIn(lab_y), FadeIn(lab_S), FadeIn(r3), pause=N_)

        r4 = pg.add(row(M_(r"S(x) = \left(\frac{y}{9}\right)^2\cdot 72 = \frac{8}{9}[y(x)]^2")))
        self.speak("S22", pulse(slice_grp), pulse(lab_S), FadeIn(r4), pause=P_)
        self.mark_qa("buoc3a_c")

        # ================================================================== #
        # BƯỚC 3b
        # ================================================================== #
        old = pg.clear_anim()
        lh = pg.add(head("Bước 3 (tiếp): Tính thể tích V"))
        r1 = pg.add(row(T("Đặt"), M_(r"t = \frac{x}{30} \in [0;1] \Rightarrow y = 3(3 - t^2),\ dx = 30\,dt")))
        self.speak("S23", old, FadeOut(slice_grp), FadeOut(lab_y), FadeOut(lab_S), FadeIn(lh), FadeIn(r1), pause=N_)

        x_val = ValueTracker(0.0)
        fill3 = sweeping_integral_area(axes2, y_par, None, 0.0, x_val, color=BLUE_FILL, opacity=0.30)
        slice3 = always_redraw(lambda: VGroup(
            Line(pt2(x_val.get_value(), 0), pt2(x_val.get_value(), y_par(x_val.get_value())),
                 color=PURPLE, stroke_width=4),
            Dot(pt2(x_val.get_value(), y_par(x_val.get_value())), radius=0.07, color=PURPLE)))
        self.add(fill3, slice3)
        r2 = pg.add(row(M_(r"V = \int_0^{30} S(x)\,dx = 240\int_0^1 (9 - 6t^2 + t^4)\,dt")))
        self.speak("S24", x_val.animate.set_value(30.0), FadeIn(r2), pause=N_)
        fill3.clear_updaters()
        slice3.clear_updaters()

        r3 = pg.add(row(M_(r"V = 240\left[9t - 2t^3 + \frac{t^5}{5}\right]_0^1 = 240\cdot\frac{36}{5} = 1728\text{ m}^3")))
        self.speak("S25", FadeIn(r3), pause=N_)

        gap = Polygon(*([pt2(x, y_par(x)) for x in np.linspace(0, 30, 160)] +
                        [pt2(x, y_lin(x)) for x in np.linspace(30, 0, 160)]),
                      fill_color=ORANGE_FILL, fill_opacity=0.50, stroke_width=0)
        r4 = pg.add(row(T("Bẫy: hạ thẳng mới ra"), M_(r"1520\text{ m}^3"), T("→ c) SAI", ORANGE)))
        self.speak("S26", FadeIn(gap), flash_edge(line2, ORANGE), FadeIn(r4), pause=P_)
        self.mark_qa("buoc3b_c")

        # ================================================================== #
        # BƯỚC 4 - Ý d
        # ================================================================== #
        fig2_list = [fig2_axes, curve2, line2, tang, ends2, fill3, slice3, gap]
        old = pg.clear_anim()
        lh = pg.add(head("Bước 4: Xét mệnh đề d)"))
        r1 = pg.add(row(M_(r"S_{out} = \frac{2}{3}\cdot 15\cdot 10 = 100\text{ m}^2,\quad S_{in} = 72\text{ m}^2")))
        tk_o = VGroup(tk_u6, tk_u75, tk_v9, tk_v10)
        self.assert_layout_safe(VGroup(ax1_all, P1, P2_solid, tk_u75, tk_v10, strip), "vung2", "hinh1_d2")
        self.speak("S27", old, *[FadeOut(m) for m in fig2_list],
                   FadeIn(ax1_all), FadeIn(P1), FadeIn(cav), Create(P2_solid), FadeIn(tk_o), FadeIn(lh), FadeIn(r1),
                   pause=N_)

        u_s = ValueTracker(-7.5)
        ring = always_redraw(lambda: band1(v2, lambda u: max(v1(u), 0.0) if abs(u) <= 6 else 0.0,
                                           -7.5, max(u_s.get_value(), -7.49), PURPLE_FILL, 0.55, n=240))
        self.add(ring)
        r2 = pg.add(row(M_(r"S_{vo} = S_{out} - S_{in} = 100 - 72 = 28\text{ m}^2")))
        self.speak("S28", u_s.animate.set_value(7.5), FadeIn(r2), pause=N_)
        ring.clear_updaters()

        r3 = pg.add(row(M_(r"V_{bt} = 28\cdot 100 = 2800\text{ m}^3")))
        self.speak("S29", pulse(ring), FadeIn(r3), pause=N_)

        r4 = pg.add(row(M_(r"C_d = 2800\cdot 2{,}5 = 7000"), T("triệu")))
        r5 = pg.add(row(T("= 7 tỷ đồng"), T("→ d) ĐÚNG", TEAL)))
        self.speak("S30", FadeIn(r4), FadeIn(r5), pause=P_)
        self.mark_qa("buoc4_d")

        # ================================================================== #
        # HỒI 5
        # ================================================================== #
        old = pg.clear_anim()
        r1 = pg.add(row(T("1. Gắn hệ trục đối xứng để parabol chỉ còn"), M_(r"v = h - a u^2"), text_size=24))
        r2 = pg.add(row(T("2. Dùng nhanh"), M_(r"S = \frac{2}{3}"), T("· đáy · cao và tỉ số đồng dạng"),
                          M_(r"k^2"), text_size=24))
        self.speak("S31", old, FadeOut(strip), FadeIn(r1), FadeIn(r2), pause=N_)

        r3 = pg.add(row(T("3. Phân biệt cung parabol với đoạn thẳng, bẫy"), M_(r"1520\text{ m}^3"), text_size=24))
        self.speak("S32", FadeIn(r3), pause=P_)
        self.mark_qa("hoi5_tongket")

        # ================================================================== #
        # HỒI 6
        # ================================================================== #
        old = pg.clear_anim()
        ans = make_box(VGroup(row(T("a) Sai", ORANGE), T("|", TEXT_SUB), T("b) Đúng", TEAL), T("|", TEXT_SUB),
                                  T("c) Sai", ORANGE), T("|", TEXT_SUB), T("d) Đúng", TEAL),
                                  text_size=28, weight=BOLD, buff=0.2)),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=1.0)
        ans.move_to([0, -3.2, 0])
        self.assert_layout_safe(ans, "vung3", "answer")
        fig_final = VGroup(ax1_all, P1, P2_solid, cav, tk_o, ring)
        self.speak("S33", old, FadeIn(ans), pulse(fig_final), pause=P_)

        cta2 = row(T("Theo dõi kênh Ga Toán Học để xem thêm các bài toán hay", TEAL), text_size=26)
        if cta2.width > 7.2:
            cta2.scale_to_fit_width(7.2)
        cta2.move_to([0, -6.9, 0])
        self.assert_layout_safe(cta2, "vung4", "cta2")
        self.speak("S34", FadeIn(cta2), pause=N_)
        self.mark_qa("hoi6_dapan")
