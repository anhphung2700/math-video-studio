from manim import *
from studio_core import *
import numpy as np

# (id, nhịp nghỉ, lời thoại). build.py chỉ cần (id, lời thoại) nên SEGMENTS suy ra từ SEGMENTS_P.
SEGMENTS_P = [
    ("01", 0.25, "Thả viên bi sắt vào chậu nước hình chóp cụt, rồi mở van đáy cho nước chảy đều ra ngoài."),
    ("02", 0.60, "Mực nước hạ xuống nhanh hay chậm tại đúng thời điểm nước ngang tâm viên bi? Cùng giải cực gọn nhé."),
    ("03", 0.25, "Lòng chậu là hình chóp cụt tứ giác đều, đáy nhỏ hai đề-xi-mét, miệng bốn và cao hai đề-xi-mét."),
    ("04", 0.25, "Viên bi sắt bán kính không phẩy sáu đề-xi-mét chạm đáy, nước dâng ngập ba phần tư đường kính là không phẩy chín."),
    ("05", 0.25, "Mở van đáy cho nước chảy đều ra ngoài với lưu lượng không đổi không phẩy ba đề-xi-mét khối trên phút."),
    ("06", 0.60, "Mực nước ban đầu không phẩy chín lớn hơn không phẩy sáu, nên chắc chắn sẽ hạ qua mức bán kính viên bi."),
    ("07", 0.25, "Nhiều bạn hay vội tính lượng nước ban đầu, nhưng bài này hoàn toàn không cần tính thời gian chảy."),
    ("08", 0.25, "Vì lưu lượng chảy không đổi, ta chỉ cần viết thể tích nước theo độ cao mực nước hát."),
    ("09", 0.60, "Sau đó đạo hàm hai vế theo biến thời gian tê, để rút trực tiếp tốc độ hạ mực nước."),
    ("10", 0.25, "Bước một, tìm cạnh hình vuông mặt nước ở độ cao hát bất kỳ từ đáy chậu."),
    ("11", 0.25, "Cắt dọc chậu được hình thang cân đáy nhỏ hai, đáy lớn bốn và chiều cao hai đề-xi-mét."),
    ("12", 0.25, "Hạ hai đường cao ta thấy mỗi bên mở rộng thêm một đề-xi-mét, nên theo Ta-lét ở độ cao hát loe ra hát trên hai."),
    ("13", 0.60, "Cộng hai bên lại, cạnh mặt nước là hai cộng hát, nên diện tích thiết diện chậu là hai cộng hát tất cả bình."),
    ("14", 0.25, "Bước hai, ta biểu diễn thể tích nước trong chậu bằng thể tích lòng chậu trừ đi phần viên bi bị ngập."),
    ("15", 0.25, "Phần chậu từ đáy đến độ cao hát là chóp cụt, rút gọn rất đẹp thành hai cộng hát mũ ba trừ tám tất cả chia ba."),
    ("16", 0.25, "Phần viên bi chìm dưới nước là chỏm cầu cao hát, đề đã cho công thức là pi e-rờ hát bình trừ pi trên ba hát mũ ba."),
    ("17", 0.60, "Lấy hai biểu thức này trừ cho nhau, ta có ngay hàm thể tích nước vê theo hát."),
    ("18", 0.25, "Bây giờ đạo hàm vê theo hát, ta được hai cộng hát tất cả bình trừ pi nhân hai e-rờ hát trừ hát bình."),
    ("19", 0.25, "Thật tuyệt vời, đây chính là diện tích hình vuông mặt nước trừ đi diện tích hình tròn cắt viên bi, tức mặt thoáng của nước."),
    ("20", 0.25, "Do nước chảy ra không phẩy ba đề-xi-mét khối mỗi phút, nên vê phẩy theo tê bằng trừ không phẩy ba."),
    ("21", 0.60, "Vậy tốc độ hạ mực nước luôn bằng lưu lượng không phẩy ba, chia cho diện tích mặt thoáng tại đúng độ cao đó."),
    ("22", 0.25, "Bước ba, thay hát bằng bán kính không phẩy sáu, lúc này mặt nước đi đúng qua tâm viên bi."),
    ("23", 0.25, "Cạnh mặt nước bằng hai phẩy sáu đề-xi-mét, còn thiết diện bi là đường tròn lớn bán kính không phẩy sáu."),
    ("24", 0.25, "Diện tích mặt thoáng bằng sáu phẩy bảy mươi sáu trừ không phẩy ba mươi sáu pi đề-xi-mét vuông."),
    ("25", 0.25, "Lấy không phẩy ba chia cho diện tích này, ta thu được xấp xỉ không phẩy không năm ba ba đề-xi-mét trên phút."),
    ("26", 0.60, "Cẩn thận bẫy đề bài hỏi xen-ti-mét trên phút, nhân mười và làm tròn hai chữ số ta được không phẩy năm mươi ba."),
    ("27", 0.25, "Tóm gọn ba bước xử lý mọi bài toán xả nước có vật chìm như sau."),
    ("28", 0.25, "Một là tìm mặt thoáng theo chiều cao, hai là lấy lưu lượng chia đúng cho diện tích mặt thoáng."),
    ("29", 0.60, "Ba là thay chiều cao yêu cầu và luôn kiểm tra kỹ bẫy đổi đơn vị ở bước cuối."),
    ("30", 0.60, "Đáp án cuối cùng là không phẩy năm mươi ba xen-ti-mét trên phút. Nhấn theo dõi kênh để học thêm nhiều bài toán hay nhé."),
]
SEGMENTS = [(i, t) for i, _, t in SEGMENTS_P]
PAUSES = {i: p for i, p, _ in SEGMENTS_P}

INK = TEXT_MAIN
R_BALL = 0.6
SIZE = 27  # cỡ chữ dòng Vùng 3


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=SIZE):
    return make_inline_row(list(parts), text_size=size)


# --------------------------------------------------------------------------- #
# Hình học dùng chung
# --------------------------------------------------------------------------- #
def proj3d(x, y, z):
    return np.array([-0.25 + 0.95 * (x + 0.42 * y), 1.35 + 0.95 * (z + 0.34 * y), 0.0])


def r_cut(h):
    return float(np.sqrt(max(0.0, 2 * R_BALL * h - h * h)))


def lab(s, color=INK, scale=0.62):
    m = MathTex(s, color=color).scale(scale)
    m.set_stroke(BG, width=5, background=True)
    return m


def shade(m, a):
    """Nhân độ mờ của mọi thành phần với a (dùng cho hình động có tracker hiện/ẩn)."""
    if a >= 0.999:
        return m
    for s in m.family_members_with_points():
        s.set_fill(opacity=float(s.get_fill_opacity()) * a)
        s.set_stroke(opacity=float(s.get_stroke_opacity()) * a)
        s.set_stroke(opacity=float(s.get_stroke_opacity(background=True)) * a, background=True)
    return m


def poly(pts, fill=BLUE_FILL, op=0.38, stroke=0):
    return Polygon(*pts, fill_color=fill, fill_opacity=op, stroke_width=stroke)


def smooth_line(pts, color, width=2.6, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return m


def make_ball(center, radius):
    """Viên bi khối 3D: các vòng tròn đồng tâm chuyển sắc đậm-nhạt + đốm sáng specular trên-trái."""
    dark = ManimColor("#9A3412")
    light = ManimColor("#FED7AA")
    g = VGroup()
    n = 16
    for i in range(n):
        f = i / (n - 1)
        c = interpolate_color(dark, light, f ** 0.85)
        r = radius * (1 - 0.80 * f ** 0.9)
        off = np.array([-0.30, 0.30, 0]) * radius * f
        g.add(Circle(radius=r, fill_color=c, fill_opacity=1, stroke_width=0).move_to(center + off))
    g.add(Circle(radius=radius, fill_opacity=0, stroke_color=ORANGE, stroke_width=2.2).move_to(center))
    hl = center + np.array([-0.30, 0.32, 0]) * radius
    g.add(Ellipse(width=radius * 0.62, height=radius * 0.40, fill_color=WHITE, fill_opacity=0.30,
                  stroke_width=0).rotate(0.6).move_to(hl))
    g.add(Ellipse(width=radius * 0.30, height=radius * 0.18, fill_color=WHITE, fill_opacity=0.85,
                  stroke_width=0).rotate(0.6).move_to(hl))
    return g


class TocDoHaMucNuocScene(StudioMathScene):
    def sp(self, seg, *anims, **kw):
        kw.setdefault("pause", PAUSES[seg])
        self.speak(seg, *anims, **kw)

    def construct(self):
        # ============================================================== #
        #  A. HỆ 3D AXONOMETRIC
        # ============================================================== #
        A, B, C, D = (-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)
        A2, B2, C2, D2 = (-2, -2, 2), (2, -2, 2), (2, 2, 2), (-2, 2, 2)
        pr = proj3d
        H = ValueTracker(0.0)  # h_tracker (3D)

        def vis_edge(p, q):
            return Line(pr(*p), pr(*q), color=BLUE, stroke_width=2.6)

        def hid_edge(p, q):
            return DashedLine(pr(*p), pr(*q), color=BLUE, stroke_width=2.2, stroke_opacity=0.45,
                              dash_length=0.12, dashed_ratio=0.55)

        pot_vis = VGroup(*[vis_edge(p, q) for p, q in
                           [(A2, B2), (B2, C2), (C2, D2), (D2, A2), (A, B), (B, C), (A, A2), (B, B2), (C, C2)]])
        pot_hid = VGroup(*[hid_edge(p, q) for p, q in [(A, D), (D, C), (D, D2)]])
        pot_vis.set_z_index(6)
        pot_hid.set_z_index(0)
        pot3d = VGroup(pot_hid, pot_vis)

        O_scr = pr(0, 0, 0)
        ball_c = pr(0, 0, R_BALL)
        ball3d = make_ball(ball_c, 0.57)
        ball3d.set_z_index(2)

        def wc(h):
            u = 1 + 0.5 * h
            return (pr(-u, -u, h), pr(u, -u, h), pr(u, u, h), pr(-u, u, h))

        def surf_build():
            h = H.get_value()
            if h < 0.004:
                return VMobject()
            Aw, Bw, Cw, Dw = wc(h)
            return poly([Aw, Bw, Cw, Dw], BLUE_FILL, 0.26)

        def back_build():
            h = H.get_value()
            if h < 0.004:
                return VMobject()
            Aw, Bw, Cw, Dw = wc(h)
            g = VGroup(DashedLine(Aw, Dw, color=BLUE, stroke_width=2, stroke_opacity=0.6, dash_length=0.1),
                       DashedLine(Dw, Cw, color=BLUE, stroke_width=2, stroke_opacity=0.6, dash_length=0.1))
            return g

        def front_build():
            h = H.get_value()
            if h < 0.004:
                return VMobject()
            Aw, Bw, Cw, Dw = wc(h)
            a, b, c = pr(*A), pr(*B), pr(*C)
            return VGroup(poly([a, b, Bw, Aw], BLUE_FILL, 0.38), poly([b, c, Cw, Bw], BLUE_FILL, 0.38))

        def edge_build():
            h = H.get_value()
            if h < 0.004:
                return VMobject()
            Aw, Bw, Cw, Dw = wc(h)
            return VGroup(Line(Aw, Bw, color=BLUE, stroke_width=2.4), Line(Bw, Cw, color=BLUE, stroke_width=2.4))

        def circ_pts(h, t0, t1, n=60):
            r = r_cut(h)
            return [pr(r * np.cos(t), r * np.sin(t), h) for t in np.linspace(t0, t1, n)]

        def curve_front_build():
            h = H.get_value()
            if h < 0.02 or h > 1.19:
                return VMobject()
            return smooth_line(circ_pts(h, np.pi, 2 * np.pi), BLUE, 2.6)

        def curve_back_build():
            h = H.get_value()
            if h < 0.02 or h > 1.19:
                return VMobject()
            return DashedVMobject(smooth_line(circ_pts(h, 0, np.pi), BLUE, 2.0, 0.6), num_dashes=14, dashed_ratio=0.55)

        def sub_build():
            """Phần viên bi chìm: miền giữa nửa trước đường giao và cung dưới của hình tròn bi."""
            h = H.get_value()
            if h < 0.02 or h > 1.19:
                return VMobject()
            front = circ_pts(h, 2 * np.pi, np.pi)  # phải -> trái qua phía trước
            ang = lambda p: float(np.arctan2(p[1] - ball_c[1], p[0] - ball_c[0])) % (2 * np.pi)
            a_l, a_r = ang(front[-1]), ang(front[0])
            if a_r < a_l:
                a_r += 2 * np.pi
            arc = [ball_c + 0.57 * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(a_l, a_r, 50)]
            return poly(front + arc, BLUE, 0.30)

        w_surf = always_redraw(surf_build).set_z_index(1)
        w_back = always_redraw(back_build).set_z_index(1)
        w_front = always_redraw(front_build).set_z_index(1.2)
        w_edge = always_redraw(edge_build).set_z_index(5)
        w_sub = always_redraw(sub_build).set_z_index(3)
        w_cf = always_redraw(curve_front_build).set_z_index(4)
        w_cb = always_redraw(curve_back_build).set_z_index(3.5)
        dyn3d = [w_surf, w_back, w_front, w_edge, w_sub, w_cf, w_cb]
        water3d = VGroup(*dyn3d)

        # nhãn kích thước 3D
        dim4 = dimension_brace(pr(*D2), pr(*C2), r"4\text{ dm}", offset=0.34, color=TEXT_SUB, font_size=30)
        pa_, pb_ = pr(*A), pr(*B)
        y_d = pa_[1] - 0.34
        dim2b = VGroup(
            Line(pa_ + np.array([0, -0.06, 0]), [pa_[0], y_d - 0.08, 0], color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7),
            Line(pb_ + np.array([0, -0.06, 0]), [pb_[0], y_d - 0.08, 0], color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7),
            DoubleArrow([pa_[0], y_d, 0], [pb_[0], y_d, 0], buff=0, color=TEXT_SUB, stroke_width=2, tip_length=0.15,
                        max_tip_length_to_length_ratio=0.3),
            lab(r"2\text{ dm}", TEXT_SUB, 0.6).move_to([-0.86, y_d, 0]),
        )
        yb, yt = pr(*C)[1], pr(*C2)[1]
        xh = 2.95
        dim_h = VGroup(
            Line([pr(*C)[0] + 0.1, yb, 0], [xh + 0.12, yb, 0], color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7),
            Line([pr(*C2)[0] + 0.1, yt, 0], [xh + 0.12, yt, 0], color=TEXT_SUB, stroke_width=1.4, stroke_opacity=0.7),
            DoubleArrow([xh, yb, 0], [xh, yt, 0], buff=0, color=TEXT_SUB, stroke_width=2, tip_length=0.15,
                        max_tip_length_to_length_ratio=0.3),
        )
        dim_h_lab = lab(r"2\text{ dm}", TEXT_SUB, 0.72).move_to([xh + 0.52, (yb + yt) / 2, 0])
        dims3d = VGroup(dim4, dim2b, dim_h, dim_h_lab)

        # R và h0
        rad_line = Line(ball_c, ball_c + np.array([-0.57, 0, 0]), color=ORANGE, stroke_width=3)
        rad_dot = Dot(ball_c, radius=0.05, color=ORANGE)
        rad_lab = lab(r"R=0{,}6\text{ dm}", ORANGE, 0.55).move_to([-1.78, 2.34, 0])
        rad_lead = Line(ball_c + np.array([-0.57, 0, 0]), [-1.15, 2.2, 0], color=ORANGE, stroke_width=2)
        r3d = VGroup(rad_line, rad_dot, rad_lead, rad_lab).set_z_index(7)

        Aw9 = wc(0.9)[0]
        h0_line = DashedLine(Aw9 + np.array([-0.05, 0, 0]), [-3.18, Aw9[1], 0], color=PURPLE, stroke_width=2,
                             dash_length=0.1)
        h0_lab = lab(r"h_0=0{,}9\text{ dm}", PURPLE, 0.58).move_to([-3.2, Aw9[1] - 0.3, 0])
        h0_grp = VGroup(h0_line, h0_lab).set_z_index(7)

        # van + dòng nước
        valve = VGroup(
            Line(O_scr, O_scr + np.array([0, -0.78, 0]), color=PURPLE, stroke_width=3),
            Rectangle(width=0.34, height=0.2, fill_color="#FFFFFF", fill_opacity=1, stroke_color=PURPLE,
                      stroke_width=2.4).move_to(O_scr + np.array([0, -0.93, 0])),
        )
        stream_pts = [O_scr + np.array([0, -1.12 - 0.13 * i, 0]) for i in range(6)]
        stream = VGroup(*[Line(p, p + np.array([0, -0.07, 0]), color=PURPLE, stroke_width=3.2) for p in stream_pts])
        q_lab = row(T("0,3 dm³/phút", PURPLE), size=22).move_to(O_scr + np.array([1.5, -1.65, 0]))
        q_lab.set_stroke(BG, width=5, background=True)
        flow3d = VGroup(valve, stream, q_lab).set_z_index(7)

        # ============================================================== #
        #  B. MẶT CẮT 2D (morph tracker Mt: 0 = sân khấu lớn, 1 = nửa trái)
        # ============================================================== #
        Hh = ValueTracker(0.9)   # h2d_tracker
        Mt = ValueTracker(0.0)
        V2 = ValueTracker(0.0)   # hiện/ẩn toàn mặt cắt
        SV = ValueTracker(0.0)   # lát dh
        WV = ValueTracker(0.0)   # nhấn miền nước chóp cụt
        CV = ValueTracker(0.0)   # chỏm cầu cam
        TV = ValueTracker(0.0)   # mặt thoáng nhìn từ trên
        RV = ValueTracker(0.0)   # mũi tên bán kính + nhãn cạnh
        HV = ValueTracker(0.0)   # tia h, h/2 Ta-lét động
        ZV = ValueTracker(0.0)   # nét ngang qua tâm

        def P2(x, z):
            m = Mt.get_value()
            s = 1.15 + (0.85 - 1.15) * m
            return np.array([-1.75 * m + s * x, 1.35 + 0.10 * m + s * z, 0.0])

        def s2():
            return 1.15 + (0.85 - 1.15) * Mt.get_value()

        def uw(h):
            return 1 + 0.5 * h

        def trap_build():
            v = V2.get_value()
            g = VGroup(
                Line(P2(-1, 0), P2(1, 0), color=BLUE, stroke_width=3.4),
                Line(P2(-1, 0), P2(-2, 2), color=BLUE, stroke_width=3.4),
                Line(P2(1, 0), P2(2, 2), color=BLUE, stroke_width=3.4),
                Line(P2(-2, 2), P2(2, 2), color=BLUE, stroke_width=1.6, stroke_opacity=0.5),
            )
            return shade(g, v)

        def water2_build():
            h, v = Hh.get_value(), V2.get_value()
            u = uw(h)
            return shade(poly([P2(-1, 0), P2(1, 0), P2(u, h), P2(-u, h)], BLUE_FILL, 0.38), v)

        def waterhi_build():
            h, v = Hh.get_value(), V2.get_value() * WV.get_value()
            u = uw(h)
            return shade(poly([P2(-1, 0), P2(1, 0), P2(u, h), P2(-u, h)], BLUE_FILL, 0.55), v)

        def slice_build():
            h, v = Hh.get_value(), V2.get_value() * SV.get_value()
            h1 = h - 0.12
            return shade(poly([P2(-uw(h1), h1), P2(uw(h1), h1), P2(uw(h), h), P2(-uw(h), h)],
                              PURPLE, 0.85), v)

        def ball2_build():
            v = V2.get_value()
            c = P2(0, R_BALL)
            return shade(Circle(radius=0.6 * s2(), fill_color="#FDE6D0", fill_opacity=1, stroke_color=ORANGE,
                                stroke_width=3.2).move_to(c), v)

        def cap_build():
            h, v = Hh.get_value(), V2.get_value() * CV.get_value()
            cosa = float(np.clip(1 - h / R_BALL, -1, 1))
            al = float(np.arccos(cosa))
            c = P2(0, R_BALL)
            r = 0.6 * s2()
            pts = [c + r * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(-np.pi / 2 - al, -np.pi / 2 + al, 70)]
            return shade(poly(pts, ORANGE_FILL, 0.95), v)

        def wline_build():
            h, v = Hh.get_value(), V2.get_value()
            u = uw(h)
            return shade(Line(P2(-u, h), P2(u, h), color=BLUE, stroke_width=2.6 + 1.6 * ZV.get_value()), v)

        def thalet_build():
            """Tia động: đoạn h (đứng) và h/2 (ngang) trượt theo h2d_tracker."""
            h, v = Hh.get_value(), V2.get_value() * HV.get_value()
            g = VGroup(
                Line(P2(1, 0), P2(1, h), color=PURPLE, stroke_width=3.4),
                Line(P2(1, h), P2(1 + h / 2, h), color=ORANGE, stroke_width=4.2),
                Dot(P2(1, h), radius=0.05, color=PURPLE),
            )
            return shade(g, v)

        def thalet_lab_build():
            h, v = Hh.get_value(), V2.get_value() * HV.get_value()
            g = VGroup(lab("h", PURPLE, 0.62).move_to(P2(0.82, h / 2)),
                       lab(r"\tfrac{h}{2}", ORANGE, 0.62).move_to(P2(1 + h / 4, h) + np.array([0.06, 0.3, 0])))
            return shade(g, v)

        d_trap = always_redraw(trap_build).set_z_index(3)
        d_water = always_redraw(water2_build).set_z_index(1)
        d_wh = always_redraw(waterhi_build).set_z_index(1.1)
        d_slice = always_redraw(slice_build).set_z_index(1.3)
        d_ball = always_redraw(ball2_build).set_z_index(2)
        d_cap = always_redraw(cap_build).set_z_index(2.4)
        d_wline = always_redraw(wline_build).set_z_index(3.2)
        d_tl = always_redraw(thalet_build).set_z_index(3.3)
        d_tll = always_redraw(thalet_lab_build).set_z_index(3.4)
        dyn2d = [d_trap, d_water, d_wh, d_slice, d_ball, d_cap, d_wline, d_tl, d_tll]
        sec2d = VGroup(*dyn2d)

        # ---- nhãn tĩnh của mặt cắt ở vị trí lớn (Mt = 0) ----
        p0 = lambda x, z: np.array([1.15 * x, 1.35 + 1.15 * z, 0.0])
        sec_dim_b = dimension_brace(p0(-1, 0), p0(1, 0), "2", offset=-0.36, color=TEXT_SUB, font_size=30)
        sec_dim_t = dimension_brace(p0(-2, 2), p0(2, 2), "4", offset=0.36, color=TEXT_SUB, font_size=30)
        sec_dim_h = dimension_brace(np.array([2.3, 1.35, 0]), np.array([2.3, 3.65, 0]), "2", offset=-0.62,
                                    color=TEXT_SUB, font_size=30)
        sec_dims = VGroup(sec_dim_b, sec_dim_t, sec_dim_h)
        sec_dims.set_z_index(6)

        # Bước 1: hai đường cao + tam giác vuông + nhãn 1, 2
        alt_l = DashedLine(p0(-1, 0), p0(-1, 2), color=TEXT_SUB, stroke_width=2.2, dash_length=0.12)
        alt_r = DashedLine(p0(1, 0), p0(1, 2), color=TEXT_SUB, stroke_width=2.2, dash_length=0.12)
        tri = poly([p0(1, 0), p0(2, 2), p0(1, 2)], BLUE_FILL, 0.30)
        tri_ang = studio_right_angle(Line(p0(1, 2), p0(2, 2)), alt_r, length=0.2)
        lab_base1 = lab("1", BLUE, 0.7).move_to(p0(1.52, 1.72))
        lab_h2 = lab("2", TEXT_SUB, 0.7).move_to(p0(0.8, 1.55) + np.array([0.0, 0.0, 0]))
        step1_static = VGroup(tri, alt_l, alt_r, tri_ang, lab_base1, lab_h2).set_z_index(3.1)

        # nhãn bán kính trên mặt cắt (Hồi 3)
        dh_lab = lab("dh", PURPLE, 0.7).move_to(p0(uw(0.9) + 0.30, 0.84))

        # ---- Mặt thoáng nhìn từ trên (nửa phải) ----
        TC = np.array([1.95, 2.45, 0.0])
        SC = 0.85

        def top_sq_build():
            h, v = Hh.get_value(), TV.get_value()
            side = (2 + h) * SC
            return shade(Square(side_length=side, fill_color=BLUE_FILL, fill_opacity=0.55,
                                stroke_color=BLUE, stroke_width=3).move_to(TC), v)

        def top_ci_build():
            h, v = Hh.get_value(), TV.get_value()
            r = max(r_cut(h) * SC, 0.01)
            return shade(Circle(radius=r, fill_color=ORANGE_FILL, fill_opacity=0.85, stroke_color=ORANGE,
                                stroke_width=3).move_to(TC), v)

        def top_rad_build():
            h, v = Hh.get_value(), TV.get_value() * RV.get_value()
            r = r_cut(h) * SC
            ar = Arrow(TC, TC + np.array([r, 0, 0]), buff=0, color=ORANGE, stroke_width=4, tip_length=0.16,
                       max_tip_length_to_length_ratio=0.35)
            lb = lab("0{,}6", ORANGE, 0.55).move_to(TC + np.array([r + 0.3, 0.0, 0]))
            return shade(VGroup(ar, lb), v)

        def top_side_build():
            h, v = Hh.get_value(), TV.get_value() * RV.get_value()
            side = (2 + h) * SC
            y = TC[1] + side / 2 + 0.17
            g = VGroup(DoubleArrow([TC[0] - side / 2, y, 0], [TC[0] + side / 2, y, 0], buff=0, color=BLUE,
                                   stroke_width=2.2, tip_length=0.14, max_tip_length_to_length_ratio=0.3),
                       lab(r"2{,}6\text{ dm}", BLUE, 0.6).move_to([TC[0], 3.85, 0]))
            return shade(g, v)

        d_tsq = always_redraw(top_sq_build).set_z_index(1)
        d_tci = always_redraw(top_ci_build).set_z_index(2)
        d_trad = always_redraw(top_rad_build).set_z_index(3)
        d_tside = always_redraw(top_side_build).set_z_index(3)
        topview = VGroup(d_tsq, d_tci, d_trad, d_tside)
        dyn_top = [d_tsq, d_tci, d_trad, d_tside]

        cap_l1 = row(T("Mặt cắt dọc", TEXT_SUB), size=20).move_to([-1.75, 0.92, 0])
        cap_r1 = row(T("Mặt thoáng (nhìn từ trên xuống)", TEXT_SUB), size=20).move_to([1.95, 0.92, 0])
        cap_l2 = row(T("Mặt cắt dọc", TEXT_SUB), M_(r"(h=0{,}6\text{ dm})", TEXT_SUB), size=19
                     ).move_to([-1.75, 0.92, 0])
        cap_r2 = row(T("Mặt thoáng tại", TEXT_SUB), M_(r"h=0{,}6\text{ dm}", TEXT_SUB), size=19
                     ).move_to([1.95, 0.92, 0])

        # ============================================================== #
        #  Tiêu đề & dải tóm tắt
        # ============================================================== #
        title = make_title("Tốc Độ Hạ Mực Nước", "Trong Chậu")
        strip = make_strip_summary([T("Đáy 2–4 dm  |  Cao 2 dm  |  Bi R = 0,6 dm  |  Xả 0,3 dm³/phút", TEXT_SUB)])
        self.add(title)
        self.add(pot3d, water3d)

        # ================================================================ #
        #  HỒI 1: MỞ ĐẦU
        # ================================================================ #
        self.sp("01", Succession(
            Create(pot3d, lag_ratio=0.15, run_time=1.3),
            FadeIn(ball3d, shift=DOWN * 0.6, run_time=0.9),
            H.animate(run_time=1.2).set_value(0.9)), max_anim=4.4)
        q1 = VGroup(row(T("Tìm tốc độ hạ mực nước", INK), size=30),
                    row(T("khi", INK), M_("h = R", TEAL), T("(cm/phút)?", INK), size=30)).arrange(DOWN, buff=0.18)
        q_box = make_box(q1, border_color=TEAL)
        q_box.move_to([0, -2.6, 0])
        cta1 = row(T("Theo dõi từng bước giải nhé!", TEAL), size=28).move_to([0, -6.8, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        self.assert_layout_safe(cta1, "vung4", "cta1")
        self.sp("02", FadeIn(q_box), FadeIn(cta1))
        self.mark_qa("hoi1_mo_dau")

        # ================================================================ #
        #  HỒI 2: ĐỌC HIỂU
        # ================================================================ #
        r1 = row(T("• Chóp cụt đều: đáy 2 dm, miệng 4 dm, cao 2 dm"))
        r2 = row(T("• Viên bi:"), M_(r"R=0{,}6\text{ dm}", ORANGE), T(", mực nước đầu"), M_(r"h_0=0{,}9\text{ dm}", PURPLE))
        r3 = row(T("• Van xả đều:"), M_(r"Q=0{,}3", PURPLE), T("dm³/phút", PURPLE))
        g2 = layout_left_column([r1, r2, r3], top_y=-1.18, buff=0.28)
        self.assert_layout_safe(g2, "vung3", "hoi2")
        self.sp("03", FadeOut(q_box), FadeOut(cta1), FadeIn(dims3d), FadeIn(r1))
        self.sp("04", FadeIn(r3d), FadeIn(h0_grp), pulse(ball3d), FadeIn(r2))
        self.sp("05", FadeIn(flow3d), H.animate.set_value(0.78), FadeIn(r3))
        q2 = VGroup(row(T("Tính tốc độ hạ mực nước"), M_(r"|h'(t)|", TEAL), size=28),
                    row(T("khi"), M_(r"h=0{,}6\text{ dm}", TEAL), T("(cm/phút)"), size=28)).arrange(DOWN, buff=0.16)
        q2_box = make_box(q2, border_color=TEAL)
        q2_box.move_to([0, -4.5, 0])
        self.assert_layout_safe(q2_box, "vung3", "q2_box")
        self.sp("06", FadeIn(q2_box))
        self.mark_qa("hoi2_du_kien")

        # ================================================================ #
        #  HỒI 3: CHIẾN LƯỢC (3D -> mặt cắt 2D)
        # ================================================================ #
        for m in dyn3d:
            m.clear_updaters()
        out3d = VGroup(pot3d, ball3d, water3d, dims3d, r3d, h0_grp, flow3d)
        h3 = row(T("Chiến lược cốt lõi", TEAL), size=28)
        s1 = row(T("• Không tính lượng nước đầu, không cần thời gian chảy"), size=25)
        s2_ = row(T("• Viết hàm thể tích nước"), M_("V(h)"), T("theo chiều cao"), M_("h"))
        s3 = row(T("• Đạo hàm theo"), M_("t"), T(":"), M_(r"V'(t)=V'(h)\cdot h'(t)=-0{,}3", PURPLE))
        g3 = layout_left_column([h3, s1, s2_, s3], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g3, "vung3", "hoi3")
        self.add(sec2d)
        self.add(topview)
        self.sp("07", FadeOut(g2), FadeOut(q2_box), FadeOut(out3d), V2.animate.set_value(1.0),
                FadeIn(strip), FadeIn(h3), FadeIn(s1))
        self.sp("08", SV.animate.set_value(1.0), FadeIn(dh_lab), FadeIn(s2_))
        self.sp("09", pulse(dh_lab), FadeIn(s3))
        self.mark_qa("hoi3_chien_luoc")

        # ================================================================ #
        #  HỒI 4 - BƯỚC 1: cạnh mặt nước s(h)
        # ================================================================ #
        h41 = row(T("Bước 1: Tìm cạnh mặt nước", TEAL), M_("s(h)", TEAL), size=28)
        a1 = row(T("• Hình thang cân: đáy nhỏ 2, đáy lớn 4, cao 2"), size=25)
        a2 = row(T("• Ta-lét: mỗi bên mở rộng"), M_(r"\dfrac{h}{2}", ORANGE), T("(từ 1 ở cao 2)"), size=25)
        a3 = row(T("•"), M_(r"s(h)=2+2\cdot\dfrac{h}{2}=2+h\ \text{(dm)}", INK))
        a4 = row(T("• Thiết diện chậu:"), M_(r"S_1(h)=(2+h)^2", BLUE))
        g41 = layout_left_column([h41, a1, a2, a3, a4], top_y=-1.08, buff=0.2)
        self.assert_layout_safe(g41, "vung3", "buoc1")
        self.sp("10", FadeOut(g3), FadeOut(dh_lab), SV.animate.set_value(0.0), FadeIn(h41))
        self.sp("11", FadeIn(sec_dims), FadeIn(a1))
        h_path = Succession(Hh.animate(run_time=0.5).set_value(1.2), Hh.animate(run_time=0.6).set_value(0.75),
                            Hh.animate(run_time=0.4).set_value(0.9))
        self.sp("12", FadeOut(sec_dims), FadeIn(step1_static), HV.animate.set_value(1.0), h_path, FadeIn(a2),
                max_anim=3.2)
        s_edge = Line(p0(-uw(0.9), 0.9), p0(uw(0.9), 0.9), color=PURPLE, stroke_width=5).set_z_index(5)
        self.add(s_edge)
        self.sp("13", flash_edge(s_edge, PURPLE), FadeIn(a3), FadeIn(a4))
        self.mark_qa("hoi4_buoc1_canh_mat_nuoc")

        # ================================================================ #
        #  HỒI 4 - BƯỚC 2a: V(h)
        # ================================================================ #
        h42 = row(T("Bước 2: Lập hàm thể tích nước", TEAL), M_("V(h)", TEAL), size=28)
        b1 = row(T("Chậu:", BLUE), M_(r"V_1(h)=\dfrac{(2+h)^3-8}{3}", BLUE))
        b2 = row(T("Chỏm cầu:", ORANGE), M_(r"V_2(h)=\pi R h^2-\dfrac{\pi}{3}h^3", ORANGE))
        b3 = row(M_(r"V(h)=V_1-V_2=\dfrac{(2+h)^3-8}{3}-\pi R h^2+\dfrac{\pi}{3}h^3", INK))
        g42 = layout_left_column([h42, b1, b2, b3], top_y=-1.15, buff=0.3)
        self.assert_layout_safe(g42, "vung3", "buoc2a")
        self.sp("14", FadeOut(g41), FadeOut(step1_static), FadeOut(s_edge), HV.animate.set_value(0.0), FadeIn(h42))
        self.sp("15", WV.animate.set_value(1.0), FadeIn(b1))
        self.sp("16", CV.animate.set_value(1.0), FadeIn(b2))
        self.sp("17", flash_edge(d_cap, ORANGE), FadeIn(b3))
        self.mark_qa("hoi4_buoc2a_ham_the_tich")

        # ================================================================ #
        #  HỒI 4 - BƯỚC 2b: đạo hàm
        # ================================================================ #
        h43 = row(T("Đạo hàm theo biến thời gian", TEAL), M_("t", TEAL), size=28)
        c1 = row(M_(r"V'(h)=(2+h)^2-\pi\,(2Rh-h^2)", INK))
        c2 = row(M_(r"V'(h)=S_1(h)-S_2(h)=S(h)", BLUE), T("(mặt thoáng)", BLUE), size=26)
        c3 = row(M_(r"V'(t)=V'(h)\cdot h'(t)=-0{,}3", PURPLE))
        c4 = row(M_(r"|h'(t)|=\dfrac{0{,}3}{(2+h)^2-\pi\,(2Rh-h^2)}", PURPLE))
        g43 = layout_left_column([h43, c1, c2, c3, c4], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g43, "vung3", "buoc2b")
        self.sp("18", FadeOut(g42), WV.animate.set_value(0.0), CV.animate.set_value(0.0),
                Mt.animate.set_value(1.0), TV.animate.set_value(1.0), FadeIn(cap_l1), FadeIn(cap_r1),
                FadeIn(h43), FadeIn(c1), max_anim=2.2)
        self.sp("19", flash_edge(d_tsq, BLUE), flash_edge(d_tci, ORANGE), FadeIn(c2))
        self.sp("20", FadeIn(c3))
        self.sp("21", FadeIn(c4))
        self.mark_qa("hoi4_buoc2b_dao_ham")

        # ================================================================ #
        #  HỒI 4 - BƯỚC 3: thay số
        # ================================================================ #
        h44 = row(T("Bước 3: Tính tại", TEAL), M_(r"h=R=0{,}6\text{ dm}", TEAL), size=28)
        e1 = row(T("Cạnh"), M_(r"s=2{,}6\text{ dm}", BLUE), T(", bán kính cắt"), M_(r"r=R=0{,}6", ORANGE), T("dm"), size=25)
        e2 = row(T("Mặt thoáng:"), M_(r"S=2{,}6^2-\pi\cdot 0{,}6^2=6{,}76-0{,}36\pi", BLUE), T("(dm²)"), size=25)
        e3 = row(M_(r"v=\dfrac{0{,}3}{6{,}76-0{,}36\pi}\approx 0{,}0533", INK), T("(dm/phút)"))
        e4 = row(T("Đổi đơn vị (× 10):", PURPLE), M_(r"v\approx 0{,}53", PURPLE), T("(cm/phút)", PURPLE))
        g44 = layout_left_column([h44, e1, e2, e3, e4], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g44, "vung3", "buoc3")
        self.sp("22", FadeOut(g43), FadeOut(cap_l1), FadeOut(cap_r1), Hh.animate.set_value(0.6),
                ZV.animate.set_value(1.0), FadeIn(cap_l2), FadeIn(cap_r2), FadeIn(h44), max_anim=2.2)
        self.sp("23", RV.animate.set_value(1.0), FadeIn(e1))
        self.sp("24", FadeIn(e2))
        self.sp("25", FadeIn(e3))
        self.sp("26", Succession(FadeIn(e4), pulse(e4)))
        self.mark_qa("hoi4_buoc3_thay_so_bay")

        # ================================================================ #
        #  HỒI 5: TỔNG KẾT
        # ================================================================ #
        for m in dyn2d + dyn_top:
            m.clear_updaters()
        out2d = VGroup(*dyn2d, *dyn_top, cap_l2, cap_r2)
        # hình 3D đẹp nhất ở h = 0,6
        H.set_value(0.6)
        Aw6 = wc(0.6)
        static3 = VGroup(
            poly([pr(*A), pr(*B), Aw6[1], Aw6[0]], BLUE_FILL, 0.38).set_z_index(1.2),
            poly([pr(*B), pr(*C), Aw6[2], Aw6[1]], BLUE_FILL, 0.38).set_z_index(1.2),
            poly(list(Aw6), BLUE_FILL, 0.26).set_z_index(1),
            DashedLine(Aw6[0], Aw6[3], color=BLUE, stroke_width=2, stroke_opacity=0.6, dash_length=0.1).set_z_index(1),
            DashedLine(Aw6[3], Aw6[2], color=BLUE, stroke_width=2, stroke_opacity=0.6, dash_length=0.1).set_z_index(1),
            Line(Aw6[0], Aw6[1], color=BLUE, stroke_width=2.4).set_z_index(5),
            Line(Aw6[1], Aw6[2], color=BLUE, stroke_width=2.4).set_z_index(5),
            DashedVMobject(smooth_line(circ_pts(0.6, 0, np.pi), BLUE, 2.0, 0.6), num_dashes=14,
                           dashed_ratio=0.55).set_z_index(3.5),
            smooth_line(circ_pts(0.6, np.pi, 2 * np.pi), BLUE, 2.6).set_z_index(4),
            sub_build().set_z_index(3),
        )
        pot3d_b, ball3d_b = pot3d.copy(), ball3d.copy()
        v_arrow = Arrow([2.95, Aw6[2][1] + 0.55, 0], [2.95, Aw6[2][1] - 0.35, 0], buff=0, color=PURPLE,
                        stroke_width=5, tip_length=0.22).set_z_index(7)
        v_lab = lab("v", PURPLE, 0.8).move_to([3.3, Aw6[2][1] + 0.1, 0]).set_z_index(7)
        final3d = VGroup(pot3d_b, ball3d_b, static3, v_arrow, v_lab)

        t1 = row(T("1."), T("Tìm diện tích mặt thoáng"), M_(r"S(h)", BLUE), T("theo chiều cao"), M_("h"))
        t2 = row(T("2."), T("Tốc độ hạ"), M_(r"|h'|=\dfrac{Q}{S(h)}", PURPLE), T("(lưu lượng ÷ mặt thoáng)"), size=25)
        t3 = row(T("3."), T("Thay"), M_("h"), T("cần tìm, kiểm tra kỹ bẫy đổi đơn vị"))
        g5 = layout_left_column([t1, t2, t3], top_y=-1.4, buff=0.4)
        self.assert_layout_safe(g5, "vung3", "hoi5")
        self.sp("27", FadeOut(strip), FadeOut(g44), FadeOut(out2d), FadeIn(final3d), max_anim=2.0)
        self.sp("28", FadeIn(t1), FadeIn(t2))
        self.sp("29", FadeIn(t3))
        self.mark_qa("hoi5_tong_ket")

        # ================================================================ #
        #  HỒI 6: ĐÁP ÁN
        # ================================================================ #
        ans_row = row(T("Đáp án:", ANS_BORDER), M_(r"0{,}53", INK), T("cm/phút", INK), size=34)
        ans = make_box(VGroup(ans_row), fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -3.0, 0])
        cta2 = row(T("Nhấn theo dõi kênh để học thêm bài hay nhé!", TEAL), size=24).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.assert_layout_safe(cta2, "vung4", "cta2")
        self.sp("30", FadeOut(g5), FadeIn(ans), FadeIn(cta2), pulse(v_arrow))
        self.mark_qa("hoi6_dap_an")
