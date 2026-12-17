from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # Hồi 1 - Hook & toàn văn đề
    ("s1_1", "Nước rút khỏi chậu có viên bi sắt, mực nước hạ nhanh cỡ nào?"),
    ("s1_2", "Một chậu nước có lòng chậu dạng chóp cụt tứ giác đều, đáy nhỏ hai đề-xi-mét, "
             "miệng chậu bốn đề-xi-mét, cao hai đề-xi-mét."),
    ("s1_3", "Thả một viên bi sắt bán kính không phẩy sáu đề-xi-mét. Bi chạm đáy, "
             "và nước dâng ngập đúng ba phần tư đường kính bi."),
    ("s1_4", "Sau đó mở van ở đáy, nước chảy ra đều không phẩy ba đề-xi-mét khối mỗi phút, "
             "bi vẫn nằm yên chạm đáy."),
    ("s1_5", "Đề cho sẵn công thức thể tích chỏm cầu. Tính tốc độ hạ mực nước khi mực nước "
             "cao bằng bán kính bi, theo xăng-ti-mét mỗi phút."),
    # Hồi 2 - Tóm tắt & dựng hình
    ("s2_1", "Dựng hình. Chậu là chóp cụt đều, đáy nhỏ hai, miệng bốn, cao hai đề-xi-mét."),
    ("s2_2", "Viên bi bán kính không phẩy sáu nằm chạm đáy. Ngập ba phần tư đường kính "
             "nghĩa là nước ban đầu cao không phẩy chín."),
    ("s2_3", "Gọi hắt là chiều cao mực nước. Nước chảy ra đều nên hắt giảm dần theo thời gian."),
    ("s2_4", "Ta cần tốc độ giảm của hắt đúng lúc hắt bằng không phẩy sáu đề-xi-mét."),
    # Bước 1 - mặt cắt dọc
    ("s3_1", "Ý tưởng: viết thể tích nước theo hắt, rồi đạo hàm theo thời gian. "
             "Trước hết, cắt chậu bằng mặt phẳng đi qua trục."),
    ("s3_2", "Mặt cắt là hình thang. Cạnh tiết diện tăng đều từ hai lên bốn khi lên cao hai, "
             "nên ở độ cao hắt, cạnh bằng hai cộng hắt."),
    ("s3_3", "Tâm bi I cao không phẩy sáu. Mặt nước cắt bi theo đường tròn bán kính r, "
             "với r bình phương bằng một phẩy hai hắt trừ hắt bình phương."),
    # Bước 2 - thể tích nước
    ("s3_4", "Bước hai, thể tích nước bằng phần chậu dưới mặt nước, trừ đi chỏm cầu ngập trong nước."),
    ("s3_5", "Phần chậu có tiết diện là hình vuông cạnh hai cộng ích, ta tích phân từ không đến hắt."),
    ("s3_6", "Chỏm cầu cao hắt có thể tích pi hắt bình phương nhân R trừ hắt phần ba."),
    # Bước 3 - mặt thoáng
    ("s3_7", "Bước ba, đạo hàm theo hắt. Đạo hàm này chính là diện tích mặt thoáng."),
    ("s3_8", "Mặt thoáng là hình vuông cạnh hai cộng hắt, khoét đi hình tròn bán kính r."),
    ("s3_9", "Theo đạo hàm hàm hợp, vê phẩy theo thời gian bằng vê phẩy theo hắt nhân hắt phẩy, "
             "và bằng âm không phẩy ba."),
    # Bước 4 - thay số
    ("s3_10", "Bước bốn, mực nước hạ từ không phẩy chín xuống không phẩy sáu. Lúc này r đúng bằng R."),
    ("s3_11", "Diện tích mặt thoáng bằng sáu phẩy bảy sáu trừ không phẩy ba sáu pi, "
              "xấp xỉ năm phẩy sáu ba."),
    ("s3_12", "Suy ra hắt phẩy xấp xỉ âm không phẩy không năm ba ba đề-xi-mét mỗi phút, "
              "tức là khoảng không phẩy năm ba xăng-ti-mét mỗi phút."),
    # Hồi 5 - khung tư duy
    ("s4_1", "Chốt lại cách nghĩ. Lưu lượng chảy ra bằng diện tích mặt thoáng nhân tốc độ hạ mực nước."),
    ("s4_2", "Mặt thoáng là tiết diện chậu trừ tiết diện vật cản ở đúng độ cao đó."),
    ("s4_3", "Còn dữ kiện ba phần tư đường kính chỉ cho biết mực nước ban đầu."),
    # Hồi 6 - đáp án & CTA
    ("s5_1", "Đáp số: mực nước hạ khoảng không phẩy năm ba xăng-ti-mét mỗi phút."),
    ("s5_2", "Theo dõi kênh Ga Toán Học để luyện thêm nhiều bài toán thực tế như thế này nhé."),
]

INK = TEXT_MAIN
R_BALL = 0.6
H0 = 0.9            # 3/4 đường kính
H_STAR = 0.6
Q_OUT = 0.3
BALL_C = np.array([0.0, 0.0, R_BALL])

# ---------------- hình học thật R^3 ----------------
BOT = [np.array(v, dtype=float) for v in ((1, -1, 0), (1, 1, 0), (-1, 1, 0), (-1, -1, 0))]
TOP = [np.array(v, dtype=float) for v in ((2, -2, 2), (2, 2, 2), (-2, 2, 2), (-2, -2, 2))]


def side(h):
    return 2.0 + h


def r_cut(h):
    return float(np.sqrt(max(0.0, 2 * R_BALL * h - h * h)))


def V_water(h):
    return ((2 + h) ** 3 - 8) / 3 - np.pi * h * h * (R_BALL - h / 3)


def S_free(h):
    return (2 + h) ** 2 - np.pi * (2 * R_BALL * h - h * h)


# kiểm hình học trước khi render
for i in range(4):
    a = TOP[i] - BOT[i]
    assert abs(a[0] / BOT[i][0] - 1) < 1e-12 and abs(a[1] / BOT[i][1] - 1) < 1e-12 and a[2] == 2  # cạnh bên đồng quy trục
for h in np.linspace(0.05, 1.95, 39):
    s = (1 + h / 2)
    for i in range(4):   # đỉnh mặt nước nằm trên cạnh bên
        q = BOT[i] + (TOP[i] - BOT[i]) * h / 2
        assert np.allclose(q, [np.sign(BOT[i][0]) * s, np.sign(BOT[i][1]) * s, h])
# bi nằm gọn trong chậu: khoảng cách tâm đến mặt bên >= R
n_side = np.array([2.0, 0.0, -1.0]) / np.sqrt(5)
assert (BALL_C - BOT[0]) @ n_side < 0 and abs((BALL_C - BOT[0]) @ n_side) > R_BALL
# đạo hàm số khớp diện tích mặt thoáng
eps = 1e-6
assert abs((V_water(H_STAR + eps) - V_water(H_STAR - eps)) / (2 * eps) - S_free(H_STAR)) < 1e-6
assert abs(r_cut(H_STAR) - R_BALL) < 1e-12
RATE = Q_OUT / S_free(H_STAR)          # dm/phút
assert abs(RATE * 10 - 0.53) < 0.005    # ~0,53 cm/phút


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts), text_size=28)


def col(rows, indented=(), top_y=-1.12, buff=0.28, ind=0.4):
    """Cột lề trái; các dòng `indented` thụt vào `ind` và tự co cho không tràn lề phải."""
    for r in indented:
        if r.width > MAX_ROW_W - ind:
            r.scale_to_fit_width(MAX_ROW_W - ind)
    g = layout_left_column(rows, top_y=top_y, buff=buff)
    for r in indented:
        r.shift(RIGHT * ind)
    return g


def lab(s, color=INK, scale=0.6):
    m = MathTex(s, color=color).scale(scale)
    m.set_stroke(BG, width=6, background=True)
    return m


def unit(v):
    return v / np.linalg.norm(v)


# ---------------- vẽ khối 3D ----------------
FACES = {   # mặt bên: (chỉ số đỉnh), pháp tuyến ngoài
    "px": ((0, 1), np.array([2.0, 0, -1])),
    "py": ((1, 2), np.array([0, 2.0, -1])),
    "nx": ((2, 3), np.array([-2.0, 0, -1])),
    "ny": ((3, 0), np.array([0, -2.0, -1])),
}


def basin_edges(cam):
    k = cam.view_dir
    front = {n: (nv @ k) > 0 for n, (_, nv) in FACES.items()}
    names = ["px", "py", "nx", "ny"]
    vis, hid = VGroup(), VGroup()
    for idx, n in enumerate(names):
        i, j = FACES[n][0]
        # cạnh đáy: kề mặt bên n và mặt đáy (luôn quay lưng vì nhìn từ trên)
        (vis if front[n] else hid).add(cam.edge(BOT[i], BOT[j], INK, hidden=not front[n]))
        # cạnh miệng: kề miệng chậu (mở, nhìn từ trên) -> luôn thấy
        vis.add(cam.edge(TOP[i], TOP[j], INK))
    for v in range(4):   # cạnh bên v nằm giữa 2 mặt
        n1 = names[v - 1]
        n2 = names[v]
        f = front[n1] or front[n2]
        (vis if f else hid).add(cam.edge(BOT[v], TOP[v], INK, hidden=not f))
    return vis, hid


def hull_poly(cam, pts3, **kw):
    pts2 = [cam.p(*q)[:2] for q in pts3]
    from studio_core.math_kit import _convex_hull_2d
    hull = _convex_hull_2d(pts2)
    return Polygon(*[np.array([x, y, 0.0]) for x, y in hull], **kw)


def water_pts(h):
    s = 1 + h / 2
    return BOT + [np.array([sx * s, sy * s, h]) for sx, sy in ((1, -1), (1, 1), (-1, 1), (-1, -1))]


def surface_pts(h):
    s = 1 + h / 2
    return [np.array([sx * s, sy * s, h]) for sx, sy in ((1, -1), (1, 1), (-1, 1), (-1, -1))]


def waterline(cam, h, color=BLUE):
    """Đường tròn mặt nước cắt bi: phần trước liền, phần sau đứt."""
    r = r_cut(h)
    g = VGroup()
    if r < 1e-3:
        return g
    k = cam.view_dir
    ts = np.linspace(0, TAU, 241)
    pts3 = [np.array([r * np.cos(t), r * np.sin(t), h]) for t in ts]
    visf = [((p - BALL_C) @ k) > 0 for p in pts3]
    start = 0
    for i in range(1, len(ts) + 1):
        if i == len(ts) or visf[i] != visf[start]:
            seg = pts3[start:min(i + 1, len(ts))]
            if len(seg) >= 2:
                curve = VMobject().set_points_smoothly([cam.p(*q) for q in seg])
                if visf[start]:
                    curve.set_stroke(color, width=2.4)
                else:
                    curve.set_stroke(color, width=1.8, opacity=0.6)
                    L = sum(np.linalg.norm(cam.p(*b) - cam.p(*a)) for a, b in zip(seg[:-1], seg[1:]))
                    curve = DashedVMobject(curve, num_dashes=max(3, int(L / 0.18)), dashed_ratio=0.55)
                g.add(curve)
            start = i
    return g


def build_fig(cam, h, show_water=True):
    vis, hid = basin_edges(cam)
    glass = hull_poly(cam, BOT + TOP, fill_color=TEXT_SUB, fill_opacity=0.04, stroke_width=0)
    g = VGroup(glass, hid)
    if show_water and h > 1e-3:
        g.add(hull_poly(cam, water_pts(h), fill_color=BLUE_FILL, fill_opacity=0.30, stroke_width=0))
        g.add(Polygon(*cam.pts(surface_pts(h)), fill_color=BLUE_FILL, fill_opacity=0.32,
                      stroke_color=BLUE, stroke_width=2.0))
    ball = sphere_3d(cam, BALL_C, R_BALL, color=PURPLE, fill_color=PURPLE_FILL, fill_opacity=0.62,
                     show_equator=False)
    g.add(ball)
    if show_water and h > 1e-3:
        g.add(waterline(cam, h))
    g.add(vis)
    return g


def check_view(cam):
    pts = BOT + TOP
    P = [cam.p(*q) for q in pts]
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            assert np.linalg.norm(P[i] - P[j]) > 0.15, (i, j)


class ChauNuocVienBiScene(StudioMathScene):
    def construct(self):
        title = make_title("Chậu nước và viên bi")
        step = make_step_label("Đề bài")
        self.add(title, step)

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        # ================= HỒI 1: HOOK & TOÀN VĂN ĐỀ =================
        sz, pt = 27, 0.56
        p1 = make_paragraph([("b", "Câu 6."), T("Một chậu nước có lòng chậu dạng hình chóp cụt tứ giác đều"
                             " (đáy nhỏ ở dưới, đáy lớn ở trên), trong đó cạnh đáy nhỏ bằng"), M_(r"2\text{ dm}"),
                             T(", cạnh miệng chậu bằng"), M_(r"4\text{ dm}"), T("và chiều cao lòng chậu bằng"),
                             M_(r"2\text{ dm}."), ], text_size=sz, pitch=pt)
        p2 = make_paragraph([T("Người ta thả một viên bi sắt đặc hình cầu có bán kính"), M_(r"0{,}6\text{ dm}"),
                             T("vào chậu đang chứa sẵn một lượng nước thì viên bi nằm chạm đáy chậu và mực nước"
                               " trong chậu dâng lên ngập đúng"), M_(r"\tfrac{3}{4}"),
                             T("đường kính của viên bi theo phương thẳng đứng.")], text_size=sz, pitch=pt)
        p3 = make_paragraph([T("Sau đó, người ta mở một van nhỏ ở đáy chậu cho nước chảy đều ra ngoài với lưu lượng"
                               " không đổi"), M_(r"0{,}3\text{ dm}^3"), T("mỗi phút (viên bi vẫn giữ nguyên vị trí"
                               " chạm đáy chậu).")], text_size=sz, pitch=pt)
        p4 = make_paragraph([T("Biết thể tích của một chỏm cầu có bán kính mặt cầu"), M_("R"), T("và chiều cao"),
                             M_("h"), T("được tính theo công thức"),
                             M_(r"V = \pi h^2\bigl(R - \tfrac{h}{3}\bigr)."),
                             T("Tính tốc độ hạ xuống của mực nước trong chậu tại thời điểm mực nước có chiều cao"
                               " bằng bán kính của viên bi (đơn vị: cm/phút, làm tròn kết quả đến hàng phần trăm).")],
                            text_size=sz, pitch=pt)
        def stack(paras):
            top = Z2_STAGE[1] - 0.12
            for para in paras:
                para.shift([0, top - para.get_top()[1], 0])
                top = para.get_bottom()[1] - 0.4
            return VGroup(*paras)

        page1, page2 = stack([p1, p2]), stack([p3, p4])
        self.assert_layout_safe(page1, "vung2_3", "de_trang1")
        self.assert_layout_safe(page2, "vung2_3", "de_trang2")

        def focus(paras, keep):
            return AnimationGroup(*[p.animate.set_opacity(1.0 if p is keep else 0.28) for p in paras])

        step0 = make_step_label("Đề bài · trang 1/2")
        self.remove(step)
        step = step0
        self.add(step)
        self.speak("s1_1", smooth_write(page1, lag_ratio=0.03), max_anim=2.6, pause=0.32)
        self.speak("s1_2", focus([p1, p2], p1))
        self.speak("s1_3", focus([p1, p2], p2), pause=0.72)
        self.mark_qa("hoi1_de_trang1")
        self.speak("s1_4", FadeOut(page1, shift=UP * 0.3), new_step("Đề bài · trang 2/2"),
                   smooth_write(page2, lag_ratio=0.03), max_anim=2.6, pause=0.1)
        self.play(focus([p3, p4], p3), run_time=0.5)
        self.speak("s1_5", focus([p3, p4], p4), pause=0.72)
        self.mark_qa("hoi1_de_trang2")
        page = page2

        # ================= HỒI 2: DỰNG HÌNH =================
        SC = 1.06
        ORIG = np.array([-0.5, 1.45, 0.0])
        AZ0, EL0 = -58 * DEGREES, 22 * DEGREES
        for d in np.linspace(0, 14, 8):
            check_view(OrthoCamera3D(ORIG, SC, AZ0 + d * DEGREES, EL0))
        hT = ValueTracker(0.0)
        azT = ValueTracker(14 * DEGREES)

        def cam():
            return OrthoCamera3D(ORIG, SC, AZ0 + azT.get_value(), EL0)

        fig = always_redraw(lambda: build_fig(cam(), hT.get_value()))

        def dims():
            c = cam()
            g = VGroup()
            a, b = c.p(2, 2, 2), c.p(2, 2, 0)
            off = RIGHT * 0.42
            g.add(DoubleArrow(a + off, b + off, buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.15,
                              max_tip_length_to_length_ratio=0.1))
            g.add(DashedLine(c.p(1, 1, 0), b + off, color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7,
                             dash_length=0.08))
            g.add(DashedLine(a, a + off, color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7, dash_length=0.08))
            g.add(lab(r"2\text{ dm}", TEXT_SUB).next_to((a + b) / 2 + off, RIGHT, buff=0.1))
            m = (c.p(-2, 2, 2) + c.p(2, 2, 2)) / 2
            g.add(lab(r"4\text{ dm}", TEXT_SUB).next_to(m, UP, buff=0.12))
            m2 = (c.p(-1, -1, 0) + c.p(1, -1, 0)) / 2
            g.add(lab(r"2\text{ dm}", TEXT_SUB).next_to(m2, DOWN, buff=0.14))
            return g

        dim_g = always_redraw(dims)

        def h_marker():
            c = cam()
            h = hT.get_value()
            a, b = c.p(-1, -1, 0), c.p(-1, -1, h)
            off = LEFT * 0.05
            g = VGroup(DoubleArrow(a + off, b + off, buff=0, color=BLUE, stroke_width=2.4, tip_length=0.13,
                                   max_tip_length_to_length_ratio=0.3))
            g.add(lab("h", BLUE, 0.62).move_to(c.p(-1 - h / 4, -1 - h / 4, h / 2) + LEFT * 0.24))
            return g

        h_mark = always_redraw(h_marker)

        s1 = row(T("Chậu chóp cụt đều, đáy"), M_("2,"), T("miệng"), M_("4,"), T("cao"), M_(r"2\text{ dm}."))
        s2 = row(T("Bi bán kính"), M_(r"R = 0{,}6,"), T("nước ban đầu cao"), M_(r"0{,}9\text{ dm}.", BLUE))
        s3 = row(T("Nước chảy ra đều"), M_(r"0{,}3\text{ dm}^3"), T("mỗi phút."))
        g2 = layout_left_column([s1, s2, s3], top_y=-1.12, buff=0.3)
        q_box = make_box(VGroup(row(T("Tìm tốc độ hạ mực nước"), M_("h")),
                                row(T("khi"), M_(r"h = R = 0{,}6\text{ dm}"), T("(cm/phút)."))
                                ).arrange(DOWN, buff=0.16), border_color=TEAL)
        q_box.move_to([0, -4.75, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.add(fig)
        self.speak("s2_1", FadeOut(page, shift=UP * 0.3), new_step("Tóm tắt · dựng hình"),
                   azT.animate.set_value(0.0), FadeIn(dim_g), smooth_write(s1), max_anim=2.2)
        self.speak("s2_2", hT.animate.set_value(H0), smooth_write(s2), max_anim=2.0)
        self.speak("s2_3", FadeIn(h_mark), smooth_write(s3))
        self.speak("s2_4", smooth_reveal(q_box), pause=0.72)
        self.assert_layout_safe(VGroup(build_fig(cam(), H0), dims()), "vung2", "hinh_3d")
        self.mark_qa("hoi2_dung_hinh")

        # ================= BƯỚC 1: MẶT CẮT DỌC =================
        c0 = cam()
        trap3 = [np.array(v, dtype=float) for v in ((-1, 0, 0), (1, 0, 0), (2, 0, 2), (-2, 0, 2))]
        sec3d = Polygon(*c0.pts(trap3), color=ORANGE, stroke_width=2.6, fill_color=ORANGE_FILL, fill_opacity=0.35)

        S2, Y0 = 1.4, 1.05

        def q2(x, z):
            return np.array([x * S2, Y0 + z * S2, 0.0])

        hs = H0
        trap2 = Polygon(q2(-1, 0), q2(1, 0), q2(2, 2), q2(-2, 2), color=INK, stroke_width=3.0,
                        fill_color=ORANGE_FILL, fill_opacity=0.18)
        wpoly = Polygon(q2(-1, 0), q2(1, 0), q2(1 + hs / 2, hs), q2(-1 - hs / 2, hs), stroke_width=0,
                        fill_color=BLUE_FILL, fill_opacity=0.45)
        circ = Circle(R_BALL * S2, color=PURPLE, stroke_width=3.0, fill_color=PURPLE_FILL,
                      fill_opacity=0.85).move_to(q2(0, R_BALL))
        wl = Line(q2(-1 - hs / 2, hs), q2(1 + hs / 2, hs), color=BLUE, stroke_width=3.0)
        dI = Dot(q2(0, R_BALL), radius=0.05, color=INK)
        lI = lab("I", INK, 0.55).next_to(dI, DL, buff=0.06)
        rc = r_cut(hs)
        seg_r = Line(q2(0, hs), q2(rc, hs), color=PURPLE, stroke_width=3.4)
        seg_IR = Line(q2(0, R_BALL), q2(rc, hs), color=INK, stroke_width=1.8)
        l_r = lab("r", PURPLE, 0.55).next_to(seg_r, UP, buff=0.06)
        l_R = lab("R", INK, 0.5).move_to((q2(0, R_BALL) + q2(rc, hs)) / 2 + DR * 0.16)
        axis = DashedLine(q2(0, 0), q2(0, 2), color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7,
                          dash_length=0.08)
        l_bot = lab("2", TEXT_SUB).next_to(Line(q2(-1, 0), q2(1, 0)), DOWN, buff=0.12)
        l_top = lab("4", TEXT_SUB).next_to(Line(q2(-2, 2), q2(2, 2)), UP, buff=0.12)
        hb = DoubleArrow(q2(-2.25, 0), q2(-2.25, hs), buff=0, color=BLUE, stroke_width=2.4, tip_length=0.13,
                         max_tip_length_to_length_ratio=0.3)
        hb_g = VGroup(DashedLine(q2(-1, 0), q2(-2.35, 0), color=TEXT_SUB, stroke_width=1.3, dash_length=0.07),
                      DashedLine(q2(-1 - hs / 2, hs), q2(-2.35, hs), color=TEXT_SUB, stroke_width=1.3,
                                 dash_length=0.07),
                      hb, lab("h", BLUE, 0.6).next_to(hb, LEFT, buff=0.08))
        l_a = lab("a(h) = 2 + h", ORANGE, 0.55).next_to(q2(1 + hs / 2, hs), RIGHT, buff=0.12)
        sec2 = VGroup(trap2, wpoly, circ, axis, wl, seg_IR, seg_r, dI, lI, l_r, l_R, l_bot, l_top, hb_g, l_a)
        self.assert_layout_safe(sec2, "vung2", "mat_cat_doc")

        a1 = row(T("Cạnh tiết diện tăng đều từ"), M_("2"), T("đến"), M_("4"))
        a2 = row(T("khi lên cao"), M_("2,"), T("nên"), M_(r"a(h) = 2 + h.", ORANGE))
        a3 = row(T("Tâm"), M_("I"), T("cao"), M_("R,"), T("mặt nước cắt bi theo đường tròn"))
        a3b = row(T("bán kính"), M_("r"), T("với"), M_(r"r^2 = R^2 - (h - R)^2 = 1{,}2h - h^2."))
        a4 = row(M_(r"r^2 = R^2 - (h - R)^2 = 1{,}2h - h^2."))
        g31 = col([a1, a2, a3, a3b], (a2, a3b))
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak("s3_1", FadeOut(g2), FadeOut(q_box), new_step("Bước 1 · Mặt cắt dọc"), FadeIn(sec3d),
                   max_anim=1.4, pause=0.1)
        trap_copy = sec3d.copy()
        self.play(FadeOut(fig), FadeOut(dim_g), FadeOut(h_mark), FadeOut(sec3d),
                  ReplacementTransform(trap_copy, trap2), run_time=1.0)
        self.play(FadeIn(VGroup(wpoly, circ, axis, wl, dI, lI, l_bot, l_top, hb_g)), run_time=0.7)
        self.speak("s3_2", Indicate(wl, color=ORANGE, scale_factor=1.0), smooth_reveal(l_a),
                   smooth_write(a1), smooth_write(a2), max_anim=1.8)
        self.speak("s3_3", Create(seg_IR), Create(seg_r), FadeIn(l_r), FadeIn(l_R),
                   smooth_write(a3), smooth_write(a3b), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: THỂ TÍCH NƯỚC =================
        b1 = row(T("Thể tích nước bằng phần chậu dưới mặt nước"))
        b1b = row(T("trừ đi chỏm cầu ngập trong nước."))
        b2 = row(M_(r"V(h) = \int_0^h (2 + x)^2\,dx - \pi h^2\left(R - \dfrac{h}{3}\right)"))
        b3 = row(M_(r"= \dfrac{(2 + h)^3 - 8}{3} - \pi h^2\left(0{,}6 - \dfrac{h}{3}\right).", BLUE))
        g32 = col([b1, b1b, b2, b3], (b3,), buff=0.26)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        self.speak("s3_4", FadeOut(sec2), FadeOut(g31), new_step("Bước 2 · Thể tích nước"),
                   FadeIn(fig), FadeIn(dim_g), FadeIn(h_mark), smooth_write(b1), smooth_write(b1b), max_anim=1.6)
        self.speak("s3_5", hT.animate(rate_func=there_and_back).set_value(1.25), smooth_write(b2), max_anim=1.6)
        self.speak("s3_6", smooth_write(b3), pause=0.72)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: MẶT THOÁNG =================
        c0 = cam()
        surf3 = Polygon(*c0.pts(surface_pts(H0)), color=BLUE, stroke_width=3.0, fill_color=BLUE_FILL,
                        fill_opacity=0.6)
        S3, YC = 1.05, 2.45

        def top_view(h):
            s = side(h) / 2
            mouth = Square(4 * S3, color=TEXT_SUB, stroke_width=1.6).move_to([0, YC, 0])
            mouth = DashedVMobject(mouth, num_dashes=60, dashed_ratio=0.5)
            bottom = DashedVMobject(Square(2 * S3, color=TEXT_SUB, stroke_width=1.3).move_to([0, YC, 0]),
                                    num_dashes=36, dashed_ratio=0.5).set_stroke(opacity=0.6)
            sq = Square(2 * s * S3, color=BLUE, stroke_width=3.0, fill_color=BLUE_FILL,
                        fill_opacity=0.6).move_to([0, YC, 0])
            hole = Circle(r_cut(h) * S3, color=PURPLE, stroke_width=3.0, fill_color=BG,
                          fill_opacity=1.0).move_to([0, YC, 0])
            rr = Line([0, YC, 0], [r_cut(h) * S3, YC, 0], color=PURPLE, stroke_width=3.0)
            l_rr = lab("r", PURPLE, 0.55).next_to(rr, UP, buff=0.05)
            ctr = Dot([0, YC, 0], radius=0.045, color=INK)
            l_s = lab("2 + h", BLUE, 0.6).next_to(sq, DOWN, buff=0.1)
            l_S = lab("S(h)", BLUE, 0.6).move_to([-s * S3 * 0.62, YC + s * S3 * 0.62, 0])
            return VGroup(mouth, bottom, sq, hole, rr, ctr, l_rr, l_s, l_S)

        tv = top_view(H0)
        self.assert_layout_safe(tv, "vung2", "mat_thoang")
        tv_dyn = always_redraw(lambda: top_view(hT.get_value()))

        c1 = row(T("Đạo hàm theo"), M_("h"), T("là diện tích mặt thoáng:"))
        c2 = row(M_(r"V'(h) = S(h) = (2 + h)^2 - \pi r^2", BLUE))
        c2b = row(M_(r"= (2 + h)^2 - \pi\bigl(1{,}2h - h^2\bigr).", BLUE))
        c3 = row(T("Đạo hàm theo thời gian"), M_("t"), T("(hàm hợp):"))
        c4 = row(M_(r"\dfrac{dV}{dt} = V'(h)\cdot\dfrac{dh}{dt} = -0{,}3."))
        g33 = col([c1, c2, c2b, c3, c4], (c2, c2b, c4), buff=0.22)
        self.assert_layout_safe(g33, "vung3", "buoc3")

        self.speak("s3_7", FadeOut(g32), new_step("Bước 3 · Mặt thoáng"), FadeIn(surf3), smooth_write(c1),
                   pause=0.1)
        sq_copy = surf3.copy()
        self.play(FadeOut(fig), FadeOut(dim_g), FadeOut(h_mark), FadeOut(surf3),
                  ReplacementTransform(sq_copy, tv[2]), run_time=1.0)
        self.speak("s3_8", FadeIn(VGroup(tv[0], tv[1], tv[3], tv[4], tv[5], tv[6], tv[7], tv[8])),
                   smooth_write(c2), smooth_write(c2b), max_anim=1.6)
        self.speak("s3_9", smooth_write(c3), smooth_write(c4), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: THAY SỐ =================
        d1 = row(T("Tại"), M_(r"h = 0{,}6"), T("thì"), M_(r"r = R = 0{,}6,"), T("nên"))
        d2 = row(M_(r"S(0{,}6) = 2{,}6^2 - 0{,}36\pi \approx 5{,}63."))
        d3 = row(M_(r"\dfrac{dh}{dt} = \dfrac{-0{,}3}{6{,}76 - 0{,}36\pi} \approx -0{,}0533\text{ dm}"),
                 T("mỗi phút."))
        d4 = row(T("Vậy mực nước hạ khoảng"), M_(r"0{,}53\text{ cm}", BLUE), T("mỗi phút."))
        g34 = col([d1, d2, d3, d4], (d2, d3), buff=0.26)
        self.assert_layout_safe(g34, "vung3", "buoc4")
        self.assert_layout_safe(top_view(H_STAR), "vung2", "mat_thoang_06")

        self.remove(*tv)
        self.add(tv_dyn)
        self.speak("s3_10", FadeOut(g33), new_step("Bước 4 · Thay số"),
                   hT.animate.set_value(H_STAR), smooth_write(d1), max_anim=2.0)
        self.speak("s3_11", smooth_write(d2))
        self.speak("s3_12", smooth_write(d3), smooth_write(d4), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi3_buoc4")

        # ================= HỒI 5: KHUNG TƯ DUY =================
        e1 = row(T("Lưu lượng"), M_("="), T("diện tích mặt thoáng"), M_(r"\times"), T("tốc độ hạ."))
        e2 = row(T("Mặt thoáng"), M_("="), T("tiết diện chậu trừ tiết diện bi"))
        e2b = row(T("ở đúng độ cao"), M_("h"), T("đang xét."))
        e3 = row(T("Dữ kiện"), M_(r"\tfrac{3}{4}"), T("đường kính chỉ cho mực nước ban đầu."))
        g4 = col([e1, e2, e2b, e3], (e2b,), buff=0.3)
        self.assert_layout_safe(g4, "vung3", "tong_ket")
        self.speak("s4_1", FadeOut(g34), FadeOut(tv_dyn), new_step("Khung tư duy"),
                   FadeIn(fig), FadeIn(dim_g), FadeIn(h_mark), smooth_write(e1), max_anim=1.8)
        self.speak("s4_2", smooth_write(e2), smooth_write(e2b))
        self.speak("s4_3", smooth_write(e3), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: ĐÁP ÁN & CTA =================
        ans = make_box(row(T("Đáp số:", INK), M_(r"\approx 0{,}53\text{ cm}"), T("mỗi phút.")),
                       border_color=ANS_BORDER, fill_color=ANS_BG)
        ans.move_to([0, -2.6, 0])
        cta = make_inline_row([T("Theo dõi Ga Toán Học để luyện thêm mỗi ngày.", TEXT_SUB)], text_size=26)
        cta.move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s5_1", FadeOut(g4), new_step("Đáp số"), smooth_reveal(ans), pause=0.32)
        self.speak("s5_2", smooth_reveal(cta), pause=0.9)
        self.mark_qa("hoi6_dap_an")
