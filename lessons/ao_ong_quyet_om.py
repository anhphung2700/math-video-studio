from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    ("s01", "Ông Quyết có một cái ao hình chữ nhật với cồn đất nhô ra để dựng chòi lá. Ta cần chọn vị trí mờ đẹp nhất để tối ưu đường đi."),
    ("s02", "Ao dài tám mươi mét, rộng bốn mươi mét, gắn hệ trục tọa độ tại góc o."),
    ("s03", "Quy ước mỗi đơn vị trên trục ứng với mười mét ngoài thực tế."),
    ("s04", "Khi đó ta có ngay tọa độ các góc ao là a bốn không, xê không tám, và bê bốn tám."),
    ("s05", "Cồn đất nằm phía trên đường chéo o bê, giới hạn bởi đường cong xê."),
    ("s06", "Mọi điểm mờ trên đường cong thỏa tích khoảng cách đến o y và o bê bằng căn năm."),
    ("s07", "Cần tìm mờ sao cho tổng đoạn đường mờ nờ cộng mờ pê đến hai trục là bé nhất."),
    ("s08", "Từ đó tính khoảng cách o mờ theo thực tế và làm tròn đến hàng phần chục của mét."),
    ("s09", "Chìa khóa bài này là chuyển toàn bộ hình học sang hàm số theo hoành độ ích."),
    ("s10", "Quan sát trên hình, đoạn mờ nờ và mờ pê ngắn nhất khi ta kẻ vuông góc xuống hai trục."),
    ("s11", "Vậy ta chỉ cần tìm phương trình đường cong xê, rồi tìm giá trị nhỏ nhất của ích cộng y."),
    ("s12", "Bước một, lập phương trình đường cong xê."),
    ("s13", "Đường thẳng o bê đi qua gốc tọa độ và điểm bê bốn tám, nên có phương trình hai ích trừ y bằng không."),
    ("s14", "Khoảng cách từ mờ đến o y bằng ích, còn đến o bê bằng trị tuyệt đối hai ích trừ y chia căn năm."),
    ("s15", "Do cồn đất nằm hoàn toàn phía trên o bê nên y lớn hơn hai ích, ta bỏ được dấu giá trị tuyệt đối."),
    ("s16", "Nhân chéo căn năm ta rút gọn ngay được phương trình y bằng hai ích cộng năm phần ích."),
    ("s17", "Bước hai, tìm vị trí mờ tối ưu để tổng đoạn đường là bé nhất."),
    ("s18", "Thay y vào tổng ích cộng y, ta thu được hàm mục tiêu ba ích cộng năm phần ích."),
    ("s19", "Vì ích dương, áp dụng bất đẳng thức Cô-si ta thấy tổng này luôn lớn hơn hoặc bằng hai căn mười lăm."),
    ("s20", "Dấu bằng xảy ra khi ba ích bằng năm phần ích, suy ra ích bình phương bằng năm phần ba."),
    ("s21", "Lấy căn dương ta được hoành độ tối ưu là căn năm phần ba, xấp xỉ một phẩy hai chín."),
    ("s22", "Bước ba, tính tung độ y và kiểm tra điều kiện cồn đất."),
    ("s23", "Khéo léo thay năm phần ích bằng ba ích, ta có ngay y bằng năm ích, xấp xỉ sáu phẩy bốn lăm."),
    ("s24", "Đối chiếu trên hình, tung độ này nhỏ hơn tám nên vị trí mờ nằm gọn trên bờ cồn đất trong ao."),
    ("s25", "Bước bốn, tính độ dài o mờ theo định lý Py-ta-go."),
    ("s26", "Do y bằng năm ích nên o mờ bằng căn hai mươi sáu ích bình, thay số ra căn một trăm ba mươi phần ba."),
    ("s27", "Chú ý một bẫy rất hay quên: đây mới là độ dài trên hệ trục, khoảng sáu phẩy năm tám đơn vị."),
    ("s28", "Nhân với tỉ lệ mười mét một đơn vị, ta được khoảng cách thực tế xấp xỉ sáu mươi lăm phẩy tám mét."),
    ("s29", "Tóm gọn ba bước nhớ nhanh: lập phương trình đường cong, dùng Cô-si cho tổng ích cộng y, rồi kiểm tra miền và đổi đơn vị thực tế."),
    ("s30", "Vậy khoảng cách thực tế từ gốc o đến vị trí dựng chòi là sáu mươi lăm phẩy tám mét. Hẹn gặp lại các bạn ở bài toán tiếp theo."),
]

INK = TEXT_MAIN

# ---- Ánh xạ toạ độ toán học -> Manim ----
O_POS = np.array([-0.90, 0.68, 0.0])
SCALE = 0.42


def pt(xm, ym):
    return O_POS + np.array([xm * SCALE, ym * SCALE, 0.0])


def y_c(x):
    return 2 * x + 5 / x


X_DEMO = 1.45
Y_DEMO = y_c(X_DEMO)
X_OPT = float(np.sqrt(5 / 3))
Y_OPT = 5 * X_OPT
X1 = 2 - np.sqrt(6) / 2
X2 = 2 + np.sqrt(6) / 2
M_DEMO = pt(X_DEMO, Y_DEMO)
M_OPT = pt(X_OPT, Y_OPT)
O_PT = pt(0, 0)


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, **kw):
    return make_inline_row(list(parts), **kw)


def tex_lab(s, color, fn, size=28):
    """Nhãn MathTex bám vị trí fn() (updater)."""
    m = MathTex(s, font_size=size, color=color)
    m.set_stroke(BG, width=5, background=True)
    m.move_to(fn())
    m.add_updater(lambda mm: mm.move_to(fn()))
    return m


def ra(v, a, b, color, length=0.2):
    """Góc vuông tại đỉnh v giữa hai tia v->a và v->b."""
    return studio_right_angle(Line(v, a), Line(v, b), length=length, color=color)


class AoOngQuyetOMScene(StudioMathScene):
    def construct(self):
        # ================= HÌNH VÙNG 2 =================
        helper = studio_axes(x_range=[0, 5, 1], y_range=[0, 10, 1],
                             x_length=5 * SCALE, y_length=10 * SCALE)
        helper.shift(O_POS - helper.c2p(0, 0))  # chỉ dùng để lấy mẫu đường cong

        pond = Polygon(pt(0, 0), pt(4, 0), pt(4, 8), pt(0, 8), stroke_color=TEXT_MAIN, stroke_width=2.2,
                       fill_color=BLUE_FILL, fill_opacity=0.08)
        curve = smooth_curve(helper, y_c, 0.63, 3.97, color=BLUE, num_points=450).set_stroke(BLUE, width=3.5)
        xs = np.linspace(X1, X2, 200)
        island = Polygon(*[pt(x, y_c(x)) for x in xs], stroke_width=0,
                         fill_color=BLUE_FILL, fill_opacity=0.30)
        OB = DashedLine(pt(0, 0), pt(4, 8), color=TEXT_SUB, stroke_width=2.4)
        OM_thin = Line(O_PT, M_DEMO, color=TEXT_SUB, stroke_width=1.8)

        lab_O = labeled_dot(pt(0, 0), "O", DL, INK, buff=0.10, font_size=30)
        lab_A = labeled_dot(pt(4, 0), "A", DR, INK, buff=0.10, font_size=30)
        lab_B = labeled_dot(pt(4, 8), "B", UR, INK, buff=0.10, font_size=30)
        lab_C = labeled_dot(pt(0, 8), "C", UL, INK, buff=0.10, font_size=30)
        dots_pond = VGroup(lab_O, lab_A, lab_B, lab_C)

        dot_M = Dot(M_DEMO, radius=0.085, color=INK)
        lab_M = tex_lab("M", INK, lambda: M_DEMO + np.array([0.22, 0.22, 0.0]), size=30)

        ox = Arrow(pt(-0.65, 0), pt(5.15, 0), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.2,
                   max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
        oy = Arrow(pt(0, -0.65), pt(0, 9.60), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.2,
                   max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
        lab_x = MathTex("x", font_size=30, color=TEXT_SUB).next_to(pt(5.15, 0), UP, buff=0.12)
        lab_y = MathTex("y", font_size=30, color=TEXT_SUB).next_to(pt(0, 9.60), LEFT, buff=0.14)
        axes_all = VGroup(ox, oy, lab_x, lab_y)

        br80 = dimension_brace(pt(4, 0), pt(4, 8), r"80\text{ m}", offset=-0.7, font_size=28)
        br40 = dimension_brace(pt(0, 0), pt(4, 0), r"40\text{ m}", offset=-0.62, font_size=28)
        braces = VGroup(br80, br40)

        title = make_title("TỐI ƯU VỊ TRÍ", "DỰNG CHÒI")
        strip = make_strip_summary([
            M_(r"O(0;0),\; B(4;8)"), T("|"),
            M_(r"d(M,Oy)\cdot d(M,OB) = \sqrt{5}"), T("|"),
            M_(r"\min(MN+MP)", PURPLE), T("|"),
            T("1 đv ="), M_(r"10\text{ m}", ORANGE)])

        # ================= HỒI 1 =================
        self.add(title)
        q1 = make_box(VGroup(
            row(T("Tìm vị trí"), M_("M", TEAL), T("tối ưu để tính")),
            row(T("khoảng cách"), M_("OM", TEAL), T("?"))).arrange(DOWN, buff=0.2), border_color=TEAL)
        q1.move_to([0, -2.9, 0])
        cta = row(T("Theo dõi từng bước giải nhé!", TEAL)).move_to([0, -6.8, 0])
        self.assert_layout_safe(q1, "vung3", "q1")
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s01",
                   LaggedStart(FadeIn(pond), Create(curve), FadeIn(island), FadeIn(dots_pond),
                               Create(OM_thin), FadeIn(dot_M), FadeIn(lab_M), FadeIn(q1), FadeIn(cta),
                               lag_ratio=0.3),
                   pause=0.72, max_anim=2.6)
        self.mark_qa("hoi1_mo_dau")

        # ================= HỒI 2a =================
        a1 = row(T("Ao chữ nhật: dài"), M_(r"80\text{ m}", BLUE), T(", rộng"), M_(r"40\text{ m}", BLUE))
        a2 = row(T("Hệ trục"), M_("Oxy"), T(": 1 đơn vị ="), M_(r"10\text{ m}", ORANGE))
        a3 = row(T("Tọa độ:"), M_(r"A(4;0),\; C(0;8),\; B(4;8)"))
        g2a = layout_left_column([a1, a2, a3], top_y=-1.18)
        self.assert_layout_safe(g2a, "vung3", "hoi2a")
        self.speak("s02", FadeOut(q1), FadeOut(cta), FadeIn(braces), Create(ox), Create(oy),
                   FadeIn(lab_x), FadeIn(lab_y), FadeIn(a1), pause=0.32)
        self.speak("s03", FadeIn(a2), pause=0.32)

        new_A = labeled_dot(pt(4, 0), "A(4;0)", DR, INK, buff=0.10, font_size=28)
        new_B = labeled_dot(pt(4, 8), "B(4;8)", UR, INK, buff=0.10, font_size=28)
        new_C = labeled_dot(pt(0, 8), "C(0;8)", UL, INK, buff=0.10, font_size=28)
        self.speak("s04", FadeOut(braces),
                   ReplacementTransform(VGroup(lab_A[0], lab_A[1]), VGroup(new_A[0], new_A[1])),
                   ReplacementTransform(VGroup(lab_B[0], lab_B[1]), VGroup(new_B[0], new_B[1])),
                   ReplacementTransform(VGroup(lab_C[0], lab_C[1]), VGroup(new_C[0], new_C[1])),
                   Create(OB), FadeIn(a3), pause=0.72)
        self.mark_qa("hoi2a_he_truc")

        # ================= HỒI 2b =================
        b1 = row(T("Đường cong"), M_("(C)", BLUE), T("nằm phía trên đường chéo"), M_("OB"))
        b2 = row(M_(r"d(M,Oy)\cdot d(M,OB) = \sqrt{5}"))
        b3 = row(T("Tổng"), M_("MN + MP", PURPLE), T("bé nhất"), M_(r"(N \in Oy,\; P \in Ox)"))
        g2b = layout_left_column([b1, b2, b3], top_y=-1.18)
        self.assert_layout_safe(g2b, "vung3", "hoi2b")
        self.speak("s05", FadeOut(g2a), flash_edge(curve.copy().set_stroke(width=7), "#1D4ED8"),
                   pulse(island), FadeIn(b1), pause=0.32)

        H_DEMO_T = (X_DEMO + 2 * Y_DEMO) / 5.0
        H_DEMO = pt(H_DEMO_T, 2 * H_DEMO_T)
        N0_DEMO = pt(0, Y_DEMO)
        P0_DEMO = pt(X_DEMO, 0)
        g_MN0 = Line(M_DEMO, N0_DEMO, color=BLUE, stroke_width=3.4)
        g_MH = DashedLine(M_DEMO, H_DEMO, color=ORANGE, stroke_width=3.2, dash_length=0.12)
        g_ra_N0 = ra(N0_DEMO, M_DEMO, O_PT, BLUE)
        g_ra_H = ra(H_DEMO, M_DEMO, O_PT, ORANGE)
        gio = VGroup(g_MN0, g_MH, g_ra_N0, g_ra_H)
        self.speak("s06", Create(g_MN0), Create(g_MH), FadeIn(g_ra_N0), FadeIn(g_ra_H), FadeIn(b2), pause=0.32)

        N_SL, P_SL = pt(0, 7.15), pt(1.95, 0)
        sl_MN = DashedLine(M_DEMO, N_SL, color=BLUE, stroke_width=3.0, dash_length=0.12)
        sl_MP = DashedLine(M_DEMO, P_SL, color=ORANGE, stroke_width=3.0, dash_length=0.12)
        sl_dN = Dot(N_SL, radius=0.07, color=BLUE)
        sl_dP = Dot(P_SL, radius=0.07, color=ORANGE)
        sl_lN = tex_lab("N", BLUE, lambda: N_SL + LEFT * 0.28)
        sl_lP = tex_lab("P", ORANGE, lambda: P_SL + DOWN * 0.3)
        slants = VGroup(sl_MN, sl_MP, sl_dN, sl_dP, sl_lN, sl_lP)
        self.speak("s07", FadeOut(gio), Create(sl_MN), Create(sl_MP), FadeIn(sl_dN), FadeIn(sl_dP),
                   FadeIn(sl_lN), FadeIn(sl_lP), FadeIn(b3), pause=0.32)

        q2 = make_box(VGroup(row(T("Tính"), M_("OM", TEAL), T("thực tế")),
                             row(T("(làm tròn hàng phần chục)"))).arrange(DOWN, buff=0.16), border_color=TEAL)
        q2.move_to([0, -4.55, 0])
        self.assert_layout_safe(VGroup(g2b, q2), "vung3", "hoi2b_q")
        self.speak("s08", FadeIn(q2), pause=0.72)
        self.mark_qa("hoi2b_du_kien_cau_hoi")

        # ================= HỒI 3 =================
        c0 = row(T("Chiến lược giải:", TEAL))
        c1 = row(T("1. Lập phương trình đường cong"), M_("(C)", BLUE), T("theo"), M_("x", BLUE))
        c2 = row(T("2. Đưa"), M_("MN + MP", PURPLE), T("về"), M_("x + y", PURPLE), T("rồi tối ưu"))
        g3 = layout_left_column([c0, c1, c2], top_y=-1.18)
        self.assert_layout_safe(g3, "vung3", "hoi3")
        self.speak("s09", FadeOut(g2b), FadeOut(q2), FadeIn(strip), FadeIn(c0), FadeIn(c1), pause=0.32)

        # ---- ValueTracker #1: kéo đường xiên về đường vuông góc ----
        t_proj = ValueTracker(0.0)

        def N_t():
            return pt(0, 7.20 + (Y_DEMO - 7.20) * t_proj.get_value())

        def P_t():
            return pt(2.10 + (X_DEMO - 2.10) * t_proj.get_value(), 0)

        def op_t():
            return float(np.clip((t_proj.get_value() - 0.92) / 0.08, 0, 1))

        MN_t = always_redraw(lambda: DashedLine(M_DEMO, N_t(), color=BLUE, stroke_width=3.2, dash_length=0.12))
        MP_t = always_redraw(lambda: DashedLine(M_DEMO, P_t(), color=ORANGE, stroke_width=3.2, dash_length=0.12))
        dN_t = always_redraw(lambda: Dot(N_t(), radius=0.07, color=BLUE))
        dP_t = always_redraw(lambda: Dot(P_t(), radius=0.07, color=ORANGE))
        lN_t = tex_lab("N", BLUE, lambda: N_t() + LEFT * 0.28)
        lP_t = tex_lab("P", ORANGE, lambda: P_t() + DOWN * 0.3)
        raN_t = always_redraw(lambda: ra(N_t(), M_DEMO, O_PT, BLUE).set_opacity(op_t()))
        raP_t = always_redraw(lambda: ra(P_t(), M_DEMO, O_PT, ORANGE).set_opacity(op_t()))
        trk1 = [MN_t, MP_t, dN_t, dP_t, lN_t, lP_t, raN_t, raP_t]

        self.remove(slants)
        self.add(*trk1)
        self.speak("s10", t_proj.animate.set_value(1.0), FadeIn(c2), pause=0.32, max_anim=2.2)

        lN0 = tex_lab("N_0", BLUE, lambda: N_t() + LEFT * 0.34)
        lP0 = tex_lab("P_0", ORANGE, lambda: P_t() + DOWN * 0.3)
        self.speak("s11", pulse(MN_t), pulse(MP_t), ReplacementTransform(lN_t, lN0),
                   ReplacementTransform(lP_t, lP0), pause=0.72)
        self.mark_qa("hoi3_chien_luoc")

        # ================= HỒI 4 - BƯỚC 1 =================
        s1h = row(T("Bước 1: Lập phương trình đường cong", TEAL), M_("(C)", TEAL))
        s1a = row(T("• OB qua"), M_("O(0;0),\\, B(4;8)"), T(":"), M_(r"2x - y = 0", ORANGE))
        s1b = row(T("•"), M_(r"d(M,Oy) = x,\; d(M,OB) = \dfrac{|2x - y|}{\sqrt{5}}"))
        s1c = row(T("• Cồn đất trên OB nên"), M_(r"y > 2x:"), M_(r"\dfrac{x\,(y - 2x)}{\sqrt{5}} = \sqrt{5}"))
        s1d = row(M_(r"\Leftrightarrow x(y - 2x) = 5 \Leftrightarrow y = 2x + \dfrac{5}{x}", BLUE))
        g41 = layout_left_column([s1h, s1a, s1b, s1c, s1d], top_y=-1.08, buff=0.1)
        self.assert_layout_safe(g41, "vung3", "buoc1")

        MH = DashedLine(M_DEMO, H_DEMO, color=ORANGE, stroke_width=3.2, dash_length=0.12)
        raH = ra(H_DEMO, M_DEMO, O_PT, ORANGE)
        self.speak("s12", FadeOut(g3), FadeOut(MP_t), FadeOut(dP_t), FadeOut(lP0), FadeOut(raP_t),
                   Create(MH), FadeIn(raH), FadeIn(s1h), pause=0.32)
        OB_hl = OB.copy()
        self.speak("s13", flash_edge(OB_hl.set_stroke(width=6), ORANGE), OB.animate.set_color(ORANGE),
                   FadeIn(s1a), pause=0.32)
        self.speak("s14", pulse(MN_t), pulse(MH), FadeIn(s1b), pause=0.32)
        tri_obc = Polygon(pt(0, 0), pt(4, 8), pt(0, 8), stroke_width=0, fill_color=BLUE_FILL, fill_opacity=0.14)
        self.speak("s15", FadeIn(tri_obc), FadeIn(s1c), pause=0.32)
        self.speak("s16", FadeOut(tri_obc), FadeIn(s1d), pause=0.72)
        self.mark_qa("hoi4_buoc1_phuong_trinh")

        # ================= HỒI 4 - BƯỚC 2 =================
        # ---- ValueTracker #2: trượt M trên (C) tìm cực tiểu x + y ----
        x_tracker = ValueTracker(2.65)
        num_vis = ValueTracker(0.0)

        def Mx():
            xv = x_tracker.get_value()
            return pt(xv, y_c(xv))

        def N0x():
            return pt(0, y_c(x_tracker.get_value()))

        def P0x():
            return pt(x_tracker.get_value(), 0)

        dot_Mx = Dot(Mx(), radius=0.085, color=INK)
        dot_Mx.add_updater(lambda d: d.move_to(Mx()))
        lab_Mx = tex_lab("M", INK, lambda: Mx() + np.array([0.22, 0.22, 0.0]), size=30)
        MN0x = always_redraw(lambda: Line(Mx(), N0x(), color=BLUE, stroke_width=3.4))
        MP0x = always_redraw(lambda: Line(Mx(), P0x(), color=ORANGE, stroke_width=3.4))
        raNx = always_redraw(lambda: ra(N0x(), Mx(), O_PT, BLUE))
        raPx = always_redraw(lambda: ra(P0x(), Mx(), O_PT, ORANGE))
        lab_xs = tex_lab("x", BLUE, lambda: (Mx() + N0x()) / 2 + DOWN * 0.22, size=26)
        lab_ys = tex_lab("y", ORANGE, lambda: (Mx() + P0x()) / 2 + RIGHT * 0.2, size=26)
        lab_P0x = tex_lab("P_0", ORANGE, lambda: P0x() + DOWN * 0.3, size=26)

        def sum_label():
            xv = x_tracker.get_value()
            val = f"{3 * xv + 5 / xv:.2f}".replace(".", ",")
            r = row(M_(r"x+y=", PURPLE), T(val, PURPLE))
            r.shift([1.55 - r.get_left()[0], 2.50 - r.get_center()[1], 0])
            return r.set_opacity(num_vis.get_value())

        sum_lab = always_redraw(sum_label)

        trk2 = VGroup(dot_Mx, lab_Mx, MN0x, MP0x, raNx, raPx, lab_xs, lab_ys, lab_P0x)
        demo_all = VGroup(dot_M, lab_M, OM_thin, MN_t, dN_t, lN0, raN_t, MH, raH)

        s2h = row(T("Bước 2: Tối ưu tổng", TEAL), M_("MN + MP", TEAL))
        s2a = row(T("•"), M_(r"MN + MP \ge x + y = 3x + \dfrac{5}{x}\;\;(x>0)"))
        s2b = row(T("• Cô-si:"), M_(r"3x + \dfrac{5}{x} \ge 2\sqrt{3x \cdot \tfrac{5}{x}} = 2\sqrt{15}"))
        s2c = row(T("• Dấu bằng khi"), M_(r"3x = \dfrac{5}{x} \Leftrightarrow x^2 = \dfrac{5}{3}"))
        s2d = row(M_(r"\Rightarrow x = \sqrt{\dfrac{5}{3}} \approx 1{,}29", PURPLE))
        g42 = layout_left_column([s2h, s2a, s2b, s2c, s2d], top_y=-1.08, buff=0.1)
        self.assert_layout_safe(g42, "vung3", "buoc2")
        self.assert_layout_safe(sum_lab, "vung2", "sum_lab")

        self.speak("s17", FadeOut(g41), FadeOut(demo_all), OB.animate.set_color(TEXT_SUB),
                   FadeIn(trk2), FadeIn(s2h), pause=0.32)
        self.add(sum_lab)
        self.speak("s18", x_tracker.animate.set_value(0.92), num_vis.animate.set_value(1.0),
                   FadeIn(s2a), pause=0.32, max_anim=2.6)
        self.speak("s19", FadeIn(s2b), pause=0.32)
        self.speak("s20", x_tracker.animate.set_value(X_OPT), FadeIn(s2c), pause=0.32, max_anim=2.2)

        lab_Ms = tex_lab(r"M^{*}", PURPLE, lambda: Mx() + np.array([0.3, 0.22, 0.0]), size=30)
        self.speak("s21", dot_Mx.animate.set_color(PURPLE), FadeOut(lab_Mx), FadeIn(lab_Ms),
                   pulse(dot_Mx), FadeIn(s2d), pause=0.72)
        self.mark_qa("hoi4_buoc2_toi_uu")

        # ================= HỒI 4 - BƯỚC 3 =================
        s3h = row(T("Bước 3: Tìm y và kiểm tra điều kiện", TEAL))
        s3a = row(T("• Vì"), M_(r"\dfrac{5}{x} = 3x \Rightarrow y = 2x + 3x = 5x"))
        s3b = row(M_(r"\Rightarrow y = 5\sqrt{\dfrac{5}{3}} \approx 6{,}45", PURPLE))
        s3c = row(T("• Kiểm tra:", TEAL), M_(r"y \approx 6{,}45 < 8", TEAL))
        s3d = row(T("nên", TEAL), M_(r"M^{*}", PURPLE), T("thuộc cồn đất (thỏa mãn)", TEAL))
        g43 = layout_left_column([s3h, s3a, s3b, s3c, s3d], top_y=-1.08, buff=0.1)
        self.assert_layout_safe(g43, "vung3", "buoc3")
        lab_yv = tex_lab(r"y \approx 6{,}45", PURPLE, lambda: N0x() + LEFT * 0.78, size=28)

        self.speak("s22", FadeOut(g42), num_vis.animate.set_value(0.0), FadeIn(s3h), pause=0.32)
        self.remove(sum_lab)
        self.speak("s23", FadeIn(lab_yv), pulse(raNx), FadeIn(s3a), FadeIn(s3b), pause=0.32)
        CB = Line(pt(0, 8), pt(4, 8), color=TEAL, stroke_width=6)
        self.speak("s24", flash_edge(CB, TEAL), FadeIn(s3c), FadeIn(s3d), pause=0.72)
        self.mark_qa("hoi4_buoc3_kiem_tra")

        # ================= HỒI 4 - BƯỚC 4 =================
        s4h = row(T("Bước 4: Tính OM và đổi sang thực tế", TEAL))
        s4a = row(M_(r"OM = \sqrt{x^2 + y^2} = \sqrt{x^2 + 25x^2} = \sqrt{26x^2}"))
        s4b = row(M_(r"OM = \sqrt{26 \cdot \dfrac{5}{3}} = \sqrt{\dfrac{130}{3}} \approx 6{,}58"))
        s4c = row(T("• Chú ý: 6,58 là độ dài trên hệ trục", ORANGE))
        s4d = row(T("• Thực tế:", PURPLE), M_(r"OM = 10\sqrt{\dfrac{130}{3}} \approx 65{,}828 \approx 65{,}8\text{ m}", PURPLE))
        g44 = layout_left_column([s4h, s4a, s4b, s4c, s4d], top_y=-1.08, buff=0.1)
        self.assert_layout_safe(g44, "vung3", "buoc4")

        tri_vuong = Polygon(pt(0, 0), pt(X_OPT, 0), M_OPT, stroke_width=0, fill_color=PURPLE_FILL, fill_opacity=0.16)
        OM_star = Line(O_PT, M_OPT, color=PURPLE, stroke_width=4.5)
        lab_OM = tex_lab("OM", PURPLE, lambda: np.array([-1.42, 2.0, 0.0]), size=30)
        self.speak("s25", FadeOut(g43), FadeOut(lab_yv), FadeIn(tri_vuong), Create(OM_star), FadeIn(lab_OM),
                   FadeIn(s4h), pause=0.32)
        self.speak("s26", pulse(OM_star), FadeIn(s4a), FadeIn(s4b), pause=0.32)
        self.speak("s27", pulse(strip[0]), FadeIn(s4c), pause=0.32)
        self.speak("s28", FadeIn(s4d), pause=0.72)
        self.mark_qa("hoi4_buoc4_tinh_om")

        # ================= HỒI 5 =================
        e1 = row(T("1. Lập phương trình"), M_(r"y = 2x + \dfrac{5}{x}", BLUE), T("từ tích khoảng cách"))
        e2 = row(T("2. Kẻ vuông góc xuống hai trục rồi Cô-si"), M_(r"3x + \dfrac{5}{x}", PURPLE))
        e3 = row(T("3. Kiểm tra"), M_(r"y < 8", TEAL), T("và nhớ nhân tỉ lệ"), M_(r"10\text{ m}", ORANGE))
        g5 = layout_left_column([e1, e2, e3], top_y=-1.5, buff=0.5)
        self.assert_layout_safe(g5, "vung3", "hoi5")
        self.speak("s29", FadeOut(strip), FadeOut(g44), FadeIn(g5), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6 =================
        ans_row = row(T("ĐÁP SỐ:", ANS_BORDER), M_(r"OM \approx 65{,}8\text{ m}", INK), text_size=38, weight=BOLD)
        ans = make_box(ans_row, fill_color=ANS_BG, border_color=ANS_BORDER, pad_x=0.45, pad_y=0.3)
        ans.move_to([0, -3.4, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s30", FadeOut(g5), FadeIn(ans), pulse(OM_star), pulse(dot_Mx), pause=0.72)
        self.mark_qa("hoi6_dap_an")
