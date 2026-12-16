from manim import *
from studio_core import *
import numpy as np

# =========================================================================== #
# Bài: Tốc độ hạ mực nước trong chậu chóp cụt có viên bi cầu
# =========================================================================== #
SEGMENTS = [
    # --- Hồi 1
    ("s01", "Một chậu nước chóp cụt có viên bi sắt đặc đang mở van xả đáy."),
    ("s02", "Khi mực nước hạ đúng bằng bán kính bi, nước rút nhanh bao nhiêu?"),
    # --- Hồi 2a
    ("s03", "Chậu hình chóp cụt tứ giác đều, đáy nhỏ hai đề-xi-mét, miệng bốn đề-xi-mét."),
    ("s04", "Chiều cao lòng chậu đúng bằng hai đề-xi-mét."),
    ("s05", "Thả viên bi cầu đặc bán kính không phẩy sáu đề-xi-mét nằm chạm đáy."),
    ("s06", "Mực nước ban đầu ngập ba phần tư đường kính, tức không phẩy chín đề-xi-mét."),
    # --- Hồi 2b
    ("s07", "Mở van đáy xả đều không phẩy ba đề-xi-mét khối trên phút, bi giữ nguyên."),
    ("s08", "Đề cho sẵn công thức thể tích chỏm cầu bán kính e-rờ, chiều cao hát."),
    ("s09", "Tính tốc độ hạ mực nước khi hát bằng e-rờ, đơn vị xen-ti-mét trên phút."),
    # --- Hồi 3
    ("s10", "Mực nước ban đầu không phẩy chín, cao hơn bán kính nên chắc chắn hạ qua mốc này."),
    ("s11", "Ta đã biết tốc độ giảm thể tích nước, muốn tìm tốc độ hạ độ cao hát."),
    ("s12", "Hãy lập thể tích nước theo hát, rồi đạo hàm hai vế theo thời gian tê."),
    # --- Hồi 4 - Bước 1
    ("s13", "Bước một, tìm thể tích phần lòng chậu ngập nước ở độ cao hát bất kỳ."),
    ("s14", "Nhìn mặt cắt hình thang cân, độ cao tăng hai thì cạnh đáy tăng đều thêm hai."),
    ("s15", "Nên ở độ cao hát, cạnh hình vuông mặt thoáng là a theo hát bằng hai cộng hát."),
    ("s16", "Áp công thức chóp cụt, thu gọn được hát mũ ba phần ba cộng hai hát bình cộng bốn hát."),
    # --- Bước 2
    ("s17", "Bước hai, trừ đi thể tích phần viên bi bị ngập để ra thể tích nước."),
    ("s18", "Thay bán kính không phẩy sáu vào công thức chỏm cầu cho sẵn của đề bài."),
    ("s19", "Lấy thể tích chậu ngập trừ thể tích chỏm cầu, ta có hàm vê theo hát."),
    # --- Bước 3
    ("s20", "Bước ba, vì nước xả đều nên vê theo tê bằng vê không trừ không phẩy ba tê."),
    ("s21", "Đạo hàm theo tê thì hằng số vê không tự biến mất, không cần tính nước ban đầu."),
    ("s22", "Đạo hàm vê phẩy theo hát chính bằng diện tích mặt thoáng hình vuông khoét hình tròn."),
    ("s23", "Khi hát bằng không phẩy sáu, mặt nước đi đúng qua tâm viên bi hình cầu."),
    ("s24", "Thay vào, diện tích mặt thoáng bằng sáu phẩy bảy mươi sáu trừ không phẩy ba mươi sáu pi."),
    # --- Bước 4
    ("s25", "Lấy lưu lượng không phẩy ba chia mặt thoáng, ta được không phẩy không năm ba ba đề-xi-mét trên phút."),
    ("s26", "Chú ý bẫy đơn vị nhé, đề hỏi xen-ti-mét trên phút nên phải nhân thêm mười."),
    ("s27", "Làm tròn đến hàng phần trăm, tốc độ hạ mực nước xấp xỉ không phẩy năm mươi ba xen-ti-mét trên phút."),
    # --- Hồi 5
    ("s28", "Tóm lại, bài toán xả nước có vật chìm luôn gói gọn trong ba bước."),
    ("s29", "Lập thể tích theo độ cao, đạo hàm ra diện tích mặt thoáng, rồi chia lưu lượng."),
    ("s30", "Và nhớ luôn kiểm tra bước đổi đơn vị trước khi chốt kết quả cuối cùng."),
    # --- Hồi 6
    ("s31", "Vậy đáp án cần tìm là không phẩy năm mươi ba xen-ti-mét trên phút."),
    ("s32", "Cùng theo dõi kênh Ga Toán Học để xem thêm các bài toán hay nhé."),
]

INK = TEXT_MAIN
R_BALL = 0.6          # dm
STEEL = "#8795A8"


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=30):
    return make_inline_row(list(parts), text_size=size)


def layout_uniform(rows, top_y=-1.18, buff=0.3):
    """Như layout_left_column nhưng co ĐỒNG LOẠT mọi dòng (cùng cỡ chữ) nếu dòng nào quá rộng."""
    rows = list(rows)
    mw = max(r.width for r in rows)
    if mw > MAX_ROW_W:
        for r in rows:
            r.scale(MAX_ROW_W / mw)
    return layout_left_column(rows, top_y=top_y, buff=buff)


def fit_box(rows, w=6.9, **kw):
    """Hộp căn giữa: co nội dung vừa chiều ngang an toàn rồi bọc hộp."""
    content = VGroup(*rows).arrange(DOWN, buff=0.2)
    if content.width > w:
        content.scale_to_fit_width(w)
    return make_box(content, **kw)


# --------------------------------------------------------------------------- #
# Phép chiếu 3D khớp hình đề gốc
# --------------------------------------------------------------------------- #
def proj3d(x, y, z, origin, scale):
    # x: ngang phai, y: sau-chech-len-phai, z: thang dung len
    sx = origin[0] + scale * (x + 0.36 * y)
    sy = origin[1] + scale * (z + 0.30 * y)
    return np.array([sx, sy, 0.0])


B_PTS = [(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)]
T_PTS = [(-2, -2, 2), (2, -2, 2), (2, 2, 2), (-2, 2, 2)]
VIS_EDGES = [(B_PTS[0], B_PTS[1]), (B_PTS[1], B_PTS[2]),
             (T_PTS[0], T_PTS[1]), (T_PTS[1], T_PTS[2]), (T_PTS[2], T_PTS[3]), (T_PTS[3], T_PTS[0]),
             (B_PTS[0], T_PTS[0]), (B_PTS[1], T_PTS[1]), (B_PTS[2], T_PTS[2])]
HID_EDGES = [(B_PTS[3], B_PTS[0]), (B_PTS[3], B_PTS[2]), (B_PTS[3], T_PTS[3])]
T0_ANG = float(np.arctan(0.36))   # tham số tại điểm phải nhất của đường tròn ngang sau khi chiếu


def poly(pts, color, op):
    return Polygon(*pts, fill_color=color, fill_opacity=op, stroke_width=0)


def steel_ball(center, rx_fn, scale_ball=1.0, alpha=1.0):
    """Khối cầu mềm: các lớp đồng tâm lệch về góc trên trái + đốm sáng (không che mực nước)."""
    layers = [(1.00, (0.00, 0.00), STEEL, 1.0), (0.84, (-0.12, 0.14), "#A3B0C2", 0.95),
              (0.60, (-0.22, 0.26), "#C3CCD9", 0.92), (0.34, (-0.30, 0.34), "#E2E8F0", 0.92),
              (0.13, (-0.37, 0.43), "#FFFFFF", 0.95)]
    g = VGroup()
    for i, (k, (dx, dy), col, op) in enumerate(layers):
        pts = rx_fn(k, dx, dy)
        g.add(Polygon(*pts, fill_color=col, fill_opacity=op * alpha,
                      stroke_color=ORANGE if i == 0 else col,
                      stroke_width=3.2 if i == 0 else 0, stroke_opacity=alpha if i == 0 else 0))
    return g


class TocDoHaMucNuocChopCutBiCauScene(StudioMathScene):
    def construct(self):
        # ------------------------------------------------------------------ #
        # TRACKERS
        # ------------------------------------------------------------------ #
        H = ValueTracker(0.0)               # h_tracker: độ cao mực nước (dm)
        OX, OY, SC = ValueTracker(-0.18), ValueTracker(1.80), ValueTracker(0.84)
        FP = ValueTracker(0.0)              # tiến độ vẽ khung chậu 0..1
        BA = ValueTracker(0.0)              # độ hiện viên bi
        LIFT = ValueTracker(1.6)            # độ cao viên bi so với vị trí chạm đáy (thả bi)
        WA = ValueTracker(0.0)              # độ hiện nước 3D
        WS = ValueTracker(0.30)             # độ đậm nước 3D
        CA = ValueTracker(0.0)              # chỏm cầu 3D
        A2 = ValueTracker(0.0)              # mặt cắt đứng 2D (khung + bi + nước)
        CA2 = ValueTracker(0.0)             # chỏm cầu 2D
        EA = ValueTracker(0.0)              # phần mở rộng a(h) trên mặt cắt 2D
        TV = ValueTracker(0.0)              # mặt cắt ngang mặt thoáng (nhìn từ trên xuống)

        def O3():
            return np.array([OX.get_value(), OY.get_value(), 0.0])

        def P3(x, y, z):
            return proj3d(x, y, z, O3(), SC.get_value())

        # ------------------------------------------------------------------ #
        # HÌNH 3D (always_redraw theo h_tracker + vị trí/tỉ lệ)
        # ------------------------------------------------------------------ #
        def frac_edges(edges, start, total):
            p = FP.get_value()
            out = []
            for i, (a, b) in enumerate(edges):
                f = float(np.clip(p * total - (start + i), 0.0, 1.0))
                out.append((a, b, f))
            return out

        def frame_back():
            g = VGroup()
            for a, b, f in frac_edges(HID_EDGES, len(VIS_EDGES), len(VIS_EDGES) + len(HID_EDGES)):
                pa, pb = P3(*a), P3(*b)
                if f > 0.03:
                    g.add(DashedLine(pa, pa + (pb - pa) * f, color=BLUE, stroke_width=2.2,
                                     stroke_opacity=0.65, dash_length=0.11, dashed_ratio=0.55))
            if not len(g):
                g.add(Dot(O3(), radius=0.001, fill_opacity=0, stroke_width=0))
            return g

        def frame_front():
            g = VGroup()
            for a, b, f in frac_edges(VIS_EDGES, 0, len(VIS_EDGES) + len(HID_EDGES)):
                pa, pb = P3(*a), P3(*b)
                if f > 0.001:
                    g.add(Line(pa, pa + (pb - pa) * f, color=BLUE, stroke_width=3.4))
            if not len(g):
                g.add(Dot(O3(), radius=0.001, fill_opacity=0, stroke_width=0))
            return g

        def water_pts(h):
            s = 1.0 + 0.5 * h
            return [(-s, -s, h), (s, -s, h), (s, s, h), (-s, s, h)]

        def water_back():
            h, a = H.get_value(), WA.get_value()
            g = VGroup()
            if h > 0.01 and a > 0.01:
                w = [P3(*q) for q in water_pts(h)]
                b0, b1, b2 = P3(*B_PTS[0]), P3(*B_PTS[1]), P3(*B_PTS[2])
                op = WS.get_value() * a
                g.add(poly([b0, b1, w[1], w[0]], BLUE_FILL, op))
                g.add(poly([b1, b2, w[2], w[1]], BLUE_FILL, op))
                g.add(poly(w, BLUE_FILL, op))
                for p, q in ((w[2], w[3]), (w[3], w[0])):
                    g.add(DashedLine(p, q, color=BLUE, stroke_width=2.0, stroke_opacity=0.6 * a,
                                     dash_length=0.11, dashed_ratio=0.55))
            if not len(g):
                g.add(Dot(O3(), radius=0.001, fill_opacity=0, stroke_width=0))
            return g

        def ball_center_z():
            return R_BALL + LIFT.get_value()

        def ball_points(k, dx, dy):
            """Biên viên bi = ảnh của mặt cầu qua phép chiếu (elip chính xác), co k, lệch (dx,dy)*R."""
            sc = SC.get_value()
            Pm = sc * np.array([[1.0, 0.36, 0.0], [0.0, 0.30, 1.0]])
            L = np.linalg.cholesky(Pm @ Pm.T)
            c = P3(0, 0, ball_center_z())[:2]
            th = np.linspace(0, 2 * np.pi, 120, endpoint=False)
            u = np.stack([np.cos(th), np.sin(th)])
            pts = c[:, None] + R_BALL * k * (L @ u) + (R_BALL * sc * np.array([[dx], [dy]]))
            return [np.array([x, y, 0.0]) for x, y in pts.T]

        def ball():
            a = BA.get_value()
            if a < 0.01:
                return VGroup(Dot(O3(), radius=0.001, fill_opacity=0, stroke_width=0))
            return steel_ball(None, ball_points, alpha=a)

        def circ_pts(h):
            r = float(np.sqrt(max(0.0, 2 * R_BALL * h - h * h)))
            return r

        def arc_pts(h, t_start, t_end, n=64):
            r = circ_pts(h)
            ts = np.linspace(t_start, t_end, n)
            return [P3(r * np.cos(t), r * np.sin(t), h) for t in ts]

        def cap3d():
            h, a = H.get_value(), CA.get_value()
            if h < 0.02 or a < 0.01 or LIFT.get_value() > 0.001:
                return VMobject()
            front = arc_pts(h, T0_ANG + np.pi, T0_ANG + 2 * np.pi)
            low_y = min(p[1] for p in front) - 3.0
            region = Polygon(*front, np.array([front[-1][0], low_y, 0.0]),
                             np.array([front[0][0], low_y, 0.0]), stroke_width=0)
            sil = Polygon(*ball_points(1.0, 0, 0), stroke_width=0)
            try:
                inter = Intersection(sil, region, fill_color=ORANGE_FILL, fill_opacity=0.60 * a,
                                     stroke_width=0)
            except Exception:
                return VMobject()
            return inter

        def water_front():
            h, a = H.get_value(), WA.get_value()
            g = VGroup()
            if h > 0.01 and a > 0.01:
                w = [P3(*q) for q in water_pts(h)]
                for p, q in ((w[0], w[1]), (w[1], w[2])):
                    g.add(Line(p, q, color=BLUE, stroke_width=2.6, stroke_opacity=0.9 * a))
                if LIFT.get_value() < 0.001 and BA.get_value() > 0.5 and h > 0.02:
                    back = arc_pts(h, T0_ANG, T0_ANG + np.pi)
                    front = arc_pts(h, T0_ANG + np.pi, T0_ANG + 2 * np.pi)
                    g.add(DashedVMobject(VMobject(stroke_color=BLUE, stroke_width=2.2, stroke_opacity=0.8 * a)
                                         .set_points_as_corners(back), num_dashes=16, dashed_ratio=0.55))
                    g.add(VMobject(stroke_color=BLUE, stroke_width=3.0, stroke_opacity=a)
                          .set_points_as_corners(front))
            if not len(g):
                g.add(Dot(O3(), radius=0.001, fill_opacity=0, stroke_width=0))
            return g

        # ------------------------------------------------------------------ #
        # MẶT CẮT ĐỨNG 2D (panel phải giai đoạn 1) & MẶT THOÁNG (giai đoạn 2)
        # ------------------------------------------------------------------ #
        O2 = np.array([2.05, 1.92, 0.0])
        S2 = 0.78

        def Q(x, z):
            return O2 + S2 * np.array([x, z, 0.0])

        def sec_frame():
            a = A2.get_value()
            g = VGroup(Polygon(Q(-1, 0), Q(1, 0), Q(2, 2), Q(-2, 2), fill_opacity=0,
                               stroke_color=BLUE, stroke_width=3.4, stroke_opacity=a))
            return g

        def sec_water():
            h, a = H.get_value(), A2.get_value()
            s = 1 + 0.5 * h
            g = VGroup(poly([Q(-1, 0), Q(1, 0), Q(s, h), Q(-s, h)], BLUE_FILL, WS.get_value() * 1.25 * a))
            return g

        def sec_ball():
            a = A2.get_value()
            c = Q(0, R_BALL)
            rad = R_BALL * S2
            g = VGroup(Circle(radius=rad, fill_color=STEEL, fill_opacity=a, stroke_color=ORANGE,
                              stroke_width=3.0, stroke_opacity=a).move_to(c))
            for k, (dx, dy), col, op in ((0.78, (-0.14, 0.14), "#A3B0C2", 0.95),
                                         (0.5, (-0.24, 0.26), "#C3CCD9", 0.92),
                                         (0.22, (-0.34, 0.38), "#FFFFFF", 0.95)):
                g.add(Circle(radius=rad * k, fill_color=col, fill_opacity=op * a, stroke_width=0
                             ).move_to(c + rad * np.array([dx, dy, 0.0])))
            return g

        def sec_cap():
            h, a = H.get_value(), CA2.get_value() * A2.get_value()
            if a < 0.01 or h < 0.02:
                return VMobject()
            k = float(np.clip((h - R_BALL) / R_BALL, -1, 1))
            lo = np.arcsin(k)
            ts = np.linspace(np.pi - lo, 2 * np.pi + lo, 80)
            pts = [Q(R_BALL * np.cos(t), R_BALL + R_BALL * np.sin(t)) for t in ts]
            return Polygon(*pts, fill_color=ORANGE_FILL, fill_opacity=0.62 * a, stroke_width=0)

        def sec_line():
            h, a = H.get_value(), A2.get_value()
            s = 1 + 0.5 * h
            return VGroup(Line(Q(-s, h), Q(s, h), color=BLUE, stroke_width=2.6, stroke_opacity=0.95 * a))

        def sec_ext():
            h, a = H.get_value(), EA.get_value() * A2.get_value()
            s = 1 + 0.5 * h
            g = VGroup()
            for sg in (-1, 1):
                g.add(Polygon(Q(sg, 0), Q(sg * s, h), Q(sg, h), fill_color=BLUE, fill_opacity=0.55 * a,
                              stroke_width=0))
                g.add(DashedLine(Q(sg, 0), Q(sg, 2), color=TEXT_SUB, stroke_width=2.0, stroke_opacity=0.85 * a,
                                 dash_length=0.1, dashed_ratio=0.55))
            return g

        C_TOP = np.array([2.05, 2.75, 0.0])
        SQ_W, CIR_R = 1.90, 0.44

        def top_view():
            a = TV.get_value()
            sq = Square(side_length=SQ_W, fill_color=BLUE_FILL, fill_opacity=0.45 * a, stroke_color=BLUE,
                        stroke_width=3.0, stroke_opacity=a).move_to(C_TOP)
            ci = Circle(radius=CIR_R, fill_color=ORANGE_FILL, fill_opacity=0.65 * a, stroke_color=ORANGE,
                        stroke_width=3.0, stroke_opacity=a).move_to(C_TOP)
            return VGroup(sq, ci)

        # --- đưa vào cảnh theo đúng thứ tự lớp (sau: dưới, trước: trên) ---
        m_frame_back = always_redraw(frame_back)
        m_water_back = always_redraw(water_back)
        m_ball = always_redraw(ball)
        m_cap = always_redraw(cap3d)
        m_water_front = always_redraw(water_front)
        m_frame_front = always_redraw(frame_front)
        m_sec_water = always_redraw(sec_water)
        m_sec_frame = always_redraw(sec_frame)
        m_sec_ball = always_redraw(sec_ball)
        m_sec_cap = always_redraw(sec_cap)
        m_sec_line = always_redraw(sec_line)
        m_sec_ext = always_redraw(sec_ext)
        m_top = always_redraw(top_view)
        self.add(m_frame_back, m_water_back, m_ball, m_cap, m_water_front, m_frame_front,
                 m_sec_water, m_sec_ball, m_sec_cap, m_sec_line, m_sec_frame, m_sec_ext, m_top)

        # ------------------------------------------------------------------ #
        # NHÃN, GIÓNG KÍCH THƯỚC HỒI 1-2 (căn giữa, static)
        # ------------------------------------------------------------------ #
        OC, SCC = np.array([-0.18, 1.80, 0.0]), 0.84

        def pc(x, y, z):
            return proj3d(x, y, z, OC, SCC)

        def tex_lab(s, color, size=26):
            m = MathTex(s, font_size=size, color=color)
            m.set_stroke(BG, width=5, background=True)
            return m

        def vdim(xs, y1, y2, label, src1, src2, color=BLUE, side=1, size=28):
            ext = VGroup(
                DashedLine(src1, [xs, y1, 0], color=color, stroke_width=1.4, stroke_opacity=0.7,
                           dash_length=0.08),
                DashedLine(src2, [xs, y2, 0], color=color, stroke_width=1.4, stroke_opacity=0.7,
                           dash_length=0.08))
            arr = DoubleArrow([xs, y1, 0], [xs, y2, 0], buff=0, color=color, stroke_width=2,
                              tip_length=0.15, max_tip_length_to_length_ratio=0.3)
            lab = tex_lab(label, color, size)
            lab.move_to([xs + side * (0.12 + lab.width / 2 + 0.05), (y1 + y2) / 2, 0])
            return VGroup(ext, arr, lab)

        dim_top = dimension_brace(pc(*T_PTS[3]), pc(*T_PTS[2]), r"4\text{ dm}", offset=0.34, color=BLUE,
                                  font_size=28)
        dim_bot = dimension_brace(pc(*B_PTS[0]), pc(*B_PTS[1]), r"2\text{ dm}", offset=-0.34, color=BLUE,
                                  font_size=28)
        xs_h = pc(2.7, 1, 0)[0]
        dim_h = vdim(xs_h, pc(*B_PTS[2])[1], pc(*T_PTS[2])[1], r"2\text{ dm}",
                     pc(*B_PTS[2]), pc(*T_PTS[2]), BLUE, side=1)
        c_ball = pc(0, 0, R_BALL)
        rr = R_BALL * SCC * 1.06
        r_line = Line(c_ball, c_ball + RIGHT * rr, color=ORANGE, stroke_width=3.2)
        r_dot = Dot(c_ball, radius=0.045, color=ORANGE)
        r_lab = tex_lab(r"R=0{,}6\text{ dm}", ORANGE, 24).move_to([1.95, c_ball[1], 0])
        r_lead = DashedLine(c_ball + RIGHT * rr, [r_lab.get_left()[0] - 0.05, c_ball[1], 0], color=ORANGE,
                            stroke_width=1.6, stroke_opacity=0.8, dash_length=0.08)
        dim_R = VGroup(r_line, r_dot, r_lead, r_lab)
        xs_l = -2.42
        y_b, y_w = pc(*B_PTS[0])[1], pc(0.0, 0.0, 0.9)[1]
        h0_ext = VGroup(
            DashedLine(pc(*B_PTS[0]), [xs_l, y_b, 0], color=PURPLE, stroke_width=1.6, stroke_opacity=0.8,
                       dash_length=0.08),
            DashedLine(pc(-1.45, -1.45, 0.9), [xs_l, y_w, 0], color=PURPLE, stroke_width=1.6,
                       stroke_opacity=0.8, dash_length=0.08))
        h0_arr = DoubleArrow([xs_l, y_b, 0], [xs_l, y_w, 0], buff=0, color=PURPLE, stroke_width=2,
                             tip_length=0.15, max_tip_length_to_length_ratio=0.35)
        h0_lab = tex_lab(r"h_0=0{,}9\text{ dm}", PURPLE, 26)
        h0_lab.move_to([xs_l - 0.1 - h0_lab.width / 2, (y_b + y_w) / 2 - 0.02, 0])
        dim_h0 = VGroup(h0_ext, h0_arr, h0_lab)

        # van xả
        pipe_c = pc(0, -1, 0)
        valve_body = VGroup(
            Rectangle(width=0.2, height=0.26, fill_color=TEXT_SUB, fill_opacity=0.9, stroke_width=0)
            .move_to(pipe_c + DOWN * 0.14),
            Rectangle(width=0.44, height=0.1, fill_color=TEAL, fill_opacity=1, stroke_width=0)
            .move_to(pipe_c + DOWN * 0.31))
        drain_arrow = Arrow(pipe_c + DOWN * 0.5, pipe_c + DOWN * 1.05, buff=0, color=TEAL, stroke_width=5,
                            tip_length=0.2, max_tip_length_to_length_ratio=0.5)
        drain_lab = make_inline_row([("t", "0,3 dm³/phút", TEAL)], text_size=24)
        drain_lab.move_to(pipe_c + DOWN * 0.8 + RIGHT * (0.24 + drain_lab.width / 2))
        drain = VGroup(valve_body, drain_arrow, drain_lab)

        # ------------------------------------------------------------------ #
        # TIÊU ĐỀ & DẢI TÓM TẮT
        # ------------------------------------------------------------------ #
        title = make_title("Tốc Độ Hạ Mực Nước", "Chậu Có Bi Cầu")
        strip = make_strip_summary([
            T("Đáy 2 dm · Miệng 4 dm · H = 2 dm", BLUE), T("· R = 0,6 dm", ORANGE),
            T("· Xả 0,3 dm³/phút", TEAL)])

        # ================================================================== #
        # HỒI 1
        # ================================================================== #
        self.add(title)
        self.speak("s01",
                   FadeIn(title),
                   Succession(FP.animate.set_value(1.0),
                              AnimationGroup(BA.animate.set_value(1.0), WA.animate.set_value(1.0)),
                              LIFT.animate.set_value(0.0),
                              H.animate.set_value(0.9)),
                   pause=0.32, max_anim=3.2)

        q_box = fit_box([
            row(T("Tính tốc độ hạ mực nước khi"), M_("h = R", TEAL)),
            row(T("(đơn vị: cm/phút)"))], border_color=TEAL)
        q_box.move_to([0, -3.0, 0])
        cta_small = row(T("Ứng dụng đạo hàm hàm hợp trong bài toán thực tế", TEXT_SUB), size=22)
        if cta_small.width > 7.4:
            cta_small.scale_to_fit_width(7.4)
        cta_small.move_to([0, -6.9, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        self.assert_layout_safe(cta_small, "vung4", "cta_small")
        self.speak("s02", FadeIn(q_box), FadeIn(cta_small), pause=0.72)
        self.mark_qa("hoi1_mo_dau")

        # ================================================================== #
        # HỒI 2a
        # ================================================================== #
        a1 = row(T("Chóp cụt tứ giác đều: đáy nhỏ"), M_(r"2\text{ dm},", BLUE), T("miệng"),
                 M_(r"4\text{ dm}", BLUE))
        a2 = row(T("Chiều cao lòng chậu:"), M_(r"H = 2\text{ dm}", BLUE))
        a3 = row(T("Bi cầu đặc chạm đáy: bán kính"), M_(r"R = 0{,}6\text{ dm}", ORANGE))
        a4 = row(T("Nước ban đầu ngập"), M_(r"\frac{3}{4}", PURPLE), T("đường kính:"),
                 M_(r"h_0 = 0{,}9\text{ dm}", PURPLE))
        g2a = layout_uniform([a1, a2, a3, a4], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g2a, "vung3", "hoi2a")
        self.speak("s03", FadeOut(q_box), FadeOut(cta_small), FadeIn(dim_top), FadeIn(dim_bot), FadeIn(a1))
        self.speak("s04", FadeIn(dim_h), FadeIn(a2))
        self.speak("s05", FadeIn(dim_R), pulse(m_ball), FadeIn(a3))
        self.speak("s06", FadeIn(dim_h0), FadeIn(a4), pause=0.72)
        self.mark_qa("hoi2a_du_kien_hinh")

        # ================================================================== #
        # HỒI 2b
        # ================================================================== #
        b1 = row(T("Xả đáy đều: 0,3 dm³/phút (viên bi giữ nguyên)"))
        b2 = row(T("Chỏm cầu cho sẵn:"), M_(r"V_{\text{chom}} = \pi h^2 \left(R - \frac{h}{3}\right)", ORANGE))
        g2b = layout_uniform([b1, b2], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g2b, "vung3", "hoi2b")
        self.speak("s07", FadeOut(g2a), FadeOut(dim_bot), FadeIn(drain), FadeIn(b1),
                   Succession(H.animate.set_value(0.78), H.animate.set_value(0.9)))
        self.speak("s08", CA.animate.set_value(1.0), FadeIn(b2))
        q2 = fit_box([
            row(T("Tính tốc độ hạ mực nước khi"), M_(r"h = R = 0{,}6\text{ dm}", TEAL)),
            row(T("(cm/phút, làm tròn hàng phần trăm)"))], border_color=TEAL)
        q2.move_to([0, -4.1, 0])
        self.assert_layout_safe(q2, "vung3", "q2")
        self.speak("s09", FadeIn(q2), pause=0.72)
        self.mark_qa("hoi2b_du_kien_cau_hoi")

        # ================================================================== #
        # HỒI 3: ĐỊNH HƯỚNG
        # ================================================================== #
        lab3 = row(T("Ý tưởng chìa khóa", TEAL))
        c1 = row(T("Biết tốc độ giảm thể tích"), M_(r"V'(t) = -0{,}3,", PURPLE), T("cần tìm"), M_(r"|h'(t)|", PURPLE))
        c2 = row(T("Lập"), M_(r"V(h) = V_{\text{chau}}(h) - V_{\text{chom}}(h)"))
        c3 = row(T("Đạo hàm theo t:"), M_(r"V'(t) = V'(h) \cdot h'(t)"))
        g3 = layout_uniform([lab3, c1, c2, c3], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g3, "vung3", "hoi3")
        self.speak("s10",
                   FadeOut(g2b), FadeOut(q2), FadeOut(drain), FadeOut(dim_top), FadeOut(dim_h),
                   FadeOut(dim_R), FadeOut(dim_h0),
                   FadeIn(strip), FadeIn(lab3),
                   OX.animate.set_value(-2.08), OY.animate.set_value(1.92), SC.animate.set_value(0.62),
                   A2.animate.set_value(1.0),
                   H.animate.set_value(0.6),
                   max_anim=2.4)
        self.play(H.animate.set_value(0.78), run_time=0.7)
        self.speak("s11", FadeIn(c1))
        self.speak("s12", FadeIn(c2), FadeIn(c3), pause=0.72)
        self.mark_qa("hoi3_chien_luoc")

        # ================================================================== #
        # HỒI 4 - BƯỚC 1
        # ================================================================== #
        lab_s1 = row(T("Bước 1: Thể tích phần lòng chậu ngập nước", TEAL))
        d1 = row(T("Cạnh hình vuông tăng đều theo độ cao h:"))
        d2 = row(M_(r"a(h) = 2 + \frac{4 - 2}{2}\, h = 2 + h", BLUE))
        g_s1 = layout_uniform([lab_s1, d1, d2], top_y=-1.12, buff=0.24)
        ch1 = align_equation_chain(
            [r"V_{\text{chau}}(h) = \frac{h}{3}\left[4 + (2+h)^2 + 2(2+h)\right]",
             r"= \frac{h^3}{3} + 2h^2 + 4h"],
            top_y=g_s1.get_bottom()[1] - 0.26, buff=0.22, math_size=38)
        self.assert_layout_safe(g_s1, "vung3", "buoc1_rows")
        self.assert_layout_safe(ch1, "vung3", "buoc1_chain")
        lab_ah = MathTex(r"a(h) = 2 + h", font_size=26, color=BLUE)
        lab_ah = VGroup(BackgroundRectangle(lab_ah, color=BG, fill_opacity=0.95, buff=0.05), lab_ah)
        lab_ah.move_to(Q(0, 1.62))
        self.speak("s13", FadeOut(g3), WS.animate.set_value(0.48), FadeIn(lab_s1))
        self.speak("s14", EA.animate.set_value(1.0), FadeIn(d1))
        self.speak("s15", FadeIn(lab_ah), FadeIn(d2))
        self.speak("s16", FadeIn(ch1), pause=0.72)
        self.mark_qa("hoi4_buoc1")

        # ================================================================== #
        # HỒI 4 - BƯỚC 2
        # ================================================================== #
        lab_s2 = row(T("Bước 2: Thể tích nước thực tế V(h)", TEAL))
        g_s2 = layout_left_column([lab_s2], top_y=-1.12, buff=0.24)
        ch2 = align_equation_chain(
            [r"V_{\text{chom}}(h) = \pi h^2\left(0{,}6 - \frac{h}{3}\right)",
             r"= 0{,}6\pi h^2 - \frac{\pi}{3}h^3"],
            top_y=g_s2.get_bottom()[1] - 0.24, buff=0.2, math_size=38, color=ORANGE)
        ch3 = align_equation_chain(
            [r"V(h) = V_{\text{chau}}(h) - V_{\text{chom}}(h)",
             r"= \frac{h^3}{3} + 2h^2 + 4h - 0{,}6\pi h^2 + \frac{\pi}{3}h^3"],
            top_y=ch2.get_bottom()[1] - 0.3, buff=0.2, math_size=38)
        self.assert_layout_safe(VGroup(g_s2, ch2, ch3), "vung3", "buoc2")
        self.speak("s17", FadeOut(g_s1), FadeOut(ch1), FadeOut(lab_ah), EA.animate.set_value(0.0),
                   WS.animate.set_value(0.30), CA2.animate.set_value(1.0), pulse(m_cap), FadeIn(lab_s2))
        self.speak("s18", pulse(m_sec_cap), FadeIn(ch2))
        self.speak("s19", FadeIn(ch3), pause=0.72)
        self.mark_qa("hoi4_buoc2")

        # ================================================================== #
        # HỒI 4 - BƯỚC 3
        # ================================================================== #
        lab_s3 = row(T("Bước 3: Đạo hàm tìm tốc độ hạ mực nước", TEAL))
        e1 = row(T("Nước xả đều:"), M_(r"V(t) = V_0 - 0{,}3t"))
        e2 = row(T("Đạo hàm theo t:"), M_(r"V'(h) \cdot h'(t) = -0{,}3"))
        e3 = row(M_(r"V'(h) = (2+h)^2 - \pi(1{,}2h - h^2) = S_{\text{thoang}}(h)", BLUE))
        e4 = row(T("Tại"), M_(r"h = R = 0{,}6\text{ dm}", ORANGE), T("(ngang tâm bi):"))
        e5 = row(M_(r"V'(0{,}6) = 2{,}6^2 - \pi \cdot 0{,}6^2 = 6{,}76 - 0{,}36\pi"))
        g_s3 = layout_uniform([lab_s3, e1, e2, e3, e4, e5], top_y=-1.1, buff=0.24)
        self.assert_layout_safe(g_s3, "vung3", "buoc3")
        # chú thích & kích thước mặt thoáng (hiện ở S23)
        cap_top = row(T("Mặt thoáng tại h = 0,6 dm", TEAL), size=19).move_to([2.05, 4.08, 0])
        dim_sq = dimension_brace(C_TOP + np.array([-SQ_W / 2, -SQ_W / 2, 0]),
                                 C_TOP + np.array([SQ_W / 2, -SQ_W / 2, 0]), r"2{,}6\text{ dm}",
                                 offset=-0.28, color=BLUE, font_size=26)
        d45 = np.array([np.cos(-np.pi / 4), np.sin(-np.pi / 4), 0.0])
        r_top_line = Line(C_TOP, C_TOP + d45 * CIR_R, color=ORANGE, stroke_width=3.0)
        r_top_dot = Dot(C_TOP, radius=0.04, color=ORANGE)
        r_top_lab = tex_lab(r"R=0{,}6", ORANGE, 22).move_to(C_TOP + np.array([0.47, -0.66, 0.0]))
        top_notes = VGroup(cap_top, dim_sq, r_top_line, r_top_dot, r_top_lab)
        self.speak("s20", FadeOut(g_s2), FadeOut(ch2), FadeOut(ch3), FadeIn(lab_s3), FadeIn(e1))
        self.speak("s21", FadeIn(e2))
        self.speak("s22", A2.animate.set_value(0.0), TV.animate.set_value(1.0), FadeIn(e3))
        self.speak("s23", H.animate.set_value(0.6), FadeIn(top_notes), FadeIn(e4))
        self.speak("s24", pulse(m_top), FadeIn(e5), pause=0.72)
        self.mark_qa("hoi4_buoc3")

        # ================================================================== #
        # HỒI 4 - BƯỚC 4
        # ================================================================== #
        lab_s4 = row(T("Bước 4: Tính tốc độ & Đổi đơn vị", TEAL))
        f1 = row(M_(r"|h'(t)| = \frac{0{,}3}{6{,}76 - 0{,}36\pi} \approx 0{,}0533"), T("dm/phút"))
        f2 = row(T("Chú ý đổi đơn vị: 1 dm = 10 cm", ORANGE))
        f3 = row(M_("v"), M_("="), M_(r"10 \cdot |h'(t)|"), M_("="), M_(r"\frac{3}{6{,}76 - 0{,}36\pi}"))
        f4 = row(M_(r"\approx", PURPLE), M_(r"0{,}53295 \approx 0{,}53", PURPLE), T("cm/phút", PURPLE))
        g_s4 = layout_uniform([lab_s4, f1, f2, f3, f4], top_y=-1.12, buff=0.3)
        f4.shift(RIGHT * (f3[1].get_center()[0] - f4[0].get_center()[0]))   # dấu ≈ thẳng cột với dấu =
        self.assert_layout_safe(g_s4, "vung3", "buoc4")
        self.speak("s25", FadeOut(g_s3), FadeOut(top_notes), FadeIn(lab_s4), flash_edge(m_top[0]), FadeIn(f1))
        self.speak("s26", FadeIn(f2), FadeIn(f3))
        self.speak("s27", FadeIn(f4), pause=0.72)
        self.mark_qa("hoi4_buoc4")

        # ================================================================== #
        # HỒI 5: TỔNG KẾT
        # ================================================================== #
        h5 = row(T("Khung tư duy giải nhanh", TEAL))
        k1 = row(T("1. Lập"), M_(r"V(h) = V_{\text{chau}}(h) - V_{\text{chom}}(h)"))
        k2 = row(T("2. Đạo hàm theo t:"), M_(r"V'(t) = S_{\text{thoang}}(h) \cdot h'(t)"))
        k3 = row(T("3. Chốt bẫy đổi đơn vị (dm → cm) và làm tròn"))
        g5 = layout_uniform([h5, k1, k2, k3], top_y=-1.18, buff=0.34)
        self.assert_layout_safe(g5, "vung3", "hoi5")
        self.speak("s28", FadeOut(g_s4), FadeOut(strip), FadeIn(h5), FadeIn(k1))
        self.speak("s29", FadeIn(k2))
        self.speak("s30", FadeIn(k3), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================================================================== #
        # HỒI 6: ĐÁP ÁN & CTA
        # ================================================================== #
        ans_row = row(T("Tốc độ hạ mực nước:"), M_(r"v \approx 0{,}53", INK), T("cm/phút", INK), size=31)
        ans = fit_box([ans_row], fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -3.2, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s31", FadeOut(g5), FadeIn(ans), pulse(m_top), pulse(m_water_back), pause=0.72)
        cta = row(T("Theo dõi kênh Ga Toán Học để xem thêm các bài toán hay", TEAL), size=26)
        if cta.width > 7.4:
            cta.scale_to_fit_width(7.4)
        cta.move_to([0, -6.9, 0])
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s32", FadeIn(cta), pause=0.72)
        self.mark_qa("hoi6_dap_an_cta")
