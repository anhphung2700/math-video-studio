from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # Hồi 1 - Hook + toàn văn đề
    ("s1_1", "Thấy mũ bốn đừng hoảng, gom ba bình phương về một điểm là bài toán lộ ngay."),
    ("s1_2", "Trong không gian Oxyz, cho bốn điểm A, Bê, Xê, Đê với tọa độ như trên màn hình."),
    ("s1_3", "Tìm tọa độ điểm Mờ để em a bình phương cộng em bê bình phương cộng em xê bình phương, "
             "trừ em đê mũ bốn, đạt giá trị lớn nhất."),
    # Hồi 2 - Dựng hình
    ("s2_1", "Dựng bốn điểm trong hệ trục. Cả bốn điểm đều có tung độ bằng bốn, "
             "nên chúng nằm chung mặt phẳng y bằng bốn."),
    ("s2_2", "Đặt Pê là biểu thức cần xét. Ba bình phương kéo Mờ ra xa, còn mũ bốn kéo Mờ về gần Đê."),
    ("s2_3", "Vậy câu hỏi là: Mờ ở đâu thì Pê lớn nhất."),
    # Bước 1
    ("s3_1", "Bước một, gom ba bình phương về điểm Đê. Ta tính ba vectơ Đê A, Đê Bê và Đê Xê."),
    ("s3_2", "Cộng ba vectơ này được vectơ vê bằng không, không, âm hai, hướng thẳng xuống."),
    ("s3_3", "Viết em a bằng vectơ Đê A trừ vectơ Đê Mờ, rồi bình phương hai vế."),
    ("s3_4", "Cộng ba đẳng thức, với tổng bình phương độ dài bằng mười bốn, ta được biểu thức gọn theo Mờ Đê."),
    # Bước 2
    ("s3_5", "Bước hai, đánh giá tích vô hướng. Độ dài vectơ vê bằng hai, "
             "nên số hạng chứa tích vô hướng không vượt quá bốn lần Mờ Đê."),
    ("s3_6", "Đặt ích bằng Mờ Đê, biểu thức Pê không vượt quá ép của ích, một hàm bậc bốn một biến."),
    ("s3_7", "Dấu bằng xảy ra khi vectơ Đê Mờ cùng hướng với vectơ ngược của vê, "
             "tức Mờ nằm trên tia thẳng đứng đi lên từ Đê."),
    # Bước 3
    ("s3_8", "Bước ba, khảo sát hàm ép. Đạo hàm bằng âm hai nhân với hai ích mũ ba trừ ba ích trừ hai."),
    ("s3_9", "Xét gờ của ích bằng hai ích mũ ba trừ ba ích trừ hai. "
             "Trên đoạn từ không đến một phần căn hai, gờ giảm từ âm hai nên luôn âm."),
    ("s3_10", "Sau đó gờ tăng ra dương vô cùng, nên có đúng một nghiệm dương ích không."),
    ("s3_11", "Vậy ép đồng biến rồi nghịch biến, và đạt lớn nhất tại ích không."),
    # Bước 4
    ("s3_12", "Bước bốn, tìm chính xác ích không. Chia hai vế cho hai, được ích mũ ba trừ ba phần hai ích trừ một bằng không."),
    ("s3_13", "Đặt ích bằng a cộng bê, với a nhân bê bằng một phần hai. Khi đó ích mũ ba bằng a mũ ba cộng bê mũ ba "
              "cộng ba phần hai ích."),
    ("s3_14", "Suy ra a mũ ba cộng bê mũ ba bằng một, và tích của chúng bằng một phần tám."),
    ("s3_15", "Giải phương trình bậc hai, ta được ích không là tổng hai căn bậc ba, xấp xỉ một phẩy bốn bảy sáu."),
    # Bước 5
    ("s3_16", "Bước năm, Mờ nằm trên tia thẳng đứng từ Đê, cách Đê đúng ích không."),
    ("s3_17", "Vậy Mờ có hoành độ hai, tung độ bốn, cao độ một cộng ích không, xấp xỉ hai phẩy bốn bảy sáu."),
    ("s3_18", "Khi đó giá trị lớn nhất của Pê xấp xỉ hai mươi mốt phẩy sáu chín."),
    # Hồi 5 - Tổng kết
    ("s4_1", "Tổng kết khung tư duy. Gặp tổng bình phương khoảng cách, hãy gom về một điểm mốc bằng vectơ."),
    ("s4_2", "Phần tích vô hướng còn lại bị chặn bởi tích hai độ dài, điều đó quyết định hướng của điểm Mờ."),
    ("s4_3", "Cuối cùng chỉ còn hàm một biến theo khoảng cách, khảo sát là xong."),
    # Hồi 6 - Đáp án + CTA
    ("s5_1", "Đáp án: Mờ có tọa độ hai, bốn, một cộng ích không, xấp xỉ hai phẩy bốn tám."),
    ("s5_2", "Nếu thấy cách gom vectơ này hữu ích, hãy theo dõi kênh Ga Toán Học để xem thêm mẹo Oxyz nhé."),
]

INK = TEXT_MAIN
TEXT_SZ = 28
X0 = float(np.cbrt((2 + np.sqrt(2)) / 4) + np.cbrt((2 - np.sqrt(2)) / 4))

# ---------------- Toạ độ thực R^3 + kiểm tra hình học ----------------
A3 = np.array([3.0, 4.0, -1.0])
B3 = np.array([1.0, 4.0, -1.0])
C3 = np.array([2.0, 4.0, 3.0])
D3 = np.array([2.0, 4.0, 1.0])
I3 = (A3 + B3) / 2
V3 = (A3 - D3) + (B3 - D3) + (C3 - D3)
M3 = D3 + np.array([0.0, 0.0, X0])

assert np.allclose(V3, [0, 0, -2])
assert np.allclose(I3 - D3, V3)                     # v = DI, I là trung điểm AB
assert abs(2 * X0 ** 3 - 3 * X0 - 2) < 1e-9
assert abs(np.sum((A3 - D3) ** 2) + np.sum((B3 - D3) ** 2) + np.sum((C3 - D3) ** 2) - 14) < 1e-9


def P_of(m):
    m = np.asarray(m, dtype=float)
    return sum(np.sum((m - q) ** 2) for q in (A3, B3, C3)) - np.sum((m - D3) ** 2) ** 2


P_MAX = P_of(M3)
assert abs(P_MAX - (1.5 * X0 ** 2 + 3 * X0 + 14)) < 1e-9
rng = np.random.default_rng(0)
for _ in range(2000):   # kiểm tra M3 đúng là cực đại toàn cục
    assert P_of(M3 + rng.normal(scale=1.2, size=3)) <= P_MAX + 1e-9


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts), text_size=TEXT_SZ)


def build_camera():
    cam = OrthoCamera3D(origin=(0, 0, 0), scale=1.06, azim=-50 * DEGREES, elev=18 * DEGREES)
    probe = [(0, 0, 0), (4.0, 0, 0), (0, 5.6, 0), (0, 0, 4.6), (0, 0, -1.4),
             tuple(A3), tuple(B3), tuple(C3), (2, 4, 4.3)]
    sp = cam.pts(probe)
    cx = (sp[:, 0].min() + sp[:, 0].max()) / 2
    cy = (sp[:, 1].min() + sp[:, 1].max()) / 2
    target = np.array([0.15, (Z2_STAGE[0] + Z2_STAGE[1]) / 2 - 0.05, 0.0])
    return OrthoCamera3D(origin=target - np.array([cx, cy, 0.0]), scale=1.06,
                         azim=-50 * DEGREES, elev=18 * DEGREES)


class OxyzCucDaiMd4Scene(StudioMathScene):
    def construct(self):
        cam = build_camera()
        pp = lambda v: cam.p(*v)

        # kiểm tra các đỉnh ảnh không trùng nhau
        named = {"A": A3, "B": B3, "C": C3, "D": D3, "I": I3, "M": M3, "O": np.zeros(3)}
        ks = list(named)
        for i, a in enumerate(ks):
            for b in ks[i + 1:]:
                assert np.linalg.norm(pp(named[a]) - pp(named[b])) > 0.15, (a, b)

        title = make_title(r"Cực đại có $MD^4$")
        step = make_step_label("Đề bài")

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        # ================= HỒI 1: HOOK + TOÀN VĂN ĐỀ =================
        sz, pt = 30, 0.62
        p1 = make_paragraph([("b", "Câu 2."), T("Trong không gian với hệ tọa độ"), M_("Oxyz,"),
                             T("cho"), M_("4"), T("điểm"), M_("A(3;4;-1),"), M_("B(1;4;-1),"),
                             M_("C(2;4;3),"), M_("D(2;4;1).")], text_size=sz, pitch=pt)
        p2 = make_paragraph([T("Tìm tọa độ điểm"), M_("M"), T("để"), M_("MA^2 + MB^2 + MC^2 - MD^4"),
                             T("đạt giá trị lớn nhất.")], text_size=sz, pitch=pt)
        top = Z2_STAGE[1] - 0.6
        for para in (p1, p2):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - 0.5
        page = VGroup(p1, p2)
        self.assert_layout_safe(page, "vung2_3", "de_bai")

        def focus(keep):
            return AnimationGroup(*[q.animate.set_opacity(1.0 if q is keep else 0.28) for q in page])

        self.add(step)
        self.speak("s1_1", smooth_write(title), pause=0.32)
        self.speak("s1_2", smooth_write(page, lag_ratio=0.04), pause=0.32, max_anim=3.2)
        self.speak("s1_3", focus(p2), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: DỰNG HÌNH =================
        def axis(end, name, dir_lab):
            o, e = pp((0, 0, 0)), pp(end)
            ar = Arrow(o, e, buff=0, color=TEXT_SUB, stroke_width=2.4, tip_length=0.18,
                       max_tip_length_to_length_ratio=0.1)
            lab = MathTex(name, font_size=30, color=TEXT_SUB).next_to(e, dir_lab, buff=0.1)
            return VGroup(ar, lab)

        ax_x = axis((4.0, 0, 0), "x", DOWN)
        ax_y = axis((0, 4.0, 0), "y", DOWN)
        ax_z = axis((0, 0, 4.6), "z", LEFT)
        z_neg = DashedLine(pp((0, 0, 0)), pp((0, 0, -1.4)), color=TEXT_SUB, stroke_width=1.6,
                           stroke_opacity=0.7, dash_length=0.1)
        lab_O = MathTex("O", font_size=30, color=TEXT_SUB).next_to(pp((0, 0, 0)), LEFT, buff=0.12)
        axes_g = VGroup(z_neg, ax_x, ax_y, ax_z, lab_O)

        plane_pts = [(0.4, 4, -1.6), (3.6, 4, -1.6), (3.6, 4, 4.0), (0.4, 4, 4.0)]
        plane = cam.face(plane_pts, color=PURPLE_FILL, opacity=0.28)
        plane.set_stroke(PURPLE, width=1.2, opacity=0.5)
        plane_lab = MathTex("y = 4", font_size=28, color=PURPLE).move_to(pp((3.45, 4, 3.6)) + LEFT * 0.38)

        # đường gióng D -> mặt Oxy -> 2 trục để thấy rõ vị trí trong không gian
        gio_D = coord_projections_3d(cam, D3, color=TEXT_SUB)

        dA = labeled_dot(pp(A3), "A", RIGHT, INK, buff=0.14, font_size=32)
        dB = labeled_dot(pp(B3), "B", LEFT, INK, buff=0.14, font_size=32)
        dC = labeled_dot(pp(C3), "C", LEFT, INK, buff=0.14, font_size=32)
        dD = labeled_dot(pp(D3), "D", LEFT, INK, buff=0.14, font_size=32)
        seg_AB = Line(pp(A3), pp(B3), color=TEXT_SUB, stroke_width=1.6, stroke_opacity=0.6)
        pts_g = VGroup(seg_AB, dA, dB, dC, dD)

        r1 = row(T("Bốn điểm"), M_("A, B, C, D"), T("cùng nằm trên mặt phẳng"), M_("y = 4.", PURPLE))
        r2 = row(T("Đặt"), M_("P = MA^2 + MB^2 + MC^2 - MD^4."))
        g2 = layout_left_column([r1, r2], top_y=-1.18)
        self.assert_layout_safe(g2, "vung3", "hoi2_tom_tat")
        q_box = make_box(row(T("Tìm"), M_("M"), T("để"), M_("P"), T("đạt giá trị lớn nhất.")),
                         border_color=TEAL)
        q_box.move_to([0, -3.7, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak("s2_1", FadeOut(page, shift=UP * 0.3), new_step("Tóm tắt · Dựng hình"),
                   LaggedStart(Create(axes_g), FadeIn(plane), Create(gio_D), FadeIn(pts_g),
                               FadeIn(plane_lab), lag_ratio=0.3),
                   smooth_reveal(r1), pause=0.32, max_anim=2.4)
        self.speak("s2_2", smooth_write(r2), pulse(dD), pause=0.32)
        self.speak("s2_3", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_dung_hinh")

        # ================= BƯỚC 1: GOM VỀ D =================
        def vec(a3, b3, color, width=4.0):
            return Arrow(pp(a3), pp(b3), buff=0.06, color=color, stroke_width=width, tip_length=0.18,
                         max_tip_length_to_length_ratio=0.25)

        vDA, vDB, vDC = vec(D3, A3, BLUE), vec(D3, B3, BLUE), vec(D3, C3, BLUE)
        vV = vec(D3, I3, PINK, 5.0)
        lab_v = MathTex(r"\vec{v}", font_size=32, color=PINK)
        lab_v.move_to(pp((D3 + I3) / 2) + RIGHT * 0.3)
        lab_v.set_stroke(BG, width=5, background=True)

        b1 = row(T("Ta có"), M_(r"\vec{DA} = (1;0;-2),\; \vec{DB} = (-1;0;-2),\; \vec{DC} = (0;0;2)", BLUE))
        b2 = row(T("nên"), M_(r"\vec{v} = \vec{DA} + \vec{DB} + \vec{DC} = (0;0;-2).", PINK))
        b3 = row(M_(r"MA^2 = \big(\vec{DA} - \vec{DM}\big)^2 = DA^2 - 2\,\vec{DA}\cdot\vec{DM} + MD^2."))
        b4 = row(T("Cộng lại, với"), M_(r"DA^2 + DB^2 + DC^2 = 5 + 5 + 4 = 14"), T("được"))
        b5 = row(M_(r"MA^2 + MB^2 + MC^2 = 3MD^2 - 2\,\vec{v}\cdot\vec{DM} + 14."))
        g31 = layout_left_column([b1, b2, b3, b4, b5], top_y=-1.12, buff=0.30)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak("s3_1", FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08),
                   new_step("Bước 1 · Gom về điểm D"), FadeOut(gio_D),
                   GrowArrow(vDA), GrowArrow(vDB), GrowArrow(vDC), smooth_reveal(b1), pause=0.32)
        self.speak("s3_2", GrowArrow(vV), FadeIn(lab_v), smooth_write(b2), pause=0.32)
        self.speak("s3_3", smooth_write(b3), pause=0.32)
        self.speak("s3_4", smooth_reveal(b4), smooth_write(b5), pause=0.72)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: ĐÁNH GIÁ TÍCH VÔ HƯỚNG =================
        ray = DashedLine(pp(D3), pp((2, 4, 4.35)), color=ORANGE, stroke_width=2.4, dash_length=0.12)
        xt = ValueTracker(0.9)

        def m_pos():
            return pp(D3 + np.array([0, 0, xt.get_value()]))

        seg_DM = always_redraw(lambda: Line(pp(D3), m_pos(), color=ORANGE, stroke_width=4.6))
        dot_M = always_redraw(lambda: Dot(m_pos(), radius=0.08, color=ORANGE))
        lab_M = MathTex("M", font_size=32, color=ORANGE).set_stroke(BG, width=5, background=True)
        lab_M.add_updater(lambda m: m.move_to(m_pos() + RIGHT * 0.36))
        mover = VGroup(seg_DM, dot_M, lab_M)

        c1 = row(T("Vì"), M_(r"|\vec{v}| = 2"), T("nên"),
                 M_(r"-2\,\vec{v}\cdot\vec{DM} \le 2\,|\vec{v}|\cdot MD = 4MD."))
        c2 = row(T("Đặt"), M_(r"x = MD \ge 0", ORANGE), T("ta được"))
        c3 = row(M_(r"P \le f(x) = -x^4 + 3x^2 + 4x + 14."))
        c4 = row(T("Dấu bằng khi"), M_(r"\vec{DM}"), T("cùng hướng"), M_(r"-\vec{v} = (0;0;2),"))
        c5 = row(T("tức"), M_("M"), T("nằm trên tia thẳng đứng đi lên từ"), M_("D.", ORANGE))
        g32 = layout_left_column([c1, c2, c3, c4, c5], top_y=-1.12, buff=0.30)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        self.speak("s3_5", FadeOut(g31, shift=UP * 0.08), new_step("Bước 2 · Đánh giá tích vô hướng"),
                   FadeOut(vDA), FadeOut(vDB), FadeOut(vDC), smooth_write(c1), pause=0.32)
        self.add(mover)
        self.speak("s3_6", FadeIn(mover), smooth_reveal(c2), smooth_write(c3), pause=0.32)
        self.speak("s3_7", Create(ray), smooth_reveal(c4), smooth_reveal(c5),
                   Succession(xt.animate.set_value(2.6), xt.animate.set_value(0.6)), pause=0.72)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: KHẢO SÁT f(x) =================
        d1 = row(M_(r"f'(x) = -4x^3 + 6x + 4 = -2\,(2x^3 - 3x - 2)."))
        d2 = row(T("Xét"), M_(r"g(x) = 2x^3 - 3x - 2"), T("có"), M_(r"g'(x) = 6x^2 - 3."))
        d3 = row(T("Trên"), M_(r"\Big[0; \tfrac{1}{\sqrt{2}}\Big]"), T("hàm"), M_("g"),
                 T("giảm từ"), M_("-2."))
        d4 = row(T("Sau đó"), M_("g"), T("tăng tới"), M_(r"+\infty"), T("nên"),
                 M_(r"g(x_0) = 0,\; x_0 > 0.", ORANGE))
        d5 = row(T("Vậy"), M_("f"), T("đạt lớn nhất tại"), M_("x_0.", ORANGE))
        g33 = layout_left_column([d1, d2, d3, d4, d5], top_y=-1.12, buff=0.30)
        self.assert_layout_safe(g33, "vung3", "buoc3")

        self.speak("s3_8", FadeOut(g32, shift=UP * 0.08), new_step("Bước 3 · Khảo sát hàm f"),
                   smooth_write(d1), pause=0.32)
        self.speak("s3_9", smooth_reveal(d2), smooth_reveal(d3), pause=0.32)
        self.speak("s3_10", smooth_reveal(d4), xt.animate.set_value(X0), pause=0.32)
        self.speak("s3_11", smooth_reveal(d5), pulse(dot_M), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: GIẢI PHƯƠNG TRÌNH BẬC BA =================
        e1 = row(T("Chia hai vế cho"), M_("2{:}"), M_(r"x^3 - \tfrac{3}{2}x - 1 = 0."))
        e2 = row(T("Đặt"), M_("x = a + b"), T("với"), M_(r"ab = \tfrac{1}{2}"), T("thì"),
                 M_(r"x^3 = a^3 + b^3 + \tfrac{3}{2}x,"))
        e3 = row(T("nên"), M_("a^3 + b^3 = 1"), T("và"), M_(r"a^3 b^3 = \tfrac{1}{8}."))
        e4 = row(T("Do đó"), M_("a^3, b^3"), T("là nghiệm của"), M_(r"t^2 - t + \tfrac{1}{8} = 0,"))
        e5 = row(M_(r"x_0 = \sqrt[3]{\tfrac{2 + \sqrt{2}}{4}} + \sqrt[3]{\tfrac{2 - \sqrt{2}}{4}} \approx 1{,}476.",
                    ORANGE))
        g34 = layout_left_column([e1, e2, e3, e4, e5], top_y=-1.12, buff=0.28)
        self.assert_layout_safe(g34, "vung3", "buoc4")

        self.speak("s3_12", FadeOut(g33, shift=UP * 0.08), new_step("Bước 4 · Nghiệm chính xác"),
                   smooth_write(e1), pause=0.32)
        self.speak("s3_13", smooth_write(e2), pause=0.32)
        self.speak("s3_14", smooth_write(e3), pause=0.32)
        self.speak("s3_15", smooth_reveal(e4), smooth_write(e5), pause=0.72)
        self.mark_qa("hoi3_buoc4")

        # ================= BƯỚC 5: TOẠ ĐỘ M =================
        gio_M = coord_projections_3d(cam, M3, color=ORANGE)
        f1 = row(T("Ta có"), M_("M"), T("trên tia đứng từ"), M_("D(2;4;1)"), T("và"), M_("MD = x_0,"))
        f2 = row(T("nên"), M_(r"M\big(2;\, 4;\, 1 + x_0\big) \approx (2;\, 4;\, 2{,}476).", ORANGE))
        f3 = row(T("Khi đó"), M_(r"P_{\max} = \tfrac{3}{2}x_0^2 + 3x_0 + 14 \approx 21{,}69."))
        g35 = layout_left_column([f1, f2, f3], top_y=-1.18, buff=0.34)
        self.assert_layout_safe(g35, "vung3", "buoc5")

        self.speak("s3_16", FadeOut(g34, shift=UP * 0.08), new_step("Bước 5 · Tọa độ điểm M"),
                   FadeOut(vV), FadeOut(lab_v), smooth_reveal(f1), pause=0.32)
        self.speak("s3_17", Create(gio_M), smooth_write(f2), pause=0.32)
        self.speak("s3_18", smooth_reveal(f3), pause=0.72)
        self.mark_qa("hoi3_buoc5")

        # ================= HỒI 5: TỔNG KẾT =================
        h1 = row(T("Gom tổng bình phương khoảng cách về một điểm."))
        h2 = row(T("Chặn tích vô hướng để xác định hướng của"), M_("M."))
        h3 = row(T("Còn lại hàm một biến"), M_("x = MD,"), T("khảo sát là xong."))
        g4 = layout_left_column([h1, h2, h3], top_y=-1.18, buff=0.40)
        self.assert_layout_safe(g4, "vung3", "tong_ket")

        self.speak("s4_1", FadeOut(g35, shift=UP * 0.08), new_step("Tổng kết"), smooth_reveal(h1), pause=0.32)
        self.speak("s4_2", smooth_reveal(h2), pause=0.32)
        self.speak("s4_3", smooth_reveal(h3), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: ĐÁP ÁN + CTA =================
        ans_content = VGroup(
            row(T("Đáp số", ANS_BORDER), M_(r"M\Big(2;\, 4;\, 1 + \sqrt[3]{\tfrac{2 + \sqrt{2}}{4}} "
                                             r"+ \sqrt[3]{\tfrac{2 - \sqrt{2}}{4}}\Big)")),
            row(M_(r"\approx (2;\, 4;\, 2{,}48).")),
        ).arrange(DOWN, buff=0.22)
        ans = make_box(ans_content, border_color=ANS_BORDER, fill_color=ANS_BG)
        ans.move_to([0, -3.1, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        cta = row(T("Theo dõi kênh Ga Toán Học nhé.", TEXT_SUB))
        cta.move_to([0, -6.75, 0])
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak("s5_1", FadeOut(g4, shift=UP * 0.08), new_step("Đáp án"), smooth_reveal(ans),
                   pulse(dot_M), pause=0.32)
        self.speak("s5_2", smooth_reveal(cta), pause=0.72)
        self.mark_qa("hoi6_dap_an")
