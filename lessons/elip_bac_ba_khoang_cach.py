from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # Hồi 1 - đọc trọn vẹn đề bài (chưa tóm tắt, chưa dựng hình)
    ("s1_1", "Bài e-líp kết hợp hàm bậc ba này, nhìn khó nhưng giải chỉ ba bước. Trước hết, cùng đọc kỹ đề bài."),
    ("s1_2", "Một khuôn viên có dạng hình e-líp, trục lớn dài mười mét, trục bé dài sáu mét."),
    ("s1_3", "Người ta làm một lối đi có dạng đường cong Cê, là đồ thị của hàm số bậc ba, nhận tâm O của e-líp làm tâm đối xứng."),
    ("s1_4", "Đường cong Cê tiếp xúc với e-líp tại hai điểm A và Bê, nằm trên hai đường thẳng vuông góc với trục lớn, đi qua hai tiêu điểm."),
    ("s1_5", "Gọi đê là khoảng cách lớn nhất từ một điểm em-mờ trên cung A Bê của đường cong Cê đến đoạn thẳng A Bê. Tính đê, làm tròn đến hàng phần trăm."),
    # Hồi 2 - sau khi đọc hết đề mới tóm tắt và dựng hình
    ("s2_1", "Đọc xong đề, ta tóm tắt: khuôn viên e-líp có trục lớn mười mét, trục bé sáu mét."),
    ("s2_2", "Đường cong Cê là hàm bậc ba, nhận tâm O làm tâm đối xứng."),
    ("s2_3", "Cê tiếp xúc với e-líp tại A và Bê, nằm ngay trên hai tiêu điểm."),
    ("s2_4", "Tính khoảng cách lớn nhất đê từ cung A Bê đến đoạn thẳng A Bê."),
    ("s3_1", "Bước một, lập phương trình e-líp và tìm tọa độ hai tiếp điểm."),
    ("s3_2", "Ta có a bằng năm, bê bằng ba, suy ra tiêu cự cê bằng bốn."),
    ("s3_3", "Thay ích bằng âm bốn, ta được tung độ điểm A bằng chín phần năm."),
    ("s3_4", "Lấy đạo hàm nhánh trên e-líp, hệ số góc tại A bằng bốn phần năm."),
    ("s3_5", "Bước hai, tìm hiệu giữa hàm bậc ba và đường thẳng A Bê."),
    ("s3_6", "Đường thẳng A Bê qua gốc O có phương trình chín ích cộng hai mươi i bằng không."),
    ("s3_7", "Đường cong Cê cắt A Bê tại âm bốn, không và bốn, nên phân tích rất gọn."),
    ("s3_8", "Đạo hàm hai vế tại âm bốn, giải ra em-mờ bằng năm phần một trăm hai mươi tám."),
    ("s3_9", "Bước ba, lập hàm khoảng cách từ điểm em-mờ đến đoạn thẳng A Bê."),
    ("s3_10", "Khoảng cách tỉ lệ trực tiếp với trị tuyệt đối ích mũ ba trừ mười sáu ích."),
    ("s3_11", "Khoảng cách đạt cực đại tại điểm em-mờ không, khi tiếp tuyến song song A Bê."),
    ("s3_12", "Thay ích bằng âm bốn trên căn ba, ta được đê xấp xỉ không phẩy tám mươi tám mét."),
    ("s4_1", "Tóm tắt ba bước giải: một, tìm tiếp điểm và hệ số góc trên e-líp."),
    ("s4_2", "Hai, dùng giao điểm để tách nhân tử hàm hiệu thật nhanh."),
    ("s4_3", "Ba, khảo sát hàm bậc ba tìm khoảng cách cực đại."),
    ("s5_1", "Đáp số cuối cùng là không phẩy tám mươi tám mét. Chúc các bạn học tốt."),
]

INK = TEXT_MAIN
INDENT = 0.35
X0 = -4 / np.sqrt(3)


def f_c(x):
    return 5 / 128 * x ** 3 - 43 / 40 * x


def proj_ab(x, y):
    s = (9 * x + 20 * y) / 481
    return x - 9 * s, y - 20 * s


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts))


class ElipBacBaKhoangCachScene(StudioMathScene):
    def construct(self):
        ORIGIN_PT = np.array([0.0, 2.68, 0.0])
        SCALE = 0.60
        axes = studio_axes(x_range=[-5.8, 5.8, 1], y_range=[-3.5, 3.7, 1],
                           x_length=11.6 * SCALE, y_length=7.2 * SCALE)
        axes.shift(ORIGIN_PT - axes.c2p(0, 0))

        def P(x, y):
            return axes.c2p(x, y)

        def tex_lab(s, color, anchor, direction, buff=0.08):
            m = MathTex(s, color=color).scale(0.62)
            m.set_stroke(BG, width=5, background=True)
            m.next_to(anchor, direction, buff=buff)
            return m

        # ---- Hình ----
        ellipse = ParametricFunction(lambda t: P(5 * np.cos(t), 3 * np.sin(t)),
                                     t_range=[0, TAU, TAU / 480], color=BLUE, stroke_width=3.2,
                                     fill_color=BLUE, fill_opacity=0.10)
        curve = ParametricFunction(lambda x: P(x, f_c(x)), t_range=[-4, 4, 8 / 480],
                                   color=ORANGE, stroke_width=3.6)
        lab_A = labeled_dot(P(-4, 1.8), "A", UL, ORANGE, buff=0.2, font_size=30)
        lab_B = labeled_dot(P(4, -1.8), "B", DR, ORANGE, buff=0.2, font_size=30)
        lab_O = labeled_dot(P(0, 0), "O", DL, INK, buff=0.2, font_size=30)
        dot_A, dot_B, dot_O = lab_A.dot, lab_B.dot, lab_O.dot
        AB = DashedLine(P(-4, 1.8), P(4, -1.8), color=PURPLE, stroke_width=2.6)
        fig_AB = VGroup(lab_A, lab_B, lab_O)

        lab_F1 = labeled_dot(P(-4, 0), "F_1", DL, BLUE, buff=0.16, font_size=26)
        lab_F2 = labeled_dot(P(4, 0), "F_2", UR, BLUE, buff=0.16, font_size=26)
        dot_F1, dot_F2 = lab_F1.dot, lab_F2.dot
        gio1 = DashedLine(P(-4, -2.7), P(4 * 0 - 4, 2.7), color=TEXT_SUB, stroke_opacity=0.65, stroke_width=2)
        gio2 = DashedLine(P(4, -2.7), P(4, 2.7), color=TEXT_SUB, stroke_opacity=0.65, stroke_width=2)
        foci = VGroup(lab_F1, lab_F2, gio1, gio2)

        dim10 = VGroup(DoubleArrow(P(-5, 0), P(5, 0), buff=0, color=BLUE, stroke_width=2,
                                   tip_length=0.14),
                       tex_lab(r"10\text{ m}", BLUE, P(0, 0), UP, 0.1).move_to(P(-2.0, 0.42)))
        dim6 = VGroup(DoubleArrow(P(0, -3), P(0, 3), buff=0, color=BLUE, stroke_width=2,
                                  tip_length=0.14),
                      tex_lab(r"6\text{ m}", BLUE, P(0, 0), RIGHT, 0.1).move_to(P(0.55, -1.7)))

        tan_A = DashedLine(P(-5.3, 1.8 - 0.8 * 1.3), P(-2.3, 1.8 + 0.8 * 1.7),
                           color=ORANGE, stroke_opacity=0.85, stroke_width=2.6)

        title = make_title("Khoảng cách cực đại")
        pin = make_pin_note([T("Tìm"), M_(r"d_{\max}"), T("với"), M_("M"), T("trên cung"), M_("AB")])
        step = make_step_label("Đề bài")

        # ================= HỒI 1: ĐỌC TRỌN VĂN ĐỀ (chưa tóm tắt) =================
        sz, pt = 28, 0.56

        p1 = make_paragraph([("b", "Bài toán."), ("t", "Một khuôn viên có dạng hình elip"), ("m", r"(E)"),
                             ("t", "với trục lớn dài"), ("m", r"10\text{ m}"), ("t", "và trục bé dài"),
                             ("m", r"6\text{ m}"), ("t", ".")], text_size=sz, pitch=pt)
        p2 = make_paragraph([("t", "Người ta làm một lối đi có dạng đường cong"), ("m", r"(C)"),
                             ("t", ", là đồ thị của một hàm số bậc ba nhận tâm"), ("m", "O"),
                             ("t", "của elip làm tâm đối xứng.")], text_size=sz, pitch=pt)
        p3 = make_paragraph([("m", r"(C)"), ("t", "tiếp xúc với"), ("m", r"(E)"), ("t", "tại hai điểm"),
                             ("m", "A"), ("t", "và"), ("m", "B"),
                             ("t", "nằm trên hai đường thẳng vuông góc với trục lớn đi qua hai tiêu điểm"),
                             ("m", "F_1, F_2"), ("t", ".")], text_size=sz, pitch=pt)
        p4 = make_paragraph([("t", "Gọi"), ("m", "d"), ("t", "là khoảng cách lớn nhất từ một điểm"), ("m", "M"),
                             ("t", "trên cung"), ("m", "AB"), ("t", "của"), ("m", r"(C)"),
                             ("t", "đến đoạn thẳng"), ("m", "AB"),
                             ("t", ". Tính"), ("m", "d"), ("t", ", làm tròn đến hàng phần trăm.")],
                            text_size=sz, pitch=pt)
        paras = [p1, p2, p3, p4]
        top = Z2_STAGE[1] - 0.12
        for para, gap in zip(paras, [0.4, 0.4, 0.4, 0]):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        page = VGroup(*paras)
        self.assert_layout_safe(page, "vung2_3", "de_bai")

        def focus(keep):
            return AnimationGroup(*[q.animate.set_opacity(1.0 if any(q is k for k in keep) else 0.28)
                                    for q in paras])

        self.add(title, step)
        self.speak("s1_1", Write(page, lag_ratio=0.04), pause=0.32, max_anim=3.6)
        self.speak("s1_2", focus([p1]), pause=0.32)
        self.speak("s1_3", focus([p2]), pause=0.32)
        self.speak("s1_4", focus([p3]), pause=0.32)
        self.speak("s1_5", focus([p4]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2 =================
        r1 = row(T("Elip (E) có trục lớn"), M_(r"10\text{ m}", BLUE), T("và trục bé"), M_(r"6\text{ m}", BLUE))
        r2 = row(T("(C):"), M_(r"y = mx^3 + nx^2 + px + q", ORANGE), T("đối xứng qua"), M_("O"))
        r3 = row(T("(C) tiếp xúc (E) tại"), M_("A, B"), T("ứng với"), M_("F_1, F_2"))
        step2 = make_step_label("Đề bài · Dữ kiện")
        g2 = layout_left_column([r1, r2, r3])
        self.assert_layout_safe(g2, "vung3", "hoi2")
        self.speak("s2_1", FadeOut(page, shift=UP * 0.3), FadeOut(step), FadeIn(step2),
                   LaggedStart(Create(axes), Create(ellipse), Create(curve),
                               FadeIn(fig_AB), Create(AB), lag_ratio=0.3),
                   FadeIn(dim10), FadeIn(dim6), FadeIn(r1), pause=0.38, max_anim=2.8)
        self.speak("s2_2", flash_edge(curve), pulse(dot_O), FadeIn(r2), pause=0.38)
        self.speak("s2_3", FadeIn(foci), pulse(dot_A), pulse(dot_B), FadeIn(r3), pause=0.38)
        end_box = make_box(VGroup(row(T("Tìm"), M_(r"d = \max d(M, AB)")),
                                  row(T("với"), M_(r"M \in"), T("cung"), M_("AB"),
                                      T("(làm tròn 0,01)"))).arrange(DOWN, buff=0.18),
                           border_color=TEAL)
        end_box.move_to([0, -4.6, 0])
        self.assert_layout_safe(end_box, "vung3", "end_box")
        self.speak("s2_4", pulse(AB), FadeIn(end_box), pause=0.85)
        self.mark_qa("hoi2_nhac_de")

        # ================= HỒI 3 - BƯỚC 1 =================
        a1 = row(T("Ta có"), M_(r"a = 5,\; b = 3"), T("nên"), M_(r"c = \sqrt{a^2 - b^2} = 4"))
        a2 = row(T("Phương trình elip (E):"), M_(r"\dfrac{x^2}{25} + \dfrac{y^2}{9} = 1", BLUE))
        a3 = row(T("Thay"), M_(r"x = \pm 4"), T("được"), M_(r"A\!\left(-4; \dfrac{9}{5}\right),\; B\!\left(4; -\dfrac{9}{5}\right)"))
        a4 = row(T("Tiếp tuyến tại A:"), M_(r"y' = \dfrac{-3x}{5\sqrt{25 - x^2}} \Rightarrow k_A = \dfrac{4}{5}", ORANGE))
        step_1 = make_step_label("Bước 1 · Tiếp điểm A, B")
        g31 = layout_left_column([a1, a2, a3, a4], top_y=-1.08, buff=0.3)
        self.assert_layout_safe(g31, "vung3", "buoc1")
        self.speak("s3_1", FadeOut(g2), FadeOut(end_box), FadeOut(dim10), FadeOut(dim6),
                   FadeOut(step2), FadeIn(step_1), FadeIn(pin), FadeIn(a1), pause=0.38)
        self.speak("s3_2", pulse(dot_F1), pulse(dot_F2), FadeIn(a2), pause=0.38)
        self.speak("s3_3", pulse(dot_A), pulse(dot_B), FadeIn(a3), pause=0.38)
        self.speak("s3_4", Create(tan_A), FadeIn(a4), pause=0.85)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2 =================
        b1 = row(T("Đường thẳng AB:"), M_(r"y = -\dfrac{9}{20}x \Leftrightarrow 9x + 20y = 0", PURPLE))
        b2 = row(T("(C) cắt AB tại ba điểm có hoành độ"), M_(r"-4;\, 0;\, 4"))
        b3 = row(T("nên"), M_(r"f(x) + \dfrac{9}{20}x = mx(x^2 - 16)", ORANGE))
        b4 = row(T("Đạo hàm hai vế tại"), M_(r"x = -4"), T("được"))
        b5 = row(M_(r"\dfrac{4}{5} + \dfrac{9}{20} = 32m \Rightarrow m = \dfrac{5}{128}"))
        step_2 = make_step_label("Bước 2 · Tách nhân tử")
        g32 = layout_left_column([b1, b2, b3, b4, b5], top_y=-1.08, buff=0.24)
        b3.shift(RIGHT * INDENT)
        b5.shift(RIGHT * INDENT)
        self.assert_layout_safe(g32, "vung3", "buoc2")
        self.speak("s3_5", FadeOut(g31), FadeOut(step_1), FadeIn(step_2), pause=0.38)
        self.speak("s3_6", pulse(AB), pulse(dot_O), FadeIn(b1), pause=0.38)
        self.speak("s3_7", pulse(dot_A), pulse(dot_O), pulse(dot_B), FadeIn(b2), FadeIn(b3), pause=0.38)
        self.speak("s3_8", pulse(tan_A), FadeIn(b4), FadeIn(b5), pause=0.85)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3 =================
        t_m = ValueTracker(-3.75)
        vis = ValueTracker(0.0)
        lock = ValueTracker(0.0)

        def mh():
            xm = t_m.get_value()
            ym = f_c(xm)
            xh, yh = proj_ab(xm, ym)
            return xm, ym, xh, yh

        def nrm():
            n = np.array([9.0, 20.0, 0.0])
            return n / np.linalg.norm(n)

        dot_M = always_redraw(lambda: Dot(P(*mh()[:2]), radius=0.075, color=PURPLE).set_opacity(vis.get_value()))
        dot_H = always_redraw(lambda: Dot(P(*mh()[2:]), radius=0.055, color=PURPLE).set_opacity(vis.get_value()))
        seg_MH = always_redraw(lambda: Line(P(*mh()[:2]), P(*mh()[2:]), color=PURPLE, stroke_width=3.6
                                            ).set_opacity(vis.get_value()))
        ang_H = always_redraw(lambda: studio_right_angle(Line(P(*mh()[:2]), P(*mh()[2:])), AB, length=0.2, color=PURPLE
                                                         ).set_opacity(vis.get_value()))
        lab_M = MathTex("M", color=PURPLE).scale(0.62).set_stroke(BG, width=5, background=True)
        lab_M0 = MathTex("M_0", color=PURPLE).scale(0.62).set_stroke(BG, width=5, background=True)
        lab_H0 = MathTex("H_0", color=PURPLE).scale(0.62).set_stroke(BG, width=5, background=True)
        lab_d = MathTex("d", color=PURPLE).scale(0.62).set_stroke(BG, width=5, background=True)

        def upd_lab(m, kind):
            xm, ym, xh, yh = mh()
            if kind == "M":
                m.move_to(P(xm, ym) + nrm() * 0.30)
                m.set_opacity(vis.get_value() * (1 - lock.get_value()))
            elif kind == "M0":
                m.move_to(P(xm, ym) + nrm() * 0.34)
                m.set_opacity(lock.get_value())
            elif kind == "H0":
                m.move_to(P(xh, yh) - nrm() * 0.30 + LEFT * 0.08)
                m.set_opacity(lock.get_value())
            else:
                m.move_to((P(xm, ym) + P(xh, yh)) / 2 + RIGHT * 0.22)
                m.set_opacity(lock.get_value())

        for m, k in ((lab_M, "M"), (lab_M0, "M0"), (lab_H0, "H0"), (lab_d, "d")):
            m.add_updater(lambda mm, kk=k: upd_lab(mm, kk))
        mover = VGroup(dot_M, dot_H, seg_MH, ang_H, lab_M, lab_M0, lab_H0, lab_d)

        c1 = row(T("Khoảng cách"), M_(r"d(M, AB) = \dfrac{|9x + 20f(x)|}{\sqrt{9^2 + 20^2}}", PURPLE))
        c2 = row(M_(r"= \dfrac{25}{32\sqrt{481}}\left|x^3 - 16x\right| \quad (x \in [-4; 4])"))
        c3 = row(T("Xét"), M_(r"u = x^3 - 16x"), T("có"), M_(r"u' = 0 \Leftrightarrow x = \pm\dfrac{4}{\sqrt{3}}"))
        c4 = row(T("Vậy"), M_(r"d = \dfrac{25}{32\sqrt{481}}\cdot\dfrac{128}{3\sqrt{3}} = \dfrac{100}{3\sqrt{1443}} \approx 0{,}88\text{ m}", PURPLE))
        step_3 = make_step_label("Bước 3 · Khoảng cách lớn nhất")
        g33 = layout_left_column([c1, c2, c3, c4], top_y=-1.08, buff=0.3)
        c2.shift(RIGHT * INDENT)
        self.assert_layout_safe(g33, "vung3", "buoc3")

        self.add(mover)
        self.speak("s3_9", FadeOut(g32), FadeOut(tan_A), FadeOut(step_2), FadeIn(step_3), FadeIn(c1),
                   Succession(vis.animate.set_value(1.0), t_m.animate.set_value(-1.2)), pause=0.38)
        self.speak("s3_10", FadeIn(c2),
                   Succession(t_m.animate.set_value(-3.6), t_m.animate.set_value(-0.7),
                              t_m.animate.set_value(-2.2)), pause=0.38)
        tan_M0 = DashedLine(P(X0 - 1.5, f_c(X0) + 0.45 * 1.5), P(X0 + 1.6, f_c(X0) - 0.45 * 1.6),
                            color=TEAL, stroke_width=2.4)
        self.speak("s3_11", t_m.animate.set_value(X0), Create(tan_M0), lock.animate.set_value(1.0),
                   FadeIn(c3), pause=0.38)
        self.speak("s3_12", pulse(seg_MH), FadeIn(c4), pause=0.85)
        self.mark_qa("hoi3_buoc3")

        # ================= HỒI 4 =================
        d1 = row(T("Lập (E), tìm"), M_("A, B"), T("và hệ số góc"), M_(r"k_A = \frac{4}{5}"))
        d2 = row(T("Tách nhân tử hàm hiệu, suy ra"), M_(r"m = \frac{5}{128}"))
        d3 = row(T("Khảo sát"), M_(r"|x^3 - 16x|"), T("được"), M_(r"d \approx 0{,}88\text{ m}", PURPLE))
        step_4 = make_step_label("Tóm tắt")
        g4 = layout_left_column([d1, d2, d3])
        self.assert_layout_safe(g4, "vung3", "hoi4")
        self.speak("s4_1", FadeOut(pin), FadeOut(g33), FadeOut(step_3), FadeIn(step_4), FadeIn(d1), pause=0.38)
        self.speak("s4_2", FadeIn(d2), pause=0.38)
        self.speak("s4_3", FadeIn(d3), pause=0.85)
        self.mark_qa("hoi4_tom_tat")

        # ================= HỒI 5 =================
        ans_row = row(T("Đáp số:", ANS_BORDER), M_(r"d \approx 0{,}88\text{ m}"))
        step_5 = make_step_label("Kết quả")
        ans = make_box(ans_row, fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -3.0, 0])
        cta2 = row(T("Lưu lại để ôn thi THPT nhé.", TEXT_SUB)).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s5_1", FadeOut(g4), FadeOut(step_4), FadeIn(step_5), pulse(seg_MH), FadeIn(ans), FadeIn(cta2), pause=0.85)
        self.mark_qa("hoi5_ket_thuc")
