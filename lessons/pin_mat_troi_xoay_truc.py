from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # Hồi 1 - Hook & toàn văn đề
    ("s1_1", "Xoay tấm pin thế nào để lần thử yếu nhất vẫn đạt công suất cao nhất?"),
    ("s1_2", "Một tấm pin chỉ thu sáng ở một mặt, xoay quanh một trục nằm trong mặt phẳng tấm pin. "
             "Kĩ sư chọn một góc xoay rồi giữ nguyên trong ba lần thử, với nguồn sáng cùng cường độ."),
    ("s1_3", "Trong hệ trục Oxyz, trục quay đê qua tâm O, có vectơ chỉ phương u bằng hai, một, âm hai. "
             "Ba vectơ chỉ hướng về nguồn sáng là a bằng mười bốn, mười, bảy mươi ba; "
             "bê bằng mười bốn, bảy mươi ba, mười; và xê bằng hai, ba, sáu."),
    ("s1_4", "Nếu anpha là góc giữa pháp tuyến hướng ra khỏi mặt thu sáng và hướng về nguồn, "
             "công suất điện là hai trăm bốn mươi nhân max của không và cos anpha, đơn vị oát."),
    ("s1_5", "Bỏ qua vật cản và giới hạn góc quay. Tính giá trị lớn nhất có thể "
             "của công suất thấp nhất trong ba lần thử."),
    # Hồi 2 - Dựng hình
    ("s2_1", "Dựng hình. Trục quay đê nằm ngay trên mặt tấm pin, nên pháp tuyến en luôn vuông góc với u."),
    ("s2_2", "Khi tấm pin xoay quanh trục, vectơ en quay trong mặt phẳng vuông góc với trục."),
    ("s2_3", "Ba tia a, bê, xê chỉ về ba nguồn sáng, mỗi lần thử cho một công suất riêng."),
    ("s2_4", "Ta cần chọn en để công suất nhỏ nhất trong ba lần là lớn nhất."),
    # Hồi 3 - Bước 1
    ("s3_1", "Bước một. Chọn en là vectơ đơn vị vuông góc với u."),
    ("s3_2", "Độ dài a và bê đều bằng bảy mươi lăm, còn độ dài xê bằng bảy."),
    ("s3_3", "Nên mỗi cos anpha bằng tích vô hướng của en với tia đó, chia cho độ dài của tia."),
    ("s3_4", "Công suất thấp nhất bằng hai trăm bốn mươi nhân cos nhỏ nhất, khi cos này dương."),
    # Bước 2
    ("s3_5", "Bước hai, định hướng. Nếu một tia yếu hơn hẳn, ta xoay pin về phía tia đó để nâng mức thấp nhất."),
    ("s3_6", "Vậy ở vị trí tốt nhất, tia a và tia bê cho cos bằng nhau, tức en vuông góc với a trừ bê."),
    ("s3_7", "Ta có a trừ bê bằng không, âm sáu mươi ba, sáu mươi ba, cùng phương với không, âm một, một."),
    ("s3_8", "En vuông góc với cả u và vectơ này, nên en cùng phương tích có hướng. "
             "Chọn en bằng một phần ba của một, hai, hai."),
    # Bước 3
    ("s3_9", "Bước ba. Tích vô hướng của en với a và với bê đều bằng sáu mươi, nên hai cos bằng không phẩy tám."),
    ("s3_10", "Với tia xê, tích vô hướng bằng hai mươi phần ba, cos bằng hai mươi phần hai mươi mốt, "
              "lớn hơn không phẩy tám."),
    ("s3_11", "Vậy ở góc xoay này, công suất thấp nhất bằng hai trăm bốn mươi nhân không phẩy tám, "
              "bằng một trăm chín mươi hai oát."),
    # Bước 4
    ("s3_12", "Bước bốn, chứng minh không thể tốt hơn. Nhìn dọc trục đê, mọi thứ hiện ra trên một mặt cắt phẳng."),
    ("s3_13", "Hình chiếu đầu tia a và bê nằm trên một đường ngang. "
              "Chân đường vuông góc từ O chính là tổ hợp bốn a cộng ba bê, chia bảy."),
    ("s3_14", "Tính ra, bốn a cộng ba bê bằng bảy lần, hai mươi nhân một, hai, hai, trừ ba u."),
    ("s3_15", "Vì en vuông góc với u, bốn cos anpha a cộng ba cos anpha bê không vượt quá năm phẩy sáu."),
    ("s3_16", "Vế trái lại lớn hơn hoặc bằng bảy lần cos nhỏ nhất, nên cos nhỏ nhất không vượt quá không phẩy tám."),
    # Hồi 5 - Khung tư duy
    ("s4_1", "Khung tư duy. Pháp tuyến chỉ quay trong mặt phẳng vuông góc trục, "
             "nên chỉ cần nhìn hình chiếu các tia lên mặt phẳng đó."),
    ("s4_2", "Bài toán lớn nhất của nhỏ nhất đạt khi các tia yếu nhất cân bằng, "
             "rồi chặn trên bằng một tổ hợp có trọng số."),
    # Hồi 6 - Đáp án & CTA
    ("s5_1", "Vậy giá trị lớn nhất của công suất thấp nhất là một trăm chín mươi hai oát."),
    ("s5_2", "Theo dõi kênh Ga Toán Học để luyện thêm nhiều bài Oxyz thực tế nhé."),
]

INK = TEXT_MAIN
C_A, C_B, C_C, C_N = BLUE, ORANGE, PINK, PURPLE

# ------------------------------------------------------------------ #
# Hình học thực R^3
# ------------------------------------------------------------------ #
U = np.array([2.0, 1.0, -2.0])
A = np.array([14.0, 10.0, 73.0])
B = np.array([14.0, 73.0, 10.0])
C = np.array([2.0, 3.0, 6.0])
N_OPT = np.array([1.0, 2.0, 2.0]) / 3

assert abs(np.linalg.norm(A) - 75) < 1e-9 and abs(np.linalg.norm(B) - 75) < 1e-9
assert abs(np.linalg.norm(C) - 7) < 1e-9
assert abs(N_OPT @ U) < 1e-9 and abs(np.linalg.norm(N_OPT) - 1) < 1e-9
assert np.allclose(np.cross(U, [0, -1, 1]), [-1, -2, -2])
assert abs(N_OPT @ A - 60) < 1e-9 and abs(N_OPT @ B - 60) < 1e-9 and abs(N_OPT @ C - 20 / 3) < 1e-9
assert np.allclose(4 * A + 3 * B, 7 * np.array([14, 37, 46]))
assert np.allclose(np.array([14, 37, 46]), 20 * np.array([1, 2, 2]) - 3 * U)

# Hệ khung trình bày: X' = trục u, Z' = n tối ưu, Y' = Z' x X'
EX = U / 3
EZ = N_OPT
EY = np.cross(EZ, EX)
R = np.array([EX, EY, EZ])
assert np.allclose(R @ R.T, np.eye(3)) and np.linalg.det(R) > 0

UA, UB, UC = A / 75, B / 75, C / 7


def n_world(th):
    """Pháp tuyến khi tấm pin xoay góc th quanh trục (th = 0 là vị trí tối ưu)."""
    return -np.sin(th) * EY + np.cos(th) * EZ


def w_world(th):
    return np.cos(th) * EY + np.sin(th) * EZ


for _th in np.linspace(-1, 1, 7):
    assert abs(n_world(_th) @ U) < 1e-12 and abs(w_world(_th) @ n_world(_th)) < 1e-12


def p_min(th):
    n = n_world(th)
    return 240 * min(max(0.0, n @ v) for v in (UA, UB, UC))


assert abs(p_min(0) - 192) < 1e-9
# kiểm 4cos_a + 3cos_b <= 5.6 trên cả vòng quay
for _th in np.linspace(-np.pi, np.pi, 721):
    assert 4 * (n_world(_th) @ UA) + 3 * (n_world(_th) @ UB) <= 5.6 + 1e-9


class FrameProj:
    """Chiếu điểm R^3 thật: đổi sang khung (u, Y', n*) rồi qua OrthoCamera3D (khung đó có Z' thẳng đứng)."""

    def __init__(self, cam):
        self.cam = cam
        self.view_dir = R.T @ cam.view_dir
        self.VISIBLE_W, self.HIDDEN_W, self.HIDDEN_OP = cam.VISIBLE_W, cam.HIDDEN_W, cam.HIDDEN_OP

    def p(self, x, y, z):
        return self.cam.p(*(R @ np.array([x, y, z], dtype=float)))

    def pts(self, pts3):
        return np.array([self.p(*q) for q in pts3])

    def depth(self, pt3):
        return float(np.asarray(pt3, dtype=float) @ self.view_dir)


ORIGIN_2D = np.array([0.25, 2.05, 0.0])
SCALE = 1.0
AZ0, EL0 = -76 * DEGREES, 34 * DEGREES
TH0 = 30 * DEGREES
L_HALF, W_HALF = 2.1, 1.15
K = 2.55                        # độ dài chung của n và 3 tia (để mặt cắt khớp hình chiếu)
BASE_Z = -1.45
POST_X = L_HALF + 0.45
FOOT = {"a": -1.55, "c": -0.55, "n": 0.3, "b": 1.25}
ORIGIN_SEC = np.array([0.0, 0.75, 0.0])   # mặt cắt: O hạ xuống, phóng to
SCALE_SEC = 1.55   # chân tia trên trục (toạ độ dọc u)


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=28):
    return make_inline_row(list(parts), text_size=size)


def lbl(tex, color, size=34):
    m = MathTex(tex, font_size=size, color=color)
    m.set_stroke(BG, width=6, background=True)
    return m


class PinMatTroiXoayTrucScene(StudioMathScene):
    def construct(self):
        th = ValueTracker(TH0)
        az = ValueTracker(AZ0)
        el = ValueTracker(EL0)
        rig = ValueTracker(1.0)     # độ hiện của giá đỡ (chân, đế)
        zoom = ValueTracker(0.0)    # 0: khung 3D, 1: khung mặt cắt phóng to

        def proj():
            z = zoom.get_value()
            org = (1 - z) * ORIGIN_2D + z * ORIGIN_SEC
            sc = (1 - z) * SCALE + z * SCALE_SEC
            return FrameProj(OrthoCamera3D(org, sc, az.get_value(), el.get_value()))

        def axis_pt(s):
            return s * EX

        # ---------------- Hình 3D (vẽ lại theo tracker) ---------------- #
        def build_rig():
            pj = proj()
            g = VGroup()
            o = rig.get_value()
            if o < 0.01:
                return g
            bz = BASE_Z * EZ
            base = [bz + sx * (POST_X + 0.55) * EX + sy * 1.55 * EY
                    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            plate = Polygon(*pj.pts(base), fill_color=HAIRLINE, fill_opacity=0.45 * o,
                            stroke_color=TEXT_SUB, stroke_width=1.6, stroke_opacity=0.7 * o)
            g.add(plate)
            for sx in (-1, 1):
                top = axis_pt(sx * POST_X)
                bot = top + BASE_Z * EZ
                g.add(Line(pj.p(*bot), pj.p(*top), color=TEXT_SUB, stroke_width=7, stroke_opacity=o))
            return g

        def build_panel():
            pj = proj()
            t = th.get_value()
            w = w_world(t)
            corners = [sx * L_HALF * EX + sy * W_HALF * w for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            front = pj.depth(n_world(t)) - pj.depth(np.zeros(3)) > 0
            face = Polygon(*pj.pts(corners), fill_color="#1E3A8A" if front else "#94A3B8",
                           fill_opacity=0.78 if front else 0.55,
                           stroke_color="#CBD5E1", stroke_width=3.0)
            grid = VGroup()
            for k in range(1, 6):
                s = -L_HALF + k * 2 * L_HALF / 6
                grid.add(Line(pj.p(*(s * EX - W_HALF * w)), pj.p(*(s * EX + W_HALF * w)),
                              color="#BFDBFE", stroke_width=1.0, stroke_opacity=0.55))
            for k in (1, 2):
                s = -W_HALF + k * 2 * W_HALF / 3
                grid.add(Line(pj.p(*(-L_HALF * EX + s * w)), pj.p(*(L_HALF * EX + s * w)),
                              color="#BFDBFE", stroke_width=1.0, stroke_opacity=0.55))
            ax = Line(pj.p(*axis_pt(-POST_X - 0.35)), pj.p(*axis_pt(POST_X + 0.35)),
                      color=AMBER, stroke_width=3.2)
            return VGroup(face, grid, ax)

        def arrow3(foot, vec, color):
            pj = proj()
            a, b = pj.p(*foot), pj.p(*(foot + K * vec))
            if np.linalg.norm(b - a) < 0.05:
                return Dot(a, radius=0.06, color=color)
            return Arrow(a, b, buff=0, color=color, stroke_width=4.2, tip_length=0.2,
                         max_tip_length_to_length_ratio=0.25, max_stroke_width_to_length_ratio=20)

        def build_rays():
            return VGroup(arrow3(axis_pt(FOOT["a"]), UA, C_A),
                          arrow3(axis_pt(FOOT["b"]), UB, C_B),
                          arrow3(axis_pt(FOOT["c"]), UC, C_C))

        def build_normal():
            return arrow3(axis_pt(FOOT["n"]), n_world(th.get_value()), C_N)

        def build_labels():
            pj = proj()
            g = VGroup()
            for key, vec, tex, col, d in (("a", UA, r"\vec a", C_A, LEFT),
                                         ("b", UB, r"\vec b", C_B, RIGHT),
                                         ("c", UC, r"\vec c", C_C, LEFT),
                                         ("n", n_world(th.get_value()), r"\vec n", C_N, RIGHT)):
                tip = pj.p(*(axis_pt(FOOT[key]) + K * vec))
                g.add(lbl(tex, col).next_to(tip, d + UP * 0.4, buff=0.08))
            end = pj.p(*axis_pt(POST_X + 0.35))
            g.add(lbl("d", AMBER, 32).next_to(end, DR, buff=0.06))
            return g

        rig_m = always_redraw(build_rig)
        panel_m = always_redraw(build_panel)
        rays_m = always_redraw(build_rays)
        normal_m = always_redraw(build_normal)
        labels_m = always_redraw(build_labels)
        figure = VGroup(rig_m, panel_m, rays_m, normal_m, labels_m)

        # đồng hồ P_min
        p_head = row(M_(r"P_{\min} \approx"), size=28)
        p_val = DecimalNumber(p_min(TH0), num_decimal_places=0, font_size=36, color=INK)
        p_unit = row(M_(r"\text{W}"), size=28)

        def place_meter(_m=None):
            p_head.move_to(p_head.get_center())
            p_val.set_value(p_min(th.get_value()))
            p_val.next_to(p_head, RIGHT, buff=0.14).align_to(p_head, DOWN)
            p_unit.next_to(p_val, RIGHT, buff=0.12).align_to(p_head, DOWN)

        p_head.shift([LEFT_COL_X - p_head.get_left()[0], 5.30 - p_head.get_center()[1], 0])
        place_meter()
        p_val.add_updater(lambda m: place_meter())
        meter = VGroup(p_head, p_val, p_unit)

        title = make_title("Tấm pin xoay quanh trục")
        step = make_step_label("Đề bài")

        # ================= HỒI 1 =================
        paras_src = [
            [("t", "Một tấm pin chỉ thu sáng ở một mặt và xoay quanh một trục nằm trong mặt phẳng tấm pin. "
                   "Kĩ sư chọn một góc xoay rồi giữ nguyên trong ba lần thử với nguồn sáng cùng cường độ.")],
            [("t", "Trong hệ trục"), ("m", "Oxyz,"), ("t", "trục quay"), ("m", "d"), ("t", "qua tâm"), ("m", "O"),
             ("t", "của tấm pin, có vectơ chỉ phương"), ("m", r"\vec u = (2; 1; -2)."),
             ("t", "Ba vectơ chỉ hướng từ tấm pin về nguồn sáng lần lượt là"),
             ("m", r"\vec a = (14; 10; 73),"), ("m", r"\vec b = (14; 73; 10),"), ("m", r"\vec c = (2; 3; 6).")],
            [("t", "Nếu"), ("m", r"\alpha"), ("t", "là góc giữa pháp tuyến hướng ra khỏi mặt thu sáng và hướng về "
                                                "nguồn, công suất điện là"),
             ("m", r"P = 240\max\{0; \cos\alpha\}\ (\text{W})."),
             ],
            [("t", "Bỏ qua vật cản và giới hạn góc quay. Tính giá trị lớn nhất có thể của công suất thấp nhất "
                   "trong ba lần thử, theo đơn vị oát.")],
        ]
        paras = [make_paragraph(src, text_size=28) for src in paras_src]
        y = 5.55
        for pg in paras:
            pg.shift([0, y - pg.get_top()[1], 0])
            y = pg.get_bottom()[1] - 0.42
        page = VGroup(*paras)
        self.assert_layout_safe(page, "vung2_3", "de_bai")
        for pg in paras:
            pg.set_opacity(0.28)

        self.add(step)
        self.speak("s1_1", smooth_write(title), pause=0.32)
        self.speak("s1_2", smooth_reveal(page), paras[0].animate.set_opacity(1.0), pause=0.32)
        self.speak("s1_3", paras[0].animate.set_opacity(0.28), paras[1].animate.set_opacity(1.0), pause=0.32)
        self.speak("s1_4", paras[1].animate.set_opacity(0.28), paras[2].animate.set_opacity(1.0), pause=0.32)
        self.speak("s1_5", paras[2].animate.set_opacity(0.28), paras[3].animate.set_opacity(1.0), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2 =================
        step2 = make_step_label("Tóm tắt · Dựng hình")
        r21 = row(T("Trục"), M_("d", AMBER), T("nằm trong mặt pin nên"), M_(r"\vec n \perp \vec u = (2; 1; -2).", C_N))
        r22 = row(T("Mỗi lần thử cho"), M_(r"P = 240\max\{0; \cos\alpha\}."))
        g2 = layout_left_column([r21, r22], top_y=-1.10)
        self.assert_layout_safe(g2, "vung3", "hoi2_tom_tat")
        q_box = make_box(VGroup(row(T("Tìm giá trị lớn nhất của")),
                                row(M_(r"P_{\min} = \min\{P_a, P_b, P_c\}."))).arrange(DOWN, buff=0.16,
                                                                                    aligned_edge=LEFT),
                         border_color=TEAL)
        q_box.move_to([0, -3.85, 0])
        self.assert_layout_safe(q_box, "vung3", "hop_cau_hoi")

        self.speak("s2_1", FadeOut(page, shift=UP * 0.3), FadeOut(step), smooth_reveal(step2),
                   FadeIn(rig_m), FadeIn(panel_m), FadeIn(normal_m), FadeIn(labels_m),
                   smooth_reveal(r21), pause=0.32)
        self.speak("s2_2", th.animate(rate_func=there_and_back).set_value(-10 * DEGREES), pause=0.32,
                   max_anim=2.6)
        self.speak("s2_3", FadeIn(rays_m), smooth_reveal(r22), smooth_reveal(meter), pause=0.32)
        self.speak("s2_4", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_dung_hinh")

        # ================= BƯỚC 1 =================
        step3 = make_step_label("Bước 1 · Đưa về cosin")
        b11 = row(T("Chọn"), M_(r"\vec n", C_N), T("đơn vị và"), M_(r"\vec n \cdot \vec u = 0."))
        b12 = row(T("Ta có"), M_(r"|\vec a| = |\vec b| = \sqrt{14^2 + 10^2 + 73^2} = 75,\ |\vec c| = 7."))
        b13 = row(M_(r"\cos\alpha_a = \dfrac{\vec n \cdot \vec a}{75},\quad \cos\alpha_b = "
                     r"\dfrac{\vec n \cdot \vec b}{75},\quad \cos\alpha_c = \dfrac{\vec n \cdot \vec c}{7}."))
        b14 = row(T("Nên"), M_(r"P_{\min} = 240\min\{\cos\alpha_a; \cos\alpha_b; \cos\alpha_c\}.", C_N))
        g31 = layout_left_column([b11, b12, b13, b14], top_y=-1.10, buff=0.30)
        self.assert_layout_safe(g31, "vung3", "buoc1")
        self.speak("s3_1", FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08), FadeOut(step2),
                   smooth_reveal(step3), smooth_reveal(b11), pause=0.32)
        self.speak("s3_2", smooth_reveal(b12), pause=0.32)
        self.speak("s3_3", smooth_reveal(b13), pause=0.32)
        self.speak("s3_4", smooth_reveal(b14), pulse(meter), pause=0.72)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2 =================
        step4 = make_step_label("Bước 2 · Cân bằng hai tia a và b")
        b21 = row(T("Tối ưu khi"), M_(r"\cos\alpha_a = \cos\alpha_b"), T("tức"),
                  M_(r"\vec n \cdot (\vec a - \vec b) = 0."))
        b22 = row(T("Ta có"), M_(r"\vec a - \vec b = (0; -63; 63) = 63\,(0; -1; 1)."))
        b23 = row(T("Nên"), M_(r"\vec n"), T("cùng phương"), M_(r"\left[\vec u, (0; -1; 1)\right] = (-1; -2; -2)."))
        b24 = row(T("Chọn hướng về nguồn"), M_(r"\vec n = \tfrac{1}{3}\,(1; 2; 2).", C_N))
        g32 = layout_left_column([b21, b22, b23, b24], top_y=-1.10, buff=0.32)
        self.assert_layout_safe(g32, "vung3", "buoc2")
        self.speak("s3_5", FadeOut(g31, shift=UP * 0.08), FadeOut(step3), smooth_reveal(step4),
                   th.animate.set_value(12 * DEGREES), pause=0.32, max_anim=2.2)
        self.speak("s3_6", smooth_reveal(b21), pause=0.32)
        self.speak("s3_7", smooth_reveal(b22), pause=0.32)
        self.speak("s3_8", smooth_reveal(b23), smooth_reveal(b24), th.animate.set_value(0.0),
                   pause=0.72, max_anim=2.4)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3 =================
        step5 = make_step_label("Bước 3 · Công suất tại góc này")
        b31 = row(M_(r"\vec n \cdot \vec a = \tfrac{14 + 20 + 146}{3} = 60 \Rightarrow \cos\alpha_a = "
                     r"\tfrac{60}{75} = 0{,}8."))
        b32 = row(M_(r"\vec n \cdot \vec b = \tfrac{14 + 146 + 20}{3} = 60 \Rightarrow \cos\alpha_b = 0{,}8."))
        b33 = row(M_(r"\vec n \cdot \vec c = \tfrac{2 + 6 + 12}{3} = \tfrac{20}{3} \Rightarrow \cos\alpha_c = "
                     r"\tfrac{20}{21} > 0{,}8."))
        b34 = row(T("Vậy"), M_(r"P_{\min} = 240 \cdot 0{,}8 = 192\ (\text{W}).", C_N))
        g33 = layout_left_column([b31, b32, b33, b34], top_y=-1.10, buff=0.34)
        self.assert_layout_safe(g33, "vung3", "buoc3")
        self.speak("s3_9", FadeOut(g32, shift=UP * 0.08), FadeOut(step4), smooth_reveal(step5),
                   smooth_reveal(b31), smooth_reveal(b32), pause=0.32)
        self.speak("s3_10", smooth_reveal(b33), pause=0.32)
        self.speak("s3_11", smooth_reveal(b34), pulse(meter), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4 - mặt cắt dọc trục =================
        step6 = make_step_label("Bước 4 · Không thể vượt 192 W")
        self.speak("s3_12", FadeOut(g33, shift=UP * 0.08), FadeOut(step5), smooth_reveal(step6),
                   FadeOut(meter), FadeOut(labels_m), rig.animate.set_value(0.0), zoom.animate.set_value(1.0),
                   az.animate.set_value(0.0), el.animate.set_value(0.0), pause=0.32, max_anim=3.0)

        # Camera cuối nhìn dọc u: màn hình x = Y', y = Z' (khớp tuyệt đối hình chiếu 3D)
        pj2 = FrameProj(OrthoCamera3D(ORIGIN_SEC, SCALE_SEC, 0.0, 0.0))
        O2 = pj2.p(0, 0, 0)
        A2 = pj2.p(*(K * UA))
        B2 = pj2.p(*(K * UB))
        C2 = pj2.p(*(K * UC))
        H3 = K * (4 * UA + 3 * UB) / 7
        assert np.allclose(H3 @ EY, 0) and abs(H3 @ EZ - 0.8 * K) < 1e-9
        H2 = pj2.p(*H3)
        assert abs(A2[1] - B2[1]) < 1e-9          # A', B' cùng một đường ngang
        arc = Arc(radius=K * SCALE_SEC, start_angle=20 * DEGREES, angle=140 * DEGREES, arc_center=O2,
                  color=C_N, stroke_width=2.0, stroke_opacity=0.55)
        arc = DashedVMobject(arc, num_dashes=46, dashed_ratio=0.55)
        seg_ab = DashedLine(A2 + LEFT * 0.6, B2 + RIGHT * 0.6, color=TEXT_SUB, stroke_width=2.2,
                            dash_length=0.1)
        oh = Line(O2, H2, color=C_N, stroke_width=3.6)
        ra = right_angle_3d(pj2, H3, EY, -EZ, size=0.22, color=TEXT_SUB)
        dA = Dot(A2, radius=0.07, color=C_A)
        dB = Dot(B2, radius=0.07, color=C_B)
        dH = Dot(H2, radius=0.07, color=C_N)
        dO = Dot(O2, radius=0.08, color=AMBER)
        N2 = pj2.p(*(K * N_OPT))
        dC = Dot(C2, radius=0.06, color=C_C)
        lab_A = lbl("A'", C_A, 34).next_to(A2, UL, buff=0.08)
        lab_B = lbl("B'", C_B, 34).next_to(B2, UR, buff=0.08)
        lab_C = lbl("C'", C_C, 32).next_to(C2, LEFT, buff=0.12)
        lab_N = lbl(r"\vec n", C_N, 34).next_to(N2, UR, buff=0.06).shift(RIGHT * 0.1)
        lab_H = lbl("H", C_N, 34).next_to(H2, RIGHT, buff=0.42).shift(DOWN * 0.22)
        lab_O = lbl("O", AMBER, 34).next_to(O2, DOWN, buff=0.16)
        sect_pts = VGroup(arc, seg_ab, dA, dB, dC, dO, lab_A, lab_B, lab_C, lab_N, lab_O)
        sect_h = VGroup(oh, ra, dH, lab_H)
        sect = VGroup(sect_pts, sect_h)
        self.assert_layout_safe(VGroup(sect, figure), "vung2", "mat_cat")

        b41 = row(T("Gọi"), M_(r"H"), T("là chân đường vuông góc từ"), M_("O"), T("xuống"), M_(r"A'B'{:}"))
        b42 = row(M_(r"\overrightarrow{OH} = \tfrac{1}{7}\left(4\tfrac{\vec a}{75} + 3\tfrac{\vec b}{75}\right),"
                     r"\quad OH = 0{,}8.", C_N))
        b43 = row(M_(r"4\vec a + 3\vec b = 7\,(14; 37; 46) = 7\left[20\,(1; 2; 2) - 3\vec u\right]."))
        b44 = row(T("Vì"), M_(r"\vec n \cdot \vec u = 0"), T("và"), M_(r"\vec n \cdot (1; 2; 2) \le 3"),
                  T("nên"))
        b44b = row(M_(r"4\cos\alpha_a + 3\cos\alpha_b = \dfrac{140\,\vec n \cdot (1; 2; 2)}{75} \le "
                      r"\dfrac{420}{75} = 5{,}6."))
        b45 = row(M_(r"7\min\cos\alpha \le 5{,}6 \Rightarrow \min\cos\alpha \le 0{,}8 "
                     r"\Rightarrow P_{\min} \le 192.", C_N))
        g34a = layout_left_column([b41, b42], top_y=-1.10, buff=0.34)
        g34b = layout_left_column([b43, b44, b44b, b45], top_y=-1.10, buff=0.30)
        self.assert_layout_safe(g34a, "vung3", "buoc4a")
        self.assert_layout_safe(g34b, "vung3", "buoc4b")
        self.speak("s3_13", FadeIn(sect_pts), smooth_reveal(b41), pause=0.32, max_anim=2.2)
        self.play(Create(oh), FadeIn(dH), FadeIn(lab_H), Create(ra), smooth_reveal(b42), run_time=1.2)
        self.wait(0.6)
        self.mark_qa("hoi3_buoc4_mat_cat")
        self.speak("s3_14", FadeOut(g34a, shift=UP * 0.08), smooth_reveal(b43), pause=0.32)
        self.speak("s3_15", smooth_reveal(b44), smooth_reveal(b44b), th.animate(rate_func=there_and_back).set_value(28 * DEGREES),
                   pause=0.32, max_anim=2.6)
        self.speak("s3_16", smooth_reveal(b45), pause=0.72)
        self.mark_qa("hoi3_buoc4_chung_minh")

        # ================= HỒI 5 - khung tư duy =================
        step7 = make_step_label("Khung tư duy")
        k1 = make_paragraph([("t", "Pháp tuyến"), ("m", r"\vec n", C_N),
                             ("t", "chỉ quay trong mặt phẳng vuông góc trục, nên chỉ cần xét hình chiếu "
                                   "các tia lên mặt phẳng đó.")], text_size=28)
        k2 = make_paragraph([("t", "Bài toán lớn nhất của nhỏ nhất: cân bằng các tia yếu nhất, rồi chặn trên "
                                   "bằng tổ hợp"), ("m", r"4\vec a + 3\vec b"),
                             ("t", "có phần vuông góc"), ("m", r"\vec u"), ("t", "cùng phương"),
                             ("m", r"\vec n.", C_N)], text_size=28)
        y = -1.10
        for pg in (k1, k2):
            pg.shift([0, y - pg.get_top()[1], 0])
            y = pg.get_bottom()[1] - 0.40
        g4 = VGroup(k1, k2)
        self.assert_layout_safe(g4, "vung3", "hoi5")
        self.speak("s4_1", FadeOut(g34b, shift=UP * 0.08), FadeOut(step6), smooth_reveal(step7),
                   FadeOut(sect), FadeIn(labels_m), rig.animate.set_value(1.0), zoom.animate.set_value(0.0),
                   az.animate.set_value(AZ0), el.animate.set_value(EL0), smooth_reveal(k1),
                   pause=0.32, max_anim=3.0)
        self.speak("s4_2", smooth_reveal(k2), pause=0.72)
        self.mark_qa("hoi5_tu_duy")

        # ================= HỒI 6 - đáp án & CTA =================
        step8 = make_step_label("Đáp án")
        ans = make_box(VGroup(row(T("Công suất thấp nhất lớn nhất là"), M_(r"192\ \text{W},")),
                              row(T("đạt khi"), M_(r"\vec n = \tfrac{1}{3}\,(1; 2; 2).", C_N))
                              ).arrange(DOWN, buff=0.2, aligned_edge=LEFT),
                       border_color=ANS_BORDER, fill_color=ANS_BG)
        ans.move_to([0, -2.4, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        cta = row(T("Theo dõi Ga Toán Học để luyện thêm Oxyz.", TEXT_SUB), size=26)
        cta.move_to([0, -6.75, 0])
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s5_1", FadeOut(g4, shift=UP * 0.08), FadeOut(step7), smooth_reveal(step8),
                   smooth_reveal(ans), pause=0.32)
        self.speak("s5_2", smooth_reveal(cta), pause=1.2)
        self.mark_qa("hoi6_dap_an")
