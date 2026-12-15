from manim import *
from studio_core import *
import numpy as np

# Giọng đọc dùng cấu hình chuẩn của studio_core/tts_ffmpeg.py:
# VOICE = vi-VN-NamMinhNeural, RATE = +3%, PITCH = -2Hz (pause 0.25 thường / 0.60 chuyển bước).

SEGMENTS = [
    # ---- Hồi 1
    ("s01_hook1", "Một khung gỗ tứ giác co giãn linh hoạt, làm sao cắt được mặt đồng hồ tròn lớn nhất?"),
    ("s01_hook2", "Cùng tìm diện tích phần gỗ thừa còn lại bằng cách hiểu đúng bản chất hình học."),
    # ---- Hồi 2
    ("s02_ab_cd", "Đề cho tứ giác A B C D có hai cạnh đối A B bằng tám mươi và C D bằng bốn lăm xen-ti-met."),
    ("s02_bc_da", "Hai cạnh đối còn lại là B C bằng một trăm và D A bằng hai mươi lăm xen-ti-met."),
    ("s02_pitot_hint", "Để ý ngay một con số rất đẹp, tổng hai cặp cạnh đối đều bằng một trăm hai lăm xen-ti-met."),
    ("s02_goal", "Ta cần tính phần gỗ thừa còn lại khi mặt đồng hồ hình tròn đạt diện tích lớn nhất."),
    # ---- Hồi 3
    ("s03_strategy_intro", "Trước khi tính, ta nhìn bản chất bài toán qua hai bước chiến lược rất rõ ràng."),
    ("s03_split_4tri", "Khi chia tứ giác thành bốn tam giác chung đỉnh I, bán kính r sẽ tỉ lệ thuận với diện tích tứ giác."),
    ("s03_flex_demo", "Vì vậy, muốn hình tròn to nhất, ta chỉ cần kéo khung sao cho diện tích tứ giác lớn nhất."),
    # ---- Hồi 4 - Bước 1
    ("s04_b1_title", "Bước một, ta liên hệ bán kính r với diện tích S của tấm gỗ."),
    ("s04_b1_semiperim", "Nửa chu vi tứ giác là p bằng tổng bốn cạnh chia hai, bằng một trăm hai mươi lăm xen-ti-met."),
    ("s04_b1_ineq", "Vì hình tròn nằm trong tứ giác, khoảng cách từ tâm I đến mỗi cạnh đều lớn hơn hoặc bằng r."),
    ("s04_b1_bound", "Cộng diện tích bốn tam giác chung đỉnh I, ta có S lớn hơn hoặc bằng p nhân r, suy ra r nhỏ hơn hoặc bằng S chia một trăm hai mươi lăm."),
    ("s04_b1_pitot_eq", "Do tổng hai cặp cạnh đối bằng nhau theo định lý Pi-tô, dấu bằng luôn đạt tại đường tròn nội tiếp, nên r lớn nhất khi S lớn nhất."),
    # ---- Hồi 4 - Bước 2a
    ("s04_b2a_intro", "Bước hai, ta tìm diện tích lớn nhất của tứ giác bằng cách kẻ đường chéo B D."),
    ("s04_b2a_area", "Đặt bốn cạnh lần lượt là a, b, c, d. Cộng diện tích hai tam giác, ta được hai S bằng a d sin A cộng b c sin C."),
    ("s04_b2a_cos1", "Mặt khác, áp dụng định lý cô-sin cho cạnh chung B D trong cả hai tam giác."),
    ("s04_b2a_cos2", "Chuyển vế và thay bốn độ dài cạnh, ta được a d cô-sin A trừ b c cô-sin C bằng âm hai nghìn năm trăm."),
    # ---- Hồi 4 - Bước 2b
    ("s04_b2b_sq", "Bây giờ, bình phương hai phương trình rồi cộng vế theo vế để gom hết sin và cô-sin."),
    ("s04_b2b_eq", "Vế phải xuất hiện trừ hai a b c d nhân cô-sin của tổng hai góc A cộng C."),
    ("s04_b2b_bound", "Vì cô-sin luôn lớn hơn hoặc bằng âm một, nên bốn S bình cộng hai nghìn năm trăm bình nhỏ hơn hoặc bằng a d cộng b c tất cả bình."),
    ("s04_b2b_cyclic", "Dấu bằng xảy ra khi góc A cộng góc C bằng một trăm tám mươi độ, tức tứ giác A B C D nội tiếp đường tròn."),
    # ---- Hồi 4 - Bước 2c
    ("s04_b2c_sub", "Thay số vào, ta có a d bằng hai nghìn, b c bằng bốn nghìn năm trăm, tổng bằng sáu nghìn năm trăm."),
    ("s04_b2c_diffsq", "Dùng hiệu hai bình phương, sáu nghìn năm trăm bình trừ hai nghìn năm trăm bình bằng bốn nghìn nhân chín nghìn, bằng ba mươi sáu triệu."),
    ("s04_b2c_res", "Chia bốn rồi lấy căn bậc hai, ta ra ngay diện tích lớn nhất S mắc bằng ba nghìn xen-ti-met vuông."),
    # ---- Hồi 4 - Bước 3
    ("s04_b3_rmax", "Bước ba, ta tính bán kính lớn nhất r mắc bằng ba nghìn chia một trăm hai mươi lăm, bằng hai mươi bốn xen-ti-met."),
    ("s04_b3_circle", "Diện tích mặt đồng hồ tròn là pi nhân hai mươi bốn bình, bằng năm trăm bảy mươi sáu pi."),
    ("s04_b3_trap", "Lưu ý tránh bẫy nhé, đề bài hỏi diện tích phần gỗ thừa màu cam còn lại, không phải diện tích đồng hồ."),
    ("s04_b3_final", "Lấy ba nghìn trừ năm trăm bảy mươi sáu pi, ta được xấp xỉ một nghìn một trăm chín mươi phẩy bốn bốn, làm tròn thành một nghìn một trăm chín mươi xen-ti-met vuông."),
    # ---- Hồi 5
    ("s05_sum1", "Tóm lại, gặp bài toán này bạn chỉ cần nhớ đúng ba bước."),
    ("s05_sum2", "Một, kiểm tra tổng cặp cạnh đối để có bán kính bằng diện tích chia nửa chu vi."),
    ("s05_sum3", "Hai, tứ giác đạt diện tích lớn nhất khi nội tiếp, bằng căn tích bốn cạnh; ba, lấy diện tích trừ hình tròn là ra phần thừa."),
    # ---- Hồi 6
    ("s06_answer", "Vậy diện tích phần gỗ thừa còn lại là một nghìn một trăm chín mươi xen-ti-met vuông."),
]

# --------------------------------------------------------------------------- #
# Động học tứ giác 4 thanh (NumPy thuần). theta = góc A.
# --------------------------------------------------------------------------- #
SCALE = 0.048                                   # 100 cm = 4.80 đơn vị Manim
ORIGIN_2D = np.array([-1.75, 1.15, 0.0])
THETA_OPT = np.arccos(-5.0 / 13.0)              # ~112.62 độ: tứ giác nội tiếp, S max


def to_scene(pt_cm):
    return ORIGIN_2D + np.array([pt_cm[0] * SCALE, pt_cm[1] * SCALE, 0.0])


def compute_quad_state(theta):
    a, b, c, d, p = 80.0, 100.0, 45.0, 25.0, 125.0
    A = np.array([0.0, 0.0])
    B = np.array([a, 0.0])
    D = np.array([d * np.cos(theta), d * np.sin(theta)])
    vec_DB = B - D
    d_BD = np.linalg.norm(vec_DB)
    u = vec_DB / d_BD
    v = np.array([-u[1], u[0]])
    x_proj = (d_BD ** 2 + c ** 2 - b ** 2) / (2.0 * d_BD)
    h = np.sqrt(max(0.0, c ** 2 - x_proj ** 2))
    C = D + x_proj * u + h * v
    S = 0.5 * a * D[1] + 0.5 * d_BD * h
    r = S / p
    I = np.array([r / np.tan(theta / 2.0), r])
    return {"A": to_scene(A), "B": to_scene(B), "C": to_scene(C), "D": to_scene(D),
            "I": to_scene(I), "r_scene": r * SCALE, "S": S, "r": r}


def foot(I, P, Q):
    """Hình chiếu vuông góc của I lên đường thẳng PQ."""
    I, P, Q = I[:2], P[:2], Q[:2]
    f = P + np.dot(I - P, Q - P) / np.dot(Q - P, Q - P) * (Q - P)
    return np.array([f[0], f[1], 0.0])


OPT = compute_quad_state(THETA_OPT)
O_CIRC = to_scene(np.array([40.0, 725.0 / 24.0]))
R_CIRC = np.sqrt(1447225.0) / 24.0 * SCALE      # ~2.406
SIDES = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")]


def smooth_path(nodes):
    """Đường đi theta mượt qua các nút (radian), alpha ∈ [0,1]."""
    n = len(nodes) - 1

    def f(alpha):
        k = min(int(alpha * n), n - 1)
        t = alpha * n - k
        t = t * t * (3 - 2 * t)
        return nodes[k] * (1 - t) + nodes[k + 1] * t
    return f


def T(s, c=TEXT_MAIN):
    return ("t", s, c)


def M_(s, c=TEXT_MAIN):
    return ("m", s, c)


def row(*parts, size=30, weight=NORMAL):
    return make_inline_row(list(parts), text_size=size, weight=weight)


class GoThuaDongHoTuGiacScene(StudioMathScene):
    def construct(self):
        th = ValueTracker(np.radians(102.0))
        cache = {}

        def st():
            v = round(float(th.get_value()), 9)
            if v not in cache:
                cache.clear()
                cache[v] = compute_quad_state(v)
            return cache[v]

        def z3(rows, top_y=-1.18, buff=0.27, name="z3"):
            g = layout_left_column(rows, top_y=top_y, buff=buff)
            for i, r in enumerate(rows):
                self.assert_layout_safe(r, "vung3", f"{name}_{i}")
            return g

        def side_line(P, Q, **kw):
            return Line(st()[P], st()[Q], **kw)

        # ============================ HÌNH (Vùng 2) ============================ #
        quad_fill = always_redraw(lambda: Polygon(
            st()["A"], st()["B"], st()["C"], st()["D"],
            fill_color=BLUE_FILL, fill_opacity=0.22, stroke_width=0).set_z_index(1))
        incircle = always_redraw(lambda: Circle(radius=st()["r_scene"], color=BLUE, stroke_width=3.2)
                                 .set_fill(BLUE_FILL, 0.38).move_to(st()["I"]).set_z_index(2))
        outline = always_redraw(lambda: Polygon(
            st()["A"], st()["B"], st()["C"], st()["D"],
            color=TEXT_MAIN, stroke_width=3.0, fill_opacity=0).set_z_index(4))
        dot_I = always_redraw(lambda: Dot(st()["I"], radius=0.065, color=PURPLE).set_z_index(8))

        lab_I = MathTex("I", font_size=32, color=PURPLE).set_z_index(8)

        def upd_I(m):
            m.move_to(st()["I"] + np.array([0.13, 0.30, 0.0]))
        lab_I.add_updater(upd_I)
        upd_I(lab_I)

        vdirs = {"A": (np.array([-0.7, -1.0, 0.0]), 0.26), "B": (np.array([0.7, -1.0, 0.0]), 0.26),
                 "C": (UP, 0.30), "D": (LEFT, 0.30)}
        vlabels = {}
        for k, (dr, bf) in vdirs.items():
            g = labeled_dot(OPT[k], k, direction=dr, color=TEXT_MAIN, buff=bf, font_size=34)
            g.set_z_index(9)
            g.dot.set_z_index(9)

            def upd(m, key=k):
                m.shift(st()[key] - m.dot.get_center())
            g.add_updater(upd)
            vlabels[k] = g
        verts = VGroup(*vlabels.values())

        figure = VGroup(quad_fill, incircle, outline, dot_I, lab_I, verts)

        # nhãn cạnh (nằm NGOÀI theo pháp tuyến ngoài, cách đủ xa theo kích thước nhãn)
        def edge_label(tex, color, P, Q, extra=0.0):
            lab = MathTex(tex, font_size=28, color=color).set_z_index(9)
            lab.set_stroke(BG, 5, background=True)

            def upd(m):
                s = st()
                p, q = s[P], s[Q]
                d = q - p
                n = np.array([d[1], -d[0], 0.0])
                n = n / np.linalg.norm(n)
                off = m.width / 2 * abs(n[0]) + m.height / 2 * abs(n[1]) + 0.14 + extra
                m.move_to((p + q) / 2 + n * off)
            lab.add_updater(upd)
            upd(lab)
            return lab

        lab_AB = edge_label(r"80\text{ cm}", BLUE, "A", "B")
        lab_BC = edge_label(r"100\text{ cm}", ORANGE, "B", "C")
        lab_CD = edge_label(r"45\text{ cm}", BLUE, "C", "D", extra=0.28)
        lab_DA = edge_label(r"25\text{ cm}", ORANGE, "D", "A")

        def colored_edge(P, Q, color):
            return always_redraw(lambda: Line(st()[P], st()[Q], color=color, stroke_width=5.2).set_z_index(5))

        e_AB = colored_edge("A", "B", BLUE)
        e_CD = colored_edge("C", "D", BLUE)
        e_BC = colored_edge("B", "C", ORANGE)
        e_DA = colored_edge("D", "A", ORANGE)

        # tia IA..ID, bán kính r vuông góc 4 cạnh và ký hiệu vuông góc (Hồi 3-4)
        rays = VGroup(*[always_redraw(lambda k=k: Line(st()["I"], st()[k], color=TEXT_SUB, stroke_width=2.0,
                                                       stroke_opacity=0.65).set_z_index(5))
                        for k in "ABCD"])
        radii = VGroup(*[always_redraw(lambda P=P, Q=Q: Line(
            st()["I"], foot(st()["I"], st()[P], st()[Q]), color=PURPLE, stroke_width=3.0).set_z_index(6))
            for P, Q in SIDES])
        rights = VGroup(*[always_redraw(lambda P=P, Q=Q: studio_right_angle(
            Line(st()["I"], foot(st()["I"], st()[P], st()[Q])), Line(st()[P], st()[Q]),
            length=0.17, color=TEXT_SUB).set_z_index(7))
            for P, Q in SIDES])
        split_group = VGroup(rays, radii, rights)

        t_AB = foot(OPT["I"], OPT["A"], OPT["B"])
        lab_r_small = MathTex("r", font_size=34, color=PURPLE).set_z_index(9)
        lab_r_small.move_to(t_AB + np.array([0.2, 0.5, 0.0]))

        # nhãn động r, S (Hồi 3)
        dyn_r_pre = MathTex("r=", font_size=32, color=PURPLE)
        dyn_S_pre = MathTex("S=", font_size=32, color=PURPLE)
        dyn_r_num = DecimalNumber(OPT["r"], num_decimal_places=1, font_size=32, color=PURPLE)
        dyn_S_num = DecimalNumber(OPT["S"], num_decimal_places=0, font_size=32, color=PURPLE)
        dyn_r_unit = MathTex(r"\text{cm}", font_size=32, color=PURPLE)
        dyn_S_unit = MathTex(r"\text{cm}^2", font_size=32, color=PURPLE)
        dyn_r_pre.move_to([1.55, 4.72, 0])
        dyn_S_pre.move_to([1.55, 4.10, 0])
        dyn_r_pre.align_to([1.45, 0, 0], LEFT)
        dyn_S_pre.align_to([1.45, 0, 0], LEFT)

        def make_dyn(pre, num, unit, key):
            def u_num(m):
                m.set_value(st()[key])
                m.next_to(pre, RIGHT, buff=0.1)
                m.align_to(pre, DOWN)

            def u_unit(m):
                m.next_to(num, RIGHT, buff=0.1)
                m.align_to(pre, DOWN)
            num.add_updater(u_num)
            unit.add_updater(u_unit)
            u_num(num)
            u_unit(unit)
        make_dyn(dyn_r_pre, dyn_r_num, dyn_r_unit, "r")
        make_dyn(dyn_S_pre, dyn_S_num, dyn_S_unit, "S")
        dyn = VGroup(dyn_r_pre, dyn_r_num, dyn_r_unit, dyn_S_pre, dyn_S_num, dyn_S_unit).set_z_index(9)

        # tiêu đề, dải tóm tắt
        title = make_title("CẮT MẶT ĐỒNG HỒ", "LỚN NHẤT TỪ TỨ GIÁC")
        strip = make_strip_summary([
            M_(r"AB=80,\,BC=100,\,CD=45,\,DA=25"), T("(cm)", TEXT_SUB), T("|", TEXT_SUB),
            M_("p=125", PURPLE), T("|", TEXT_SUB), T("Tìm"), M_(r"S_{\text{th}}", ORANGE),
            T("khi"), M_(r"S_{\text{tr}}", BLUE), T("max")])

        # ================================ HỒI 1 ================================ #
        self.add(title)
        self.play(FadeIn(figure), run_time=0.8)
        q_box = make_box(VGroup(row(T("Diện tích phần gỗ thừa")),
                                row(T("khi mặt đồng hồ lớn nhất?"))).arrange(DOWN, buff=0.16), border_color=TEAL)
        q_box.move_to([0, -2.9, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        cta1 = row(T("GA TOÁN HỌC - pca  •  Hiểu bản chất trong 2 phút", TEXT_SUB), size=24)
        cta1.scale_to_fit_width(min(cta1.width, 7.4)).move_to([0, -6.9, 0])
        self.assert_layout_safe(cta1, "vung4", "cta1")
        p1 = smooth_path([np.radians(102.0), np.radians(134.0), THETA_OPT])
        self.speak("s01_hook1",
                   UpdateFromAlphaFunc(th, lambda m, a: m.set_value(p1(a)), rate_func=linear),
                   FadeIn(q_box), FadeIn(cta1), max_anim=6.0)
        th.set_value(THETA_OPT)
        self.speak("s01_hook2", pulse(incircle), pulse(outline), pause=0.60)
        self.mark_qa("h1_intro")

        # ================================ HỒI 2 ================================ #
        r1 = row(T("Cặp cạnh đối 1:"), M_(r"AB = 80\text{ cm},\; CD = 45\text{ cm}", BLUE))
        r2 = row(T("Cặp cạnh đối 2:"), M_(r"BC = 100\text{ cm},\; DA = 25\text{ cm}", ORANGE))
        r3 = row(T("Nhận xét:"), M_("AB+CD", BLUE), M_("="), M_("BC+DA", ORANGE), M_("="),
                 M_(r"125\text{ cm}", PURPLE))
        g2 = z3([r1, r2, r3], name="h2")
        goal = make_box(VGroup(row(T("Yêu cầu: Tính"), M_(r"S_{\text{th}}", ORANGE), T("(phần gỗ thừa)")),
                               row(T("khi"), M_(r"S_{\text{tr}}", BLUE), T("(mặt đồng hồ) lớn nhất"))
                               ).arrange(DOWN, buff=0.16), border_color=TEAL)
        goal.move_to([0, r3.get_bottom()[1] - 0.2 - goal.height / 2 - 0.1, 0])
        self.assert_layout_safe(goal, "vung3", "goal")

        self.speak("s02_ab_cd", FadeOut(q_box), FadeOut(cta1), FadeIn(r1),
                   FadeIn(e_AB), FadeIn(e_CD), FadeIn(lab_AB), FadeIn(lab_CD),
                   flash_edge(Line(OPT["A"], OPT["B"], stroke_width=8), BLUE),
                   flash_edge(Line(OPT["C"], OPT["D"], stroke_width=8), BLUE))
        self.speak("s02_bc_da", FadeIn(r2), FadeIn(e_BC), FadeIn(e_DA), FadeIn(lab_BC), FadeIn(lab_DA),
                   flash_edge(Line(OPT["B"], OPT["C"], stroke_width=8), ORANGE),
                   flash_edge(Line(OPT["D"], OPT["A"], stroke_width=8), ORANGE))
        self.speak("s02_pitot_hint", FadeIn(r3),
                   Succession(
                       AnimationGroup(flash_edge(Line(OPT["A"], OPT["B"], stroke_width=8), BLUE),
                                      flash_edge(Line(OPT["C"], OPT["D"], stroke_width=8), BLUE)),
                       AnimationGroup(flash_edge(Line(OPT["B"], OPT["C"], stroke_width=8), ORANGE),
                                      flash_edge(Line(OPT["D"], OPT["A"], stroke_width=8), ORANGE))))
        self.speak("s02_goal", FadeIn(goal), pause=0.60)
        self.mark_qa("h2_data")

        # ================================ HỒI 3 ================================ #
        s_lab = row(T("Chiến lược giải:", TEAL), weight=BOLD)
        s_1 = row(T("1. Chứng minh"), M_(r"r_{\max} \iff S_{ABCD}"), T("lớn nhất"))
        s_2 = row(T("2. Kẻ đường chéo"), M_("BD", PURPLE), T("để tìm"), M_(r"S_{\max}", PURPLE))
        g3 = z3([s_lab, s_1, s_2], name="h3")
        self.assert_layout_safe(strip, "vung2", "strip")
        self.speak("s03_strategy_intro", FadeOut(g2), FadeOut(goal), FadeIn(strip),
                   FadeIn(s_lab), FadeIn(s_1))
        self.speak("s03_split_4tri", FadeIn(split_group))
        self.speak("s03_flex_demo", FadeIn(s_2), FadeIn(dyn),
                   UpdateFromAlphaFunc(th, lambda m, a: m.set_value(
                       smooth_path([THETA_OPT, np.radians(95.0), np.radians(138.0), THETA_OPT])(a)),
                       rate_func=linear),
                   max_anim=9.0, pause=0.60)
        th.set_value(THETA_OPT)
        self.play(FadeOut(dyn), run_time=0.4)
        self.wait(0.3)
        self.mark_qa("h3_strategy")

        # ============================ HỒI 4 - BƯỚC 1 ============================ #
        b1_t = row(T("Bước 1: Liên hệ bán kính r và diện tích S", TEAL), weight=BOLD, size=28)
        b1_a = row(T("Nửa chu vi:"), M_(r"p = \frac{80 + 100 + 45 + 25}{2} = 125\text{ cm}"))
        b1_b = row(M_(r"S_{ABCD} = S_{IAB} + S_{IBC} + S_{ICD} + S_{IDA} \ge p \cdot r"), size=28)
        b1_c = row(M_(r"\implies"), M_("r", PURPLE), M_(r"\le"), M_(r"\frac{S_{ABCD}}{125}", PURPLE))
        b1_d = row(T("Pitot:"), M_(r"AB+CD = BC+DA \implies r_{\max} = \frac{S_{\max}}{125}"))
        g4a = z3([b1_t, b1_a, b1_b, b1_c, b1_d], buff=0.22, name="b1")
        tris = [Polygon(OPT["I"], OPT[P], OPT[Q], fill_color=col, fill_opacity=0.28, stroke_width=0).set_z_index(3)
                for (P, Q), col in zip(SIDES, [BLUE_FILL, ORANGE_FILL, BLUE_FILL, ORANGE_FILL])]
        self.speak("s04_b1_title", FadeOut(g3), FadeIn(b1_t), FadeIn(lab_r_small))
        self.speak("s04_b1_semiperim", FadeIn(b1_a))
        self.speak("s04_b1_ineq", FadeIn(b1_b),
                   LaggedStart(*[Succession(FadeIn(t), FadeOut(t)) for t in tris], lag_ratio=0.4))
        self.speak("s04_b1_bound", FadeIn(b1_c))
        self.speak("s04_b1_pitot_eq", FadeIn(b1_d), pulse(incircle), pause=0.60)
        self.mark_qa("h4_step1")

        # ============================ BƯỚC 2a ============================ #
        b2_t = row(T("Bước 2: Tìm diện tích lớn nhất", TEAL), M_(r"S_{\max}", TEAL), weight=BOLD, size=28)
        b2_a = row(T("Đặt"), M_(r"a=80,\; b=100,\; c=45,\; d=25"))
        b2_b = row(M_(r"2S = ad\sin A + bc\sin C \quad (1)"))
        b2_c = row(T("Côsin"), M_(r"BD^2:\; a^2+d^2-2ad\cos A = b^2+c^2-2bc\cos C"), size=28)
        b2_d = row(M_(r"\iff ad\cos A - bc\cos C = \frac{a^2+d^2-b^2-c^2}{2} = -2500 \quad (2)"), size=28)
        g4b = z3([b2_t, b2_a, b2_b, b2_c, b2_d], buff=0.24, name="b2a")
        diag = DashedLine(OPT["B"], OPT["D"], color=PURPLE, stroke_width=3.0, dash_length=0.12).set_z_index(5)
        tri_ABD = Polygon(OPT["A"], OPT["B"], OPT["D"], fill_color=BLUE_FILL, fill_opacity=0.22,
                          stroke_width=0).set_z_index(3)
        tri_CBD = Polygon(OPT["C"], OPT["B"], OPT["D"], fill_color=ORANGE_FILL, fill_opacity=0.22,
                          stroke_width=0).set_z_index(3)
        arc_A = studio_angle(Line(OPT["A"], OPT["B"]), Line(OPT["A"], OPT["D"]), radius=0.3, color=BLUE)
        arc_C = studio_angle(Line(OPT["C"], OPT["B"]), Line(OPT["C"], OPT["D"]), radius=0.3, color=ORANGE)
        arcs = VGroup(arc_A, arc_C).set_z_index(6)
        self.speak("s04_b2a_intro", FadeOut(g4a), FadeOut(split_group), FadeOut(lab_r_small),
                   FadeIn(b2_t), Create(diag), FadeIn(tri_ABD), FadeIn(tri_CBD), Create(arcs))
        self.speak("s04_b2a_area", FadeIn(b2_a), FadeIn(b2_b), pulse(arc_A), pulse(arc_C))
        self.speak("s04_b2a_cos1", FadeIn(b2_c), flash_edge(Line(OPT["B"], OPT["D"], stroke_width=8), PURPLE))
        self.speak("s04_b2a_cos2", FadeIn(b2_d), pause=0.60)
        self.mark_qa("h4_step2a")

        # ============================ BƯỚC 2b ============================ #
        b3_t = row(T("Bước 2 (tiếp): Khử góc tìm cực đại", TEAL), weight=BOLD, size=28)
        b3_a = row(T("Bình phương cộng"), M_("(1)"), T("và"), M_("(2):"))
        b3_b = row(M_(r"4S^2 + (-2500)^2 = a^2d^2 + b^2c^2 - 2abcd\cos(A+C)"), size=28)
        b3_c = row(T("Vì"), M_(r"\cos(A+C) \ge -1 \implies 4S^2 + 2500^2 \le (ad + bc)^2"), size=28)
        b3_d = row(T("Đạt max"), M_(r"\iff A + C = 180^\circ", PURPLE), T("(tứ giác nội tiếp)"))
        g4c = z3([b3_t, b3_a, b3_b, b3_c, b3_d], buff=0.27, name="b2b")
        circ = DashedVMobject(Circle(radius=R_CIRC, color=PURPLE, stroke_width=2.4).move_to(O_CIRC),
                              num_dashes=56).set_z_index(5)
        self.speak("s04_b2b_sq", FadeOut(g4b), FadeIn(b3_t), FadeIn(b3_a))
        self.speak("s04_b2b_eq", FadeIn(b3_b))
        self.speak("s04_b2b_bound", FadeIn(b3_c))
        self.speak("s04_b2b_cyclic", FadeIn(b3_d), Create(circ), pulse(arc_A), pulse(arc_C), pause=0.60)
        self.mark_qa("h4_step2b")

        # ============================ BƯỚC 2c ============================ #
        c_t = row(T("Bước 2 (tiếp): Tính giá trị", TEAL), M_(r"S_{\max}", TEAL), weight=BOLD, size=28)
        c_a = row(M_(r"ad = 80\cdot 25 = 2000,\quad bc = 100\cdot 45 = 4500"))
        c_b = row(M_(r"\implies ad + bc = 6500"))
        c_c = row(M_(r"4S_{\max}^2 = 6500^2 - 2500^2 = 4000 \cdot 9000 = 36\,000\,000"), size=28)
        c_d = row(M_(r"\implies S_{\max} = \sqrt{9\,000\,000} = 3000\text{ cm}^2", PURPLE),
                  M_(r"(= \sqrt{abcd})", TEXT_SUB), size=28)
        g4d = z3([c_t, c_a, c_b, c_c, c_d], name="b2c")
        self.speak("s04_b2c_sub", FadeOut(g4c), FadeIn(c_t), FadeIn(c_a), FadeIn(c_b))
        self.speak("s04_b2c_diffsq", FadeIn(c_c))
        self.speak("s04_b2c_res", FadeIn(c_d), pulse(outline), pause=0.60)
        self.mark_qa("h4_step2c")

        # ============================== BƯỚC 3 ============================== #
        d_t = row(T("Bước 3: Tính phần gỗ thừa còn lại", TEAL), weight=BOLD, size=28)
        d_a = row(T("Bán kính max:"), M_(r"r_{\max} = \frac{3000}{125} = 24\text{ cm}", PURPLE))
        d_b = row(T("Mặt đồng hồ:"), M_(r"S_{\text{tr}} = \pi \cdot 24^2 = 576\pi\text{ cm}^2", BLUE))
        d_c = row(T("Chú ý bẫy:", ORANGE), T("Đề hỏi diện tích"), T("phần gỗ thừa", ORANGE), T("!"))
        d_d = row(M_(r"S_{\text{th}} = 3000 - 576\pi \approx 1190{,}44 \approx 1190\text{ cm}^2", ORANGE), size=28)
        g4e = z3([d_t, d_a, d_b, d_c, d_d], buff=0.25, name="b3")
        rad = Line(OPT["I"], t_AB, color=PURPLE, stroke_width=3.4).set_z_index(6)
        rad_ra = studio_right_angle(Line(OPT["I"], t_AB), Line(OPT["A"], OPT["B"]), length=0.2,
                                    color=TEXT_SUB).set_z_index(7)
        lab_r24 = MathTex(r"r = 24\text{ cm}", font_size=20, color=PURPLE).set_z_index(9)
        lab_r24.next_to(rad, RIGHT, buff=0.06)
        lab_r24.set_y(t_AB[1] + 0.95)
        waste_quad = Polygon(OPT["A"], OPT["B"], OPT["C"], OPT["D"], fill_color=ORANGE_FILL,
                             fill_opacity=0.68, stroke_width=0).set_z_index(3)
        waste_disc = Circle(radius=OPT["r_scene"], color=BLUE, stroke_width=3.2).set_fill(BG, 1.0)
        waste_disc.move_to(OPT["I"]).set_z_index(4)
        self.speak("s04_b3_rmax", FadeOut(g4d), FadeOut(circ), FadeOut(diag), FadeOut(tri_ABD),
                   FadeOut(tri_CBD), FadeOut(arcs), FadeIn(d_t), FadeIn(d_a),
                   FadeIn(rad), FadeIn(rad_ra), FadeIn(lab_r24))
        self.speak("s04_b3_circle", FadeIn(d_b), pulse(incircle))
        self.speak("s04_b3_trap", FadeIn(d_c), FadeIn(waste_quad), FadeIn(waste_disc))
        self.play(pulse(waste_quad), run_time=0.65)
        self.speak("s04_b3_final", FadeIn(d_d), pause=0.60)
        self.mark_qa("h4_step3")

        # ================================ HỒI 5 ================================ #
        e_t = row(T("Tóm tắt 3 bước tư duy:", TEAL), weight=BOLD)
        e_1 = row(T("1. Kiểm tra Pitot"), M_(r"a+c=b+d=p \implies r = \frac{S}{p}"))
        e_2 = row(T("2. Nội tiếp:"), M_(r"S_{\max} = \sqrt{abcd}"))
        e_3 = row(T("3. Lấy"), M_(r"S_{\max} - \pi r_{\max}^2"), T("(làm tròn đơn vị)"))
        g5 = z3([e_t, e_1, e_2, e_3], buff=0.32, name="h5")
        self.speak("s05_sum1", FadeOut(g4e), FadeOut(strip), FadeIn(e_t))
        self.speak("s05_sum2", FadeIn(e_1))
        self.speak("s05_sum3", FadeIn(e_2), FadeIn(e_3), pause=0.60)
        self.mark_qa("h5_summary")

        # ================================ HỒI 6 ================================ #
        ans = make_box(make_inline_row([T("Đáp án:", ANS_BORDER), M_(r"1190\text{ cm}^2", TEXT_MAIN)], text_size=40, buff=0.3),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=1.0, pad_x=0.5, pad_y=0.3)
        ans.move_to([0, -3.3, 0])
        self.assert_layout_safe(ans, "vung3", "answer")
        cta2 = row(T("Lưu lại video để ôn chắc dạng cực trị hình học nhé!", TEXT_SUB), size=24)
        cta2.scale_to_fit_width(min(cta2.width, 7.4)).move_to([0, -6.9, 0])
        self.assert_layout_safe(cta2, "vung4", "cta2")
        self.speak("s06_answer", FadeOut(g5), FadeIn(ans), FadeIn(cta2),
                   pulse(waste_quad), pulse(waste_disc), pause=0.60)
        self.mark_qa("h6_final")
        self.wait(1.0)
