from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    ("S01", "Một bài toán tối ưu chi phí cực hay trong khu du lịch hình chữ nhật A Bê Xê Đê."),
    ("S02", "Khi tổng chi phí làm hai lối đi nhỏ nhất, khoảng cách A Mờ bằng bao nhiêu?"),
    ("S03", "Khu đất hình chữ nhật A Bê Xê Đê dài một trăm hai mươi mét, rộng tám mươi mét."),
    ("S04", "Đặt trạm phát điện tại trung điểm E của A Bê, mỗi nửa dài sáu mươi mét."),
    ("S05", "Trên cạnh Xê Đê, đặt cổng dịch vụ Pê cách cổng chính Đê đúng tám mươi mét."),
    ("S06", "Hồ cảnh quan nằm trong khu đất, giới hạn bởi A Bê và đường cong Xê thỏa Mờ A bằng hai lần Mờ E."),
    ("S07", "Đài quan sát Mờ đặt trên đường cong Xê, nối thẳng tới cổng Đê và cổng Pê."),
    ("S08", "Lối đi Mờ Đê tốn hai triệu mỗi mét, còn lối đi Mờ Pê tốn một triệu mỗi mét."),
    ("S09", "Khi tổng chi phí nhỏ nhất, hãy tính A Mờ theo mét, làm tròn hàng phần chục."),
    ("S10", "Trước hết, ta gắn hệ trục tọa độ để lộ rõ hình dáng đường cong Xê."),
    ("S11", "Sau đó, ta xử lý lệch hệ số trong hai Mờ Đê cộng Mờ Pê bằng một điểm phụ đặc biệt."),
    ("S12", "Chọn gốc tọa độ tại A, ta có E sáu mươi không, Đê không tám mươi và Pê tám mươi tám mươi."),
    ("S13", "Bình phương hai vế điều kiện Mờ A bằng hai Mờ E, ta thu được phương trình theo ích và y."),
    ("S14", "Khai triển rồi chia cả hai vế cho ba, ta gom gọn về dạng đường tròn."),
    ("S15", "Đường tròn có tâm I tám mươi không và bán kính Rờ bằng bốn mươi mét."),
    ("S16", "Vì Mờ thuộc khu đất nên đường cong Xê là trọn nửa đường tròn phía trên, y lớn hơn hoặc bằng không."),
    ("S17", "Để gộp hai Mờ Đê cộng Mờ Pê, ta tìm điểm Ca cố định sao cho Mờ Pê bằng hai Mờ Ca."),
    ("S18", "Nhìn lên hình, I và Pê thẳng hàng dọc, nên I Pê bằng tám mươi, bằng đúng hai Rờ."),
    ("S19", "Ta lấy ngay điểm Ca tám mươi hai mươi trên đoạn I Pê sao cho I Ca bằng hai mươi, bằng nửa bán kính."),
    ("S20", "Xét hai tam giác I Mờ Ca và I Pê Mờ, chúng chung góc tại đỉnh I."),
    ("S21", "Tỉ số hai cạnh kề đều bằng một phần hai, nên hai tam giác này đồng dạng."),
    ("S22", "Suy ra với mọi điểm Mờ trên nửa đường tròn Xê, ta luôn có Mờ Pê bằng hai lần Mờ Ca."),
    ("S23", "Thay Mờ Pê bằng hai Mờ Ca, tổng chi phí trở thành hai lần tổng Mờ Đê cộng Mờ Ca."),
    ("S24", "Theo bất đẳng thức tam giác, tổng này luôn lớn hơn hoặc bằng đoạn thẳng Đê Ca."),
    ("S25", "Kiểm tra điều kiện: Đê ngoài đường tròn, Ca trong đường tròn và đều có tung độ dương."),
    ("S26", "Vậy đoạn Đê Ca cắt nửa đường tròn Xê tại đúng điểm Mờ không, nơi chi phí nhỏ nhất."),
    ("S27", "Vì Mờ không nằm trên đoạn Ca Đê, ta đặt vectơ Ca Mờ không bằng ét lần Ca Đê, với ét giữa không và một."),
    ("S28", "Suy ra ích không bằng tám mươi trừ tám mươi ét, và y không bằng hai mươi cộng sáu mươi ét."),
    ("S29", "Thay vào phương trình đường tròn rồi chia cho bốn trăm, ta được hai mươi lăm ét bình cộng sáu ét trừ ba bằng không."),
    ("S30", "Chọn nghiệm dương ét bằng trừ ba cộng hai căn hai mươi mốt chia hai mươi lăm, loại nghiệm âm nằm ngoài đoạn Ca Đê."),
    ("S31", "Từ đó tính được hoành độ ích không xấp xỉ sáu mươi phẩy hai bảy mét."),
    ("S32", "Thay vào A Mờ không bình bằng một trăm sáu mươi ích không trừ bốn nghìn tám trăm, lấy căn ta được A Mờ không xấp xỉ sáu mươi chín phẩy sáu mét."),
    ("S33", "Tóm lại ba bước chìa khóa: tọa độ hóa đường cong Xê thành nửa đường tròn."),
    ("S34", "Chọn điểm phụ Ca để gộp hệ số chi phí, rồi kéo thẳng đoạn Đê Ca tìm Mờ không."),
    ("S35", "Vậy khoảng cách A Mờ cần tìm xấp xỉ sáu mươi chín phẩy sáu mét."),
    ("S36", "Đừng quên theo dõi kênh Ga Toán Học để đón xem thêm nhiều bài toán hay nữa nhé."),
]

# ------------------------------------------------------------------ hình học thực (mét) -> Manim
ORIGIN_A = np.array([-2.40, 0.78, 0.0])
SCALE = 0.042


def pt(x_m, y_m):
    return ORIGIN_A + SCALE * np.array([x_m, y_m, 0.0])


S_OPT = (-3 + 2 * np.sqrt(21)) / 25
X0 = 80 * (1 - S_OPT)
Y0 = 20 + 60 * S_OPT
TH_OPT = float(np.arctan2(Y0, X0 - 80))
AM0 = float(np.sqrt(X0 ** 2 + Y0 ** 2))

INK = TEXT_MAIN


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=30):
    return make_inline_row(list(parts), text_size=size)


def unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def stack(items, top_y=-1.18, buff=0.26, math_size=38):
    """Xếp các dòng Vùng 3 vào trục lề trái LEFT_COL_X; list con = chuỗi căn dấu ⇔."""
    out, cursor = [], top_y
    for it in items:
        if isinstance(it, list):
            blk = align_equation_chain(it, anchor_sign=r"\Leftrightarrow", top_y=cursor,
                                       buff=0.2, math_size=math_size)
            out.extend(list(blk))
            cursor = blk.get_bottom()[1] - buff
        else:
            g = layout_left_column([it], top_y=cursor)
            out.append(it)
            cursor = g.get_bottom()[1] - buff
    return out


class Dyn:
    """Mobject động chỉ cập nhật khi bật `live()` (tránh render lại từng khung hình khi tĩnh)."""

    def __init__(self):
        self.shapes, self.movers = [], []

    def shape(self, build):
        m = build()
        self.shapes.append((m, build))
        return m

    def mover(self, mob, fn):
        self.movers.append((mob, fn))
        return mob

    def refresh(self):
        for m, b in self.shapes:
            m.become(b())
        for m, f in self.movers:
            m.move_to(f())

    def live(self):
        self.freeze()
        for m, b in self.shapes:
            m.add_updater(lambda mm, bb=b: mm.become(bb()))
        for m, f in self.movers:
            m.add_updater(lambda mm, ff=f: mm.move_to(ff()))

    def freeze(self):
        for m, _ in self.shapes + self.movers:
            m.clear_updaters()


class ChiPhiLoiDiHoCanhQuanScene(StudioMathScene):
    def construct(self):
        theta = ValueTracker(2.35)
        dyn = Dyn()
        st = {"mp_op": 1.0}

        def Mpt():
            t = theta.get_value()
            return pt(80 + 40 * np.cos(t), 40 * np.sin(t))

        sA, sB, sC, sD = pt(0, 0), pt(120, 0), pt(120, 80), pt(0, 80)
        sE, sP, sI, sK = pt(60, 0), pt(80, 80), pt(80, 0), pt(80, 20)
        sM0 = pt(X0, Y0)

        def tex_lab(s, color, direction=None, anchor=None, buff=0.14, fs=30):
            m = MathTex(s, font_size=fs, color=color)
            m.set_stroke(BG, width=6, background=True)
            if anchor is not None:
                m.next_to(anchor, direction, buff=buff)
            m.set_z_index(8)
            return m

        def dot_at(p, color=INK, r=0.075):
            return Dot(p, radius=r, color=color).set_z_index(7)

        # ---------------- hình tĩnh ----------------
        arc_pts = [pt(80 + 40 * np.cos(t), 40 * np.sin(t)) for t in np.linspace(np.pi, 0, 240)]
        lake = Polygon(*arc_pts, fill_color=BLUE_FILL, fill_opacity=0.14, stroke_width=0).set_z_index(1)
        arc = ParametricFunction(lambda t: pt(80 + 40 * np.cos(t), 40 * np.sin(t)),
                                 t_range=[0, np.pi, np.pi / 480], color=BLUE, stroke_width=3.4).set_z_index(4)
        rect = Polygon(sA, sB, sC, sD, color=INK, stroke_width=3.2).set_z_index(3)

        dA, dB, dC, dD = (dot_at(p) for p in (sA, sB, sC, sD))
        lA = tex_lab("A", INK, DL, sA, 0.12, 32)
        lB = tex_lab("B", INK, DR, sB, 0.12, 32)
        lC = tex_lab("C", INK, UR, sC, 0.12, 32)
        lD = tex_lab("D", INK, UL, sD, 0.12, 32)
        verts = VGroup(dA, dB, dC, dD, lA, lB, lC, lD)

        dE, dP = dot_at(sE), dot_at(sP)
        lE = tex_lab("E", INK, DOWN, sE, 0.12, 30)
        lP = tex_lab("P", INK, UP, sP, 0.12, 30)

        # nhãn tọa độ (Hồi 4)
        lAc = tex_lab(r"A(0;0)", INK, DL, sA, 0.12, 26)
        lEc = tex_lab(r"E(60;0)", INK, DL, sE, 0.12, 26)
        lDc = tex_lab(r"D(0;80)", INK, UL, sD, 0.12, 26)
        lPc = tex_lab(r"P(80;80)", INK, UP, sP, 0.12, 26)

        dI, dK = dot_at(sI, PINK), dot_at(sK, PINK)
        lI = tex_lab(r"I(80;0)", INK, DOWN, sI, 0.12, 26)
        lK = tex_lab(r"K(80;20)", PINK, RIGHT, sK, 0.14, 26)
        lIK = tex_lab(r"20", PINK, RIGHT, (sI + sK) / 2, 0.08, 24)
        ip = DashedLine(sI, sP, color=TEXT_SUB, stroke_width=2.4, dash_length=0.1).set_z_index(4)
        lIP = tex_lab(r"IP = 80 = 2R", TEXT_SUB, RIGHT, pt(80, 60), 0.14, 26)
        dk = DashedLine(sD, sK, color=ORANGE, stroke_width=2.6, dash_length=0.1,
                        stroke_opacity=0.6).set_z_index(4)
        halo = Line(sD, sK, color=AMBER, stroke_width=9, stroke_opacity=0.35).set_z_index(4)

        ax_x = Arrow(sA, pt(132, 0), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.18).set_z_index(2)
        ax_y = Arrow(sA, pt(0, 92), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.18).set_z_index(2)
        l_ax_x = tex_lab("x", TEXT_SUB, RIGHT, pt(132, 0), 0.1, 28)
        l_ax_y = tex_lab("y", TEXT_SUB, UP, pt(0, 92), 0.08, 28)
        axes_g = VGroup(ax_x, ax_y, l_ax_x, l_ax_y)

        br_AD = dimension_brace(sA, sD, r"80\,\text{m}", offset=0.55).set_z_index(5)
        br_AB = dimension_brace(sA, sB, r"120\,\text{m}", offset=-0.75).set_z_index(5)
        br_E = VGroup(dimension_brace(sA, sE, r"60\,\text{m}", offset=-0.75),
                      dimension_brace(sE, sB, r"60\,\text{m}", offset=-0.75)).set_z_index(5)
        br_P = VGroup(dimension_brace(sD, sP, r"80\,\text{m}", offset=0.75),
                      dimension_brace(sP, sC, r"40\,\text{m}", offset=0.75)).set_z_index(5)

        # ---------------- hình động (theo theta) ----------------
        md_d = dyn.shape(lambda: DashedLine(Mpt(), sD, color=ORANGE, stroke_width=3.2, dash_length=0.12).set_z_index(5))
        mp_d = dyn.shape(lambda: DashedLine(Mpt(), sP, color=PURPLE, stroke_width=3.2, dash_length=0.12).set_z_index(5))
        md = dyn.shape(lambda: Line(Mpt(), sD, color=ORANGE, stroke_width=4.2).set_z_index(5))
        mp = dyn.shape(lambda: Line(Mpt(), sP, color=PURPLE, stroke_width=4.2,
                                    stroke_opacity=st["mp_op"]).set_z_index(5))
        ma = dyn.shape(lambda: Line(Mpt(), sA, color=BLUE, stroke_width=4.2).set_z_index(5))
        me = dyn.shape(lambda: Line(Mpt(), sE, color=TEAL, stroke_width=4.2).set_z_index(5))
        mk = dyn.shape(lambda: Line(Mpt(), sK, color=PINK, stroke_width=4.2).set_z_index(5))
        im = dyn.shape(lambda: DashedLine(sI, Mpt(), color=TEXT_SUB, stroke_width=2.6, dash_length=0.1).set_z_index(5))
        tri_imk = dyn.shape(lambda: Polygon(sI, Mpt(), sK, fill_color=PINK_FILL, fill_opacity=0.22,
                                            stroke_width=0).set_z_index(2))
        tri_ipm = dyn.shape(lambda: Polygon(sI, sP, Mpt(), fill_color=PURPLE_FILL, fill_opacity=0.16,
                                            stroke_width=0).set_z_index(2))
        ang = dyn.shape(lambda: studio_angle(Line(sI, Mpt()), Line(sI, sP), radius=0.5, color=ORANGE
                                             ).set_z_index(6))
        dM = dyn.mover(dot_at(Mpt(), AMBER, 0.09), Mpt)
        lM = dyn.mover(tex_lab("M", INK, fs=34), lambda: Mpt() + np.array([-0.34, 0.06, 0]))
        lM0 = dyn.mover(tex_lab("M_0", INK, fs=34), lambda: Mpt() + np.array([0.15, 0.46, 0]))
        lM.move_to(Mpt() + np.array([-0.34, 0.06, 0]))
        lM0.move_to(Mpt() + np.array([0.15, 0.46, 0]))

        def perp_pos(a, b, side, d):
            u = unit(b - a)
            n = np.array([-u[1], u[0], 0.0]) * side
            return (a + b) / 2 + n * d

        p_md = dyn.mover(tex_lab(r"2\,\text{tr/m}", ORANGE, fs=26),
                         lambda: perp_pos(Mpt(), sD, 1, 0.46))
        p_mp = dyn.mover(tex_lab(r"1\,\text{tr/m}", PURPLE, fs=26),
                         lambda: perp_pos(Mpt(), sP, -1, 0.46))
        lR = dyn.mover(tex_lab(r"R = 40", TEXT_SUB, fs=26),
                       lambda: perp_pos(sI, Mpt(), -1, 0.34))
        dyn.refresh()

        # ---------------- tiêu đề, dải tóm tắt ----------------
        title = make_title("TỐI ƯU CHI PHÍ", "LỐI ĐI HỒ CẢNH QUAN")
        strip = make_strip_summary([
            M_(r"AB = 120, AD = 80"), T("|"), M_(r"AE = 60, DP = 80"), T("|"), M_(r"MA = 2ME"), T("|"),
            M_(r"\min(2MD + MP) \to AM?", TEAL)])

        # ---------------- Vùng 3 theo trang ----------------
        # Hồi 1
        q1 = make_box(VGroup(row(T("Chi phí hai lối đi nhỏ nhất")),
                             row(M_(r"\rightarrow AM = \;?", TEAL))).arrange(DOWN, buff=0.16),
                      border_color=TEAL)
        q1.move_to([0, -3.0, 0])
        cta1 = row(T("Theo dõi từng bước giải nhé!", TEAL), size=28).move_to([0, -6.8, 0])
        self.assert_layout_safe(q1, "vung3", "q1")
        self.assert_layout_safe(cta1, "vung4", "cta1")

        # Hồi 2a
        p2a = stack([
            row(T("Chữ nhật ABCD:"), M_(r"AB = 120\,\text{m},\; AD = 80\,\text{m}")),
            row(T("Trung điểm"), M_(r"E \in AB:\; AE = EB = 60\,\text{m}")),
            row(T("Cổng dịch vụ"), M_(r"P \in CD:\; DP = 80\,\text{m}")),
            row(T("Hồ giới hạn bởi"), M_("AB"), T("và"), M_(r"(C):\; MA = 2ME")),
        ])
        self.assert_layout_safe(VGroup(*p2a), "vung3", "p2a")

        # Hồi 2b
        p2b = stack([
            row(T("Đài quan sát"), M_(r"M \in (C),"), T("hai lối đi thẳng"), M_(r"MD,\; MP")),
            row(T("Đơn giá:"), M_(r"MD:\; 2"), T("tr/m,"), M_(r"MP:\; 1"), T("tr/m")),
        ])
        q2_in = VGroup(row(T("Khi tổng chi phí"), M_(r"T = 2MD + MP", TEAL), T("nhỏ nhất"), size=28),
                       row(T("Tính"), M_("AM", TEAL), T("(mét, làm tròn hàng phần chục)"), size=28)
                       ).arrange(DOWN, buff=0.2)
        if q2_in.width > 6.9:
            q2_in.scale_to_fit_width(6.9)
        q2 = make_box(q2_in, border_color=TEAL)
        q2.move_to([0, -4.1, 0])
        self.assert_layout_safe(VGroup(*p2b), "vung3", "p2b")
        self.assert_layout_safe(q2, "vung3", "q2")

        # Hồi 3
        t3 = row(T("Chiến lược giải:", TEAL))
        p3 = stack([
            t3,
            row(T("1. Tọa độ hóa để nhận diện đường cong"), M_("(C)"), size=28),
            row(T("2. Dùng điểm phụ đổi"), M_("MP = 2MK"), T("để gộp hệ số 2"), size=28),
        ])
        self.assert_layout_safe(VGroup(*p3), "vung3", "p3")

        # Hồi 4 - Bước 1
        t41 = row(T("Bước 1: Xác định đường cong", TEAL), M_("(C)", TEAL))
        p41a = stack([
            t41,
            row(M_(r"A(0;0),\; E(60;0),\; D(0;80),\; P(80;80)")),
            [r"MA = 2ME \Leftrightarrow MA^2 = 4ME^2",
             r"\Leftrightarrow x^2 + y^2 = 4\left[(x - 60)^2 + y^2\right]"],
        ])
        p41b = stack([
            t41.copy(),
            [r"\Leftrightarrow 3x^2 - 480x + 14400 + 3y^2 = 0",
             r"\Leftrightarrow (x - 80)^2 + y^2 = 40^2"],
            row(T("Tâm"), M_(r"I(80;0),"), T("bán kính"), M_(r"R = 40\,\text{m}"), size=28),
            row(M_("(C)"), T("là nửa đường tròn trên"), M_(r"(y \ge 0)"), T("trong"), M_("ABCD"), size=28),
        ])
        t41 = p41a[0]
        # tiêu đề Bước 1 dùng chung giữa 1a và 1b: p41b[0] bị bỏ
        p41b = p41b[1:]
        self.assert_layout_safe(VGroup(*p41a), "vung3", "p41a")
        self.assert_layout_safe(VGroup(t41, *p41b), "vung3", "p41b")

        # Hồi 4 - Bước 2
        t42 = row(T("Bước 2: Quy đổi", TEAL), M_("MP", TEAL), T("bằng điểm phụ", TEAL), M_("K", TEAL))
        p42a = stack([
            t42,
            row(T("Để gộp"), M_(r"2MD + MP,"), T("tìm"), M_("K"), T("để"), M_("MP = 2MK"), size=28),
            row(T("Nhận xét:"), M_(r"I(80;0),\; P(80;80) \Rightarrow IP = 80 = 2R"), size=28),
            row(T("Chọn"), M_(r"K(80;20)", PINK), T("trên"), M_("IP"), T("sao cho"),
                M_(r"IK = 20 = \dfrac{R}{2}"), size=28),
        ])
        p42b = stack([
            t42.copy(),
            row(T("Xét"), M_(r"\triangle IMK", PINK), T("và"), M_(r"\triangle IPM", PURPLE),
                T("chung góc"), M_(r"\widehat{MIP}", ORANGE), size=28),
            row(M_(r"\dfrac{IK}{IM} = \dfrac{20}{40} = \dfrac{1}{2},\quad "
                   r"\dfrac{IM}{IP} = \dfrac{40}{80} = \dfrac{1}{2}"), size=28),
            row(M_(r"\Rightarrow \triangle IMK \sim \triangle IPM\;(\text{c.g.c})"), size=28),
            row(M_(r"\Rightarrow \dfrac{MK}{MP} = \dfrac{1}{2} \Rightarrow"), M_("MP", PURPLE),
                M_("= 2", INK), M_("MK", PINK), size=28),
        ], buff=0.2)
        p42b = p42b[1:]
        self.assert_layout_safe(VGroup(*p42a), "vung3", "p42a")
        self.assert_layout_safe(VGroup(t42, *p42b), "vung3", "p42b")

        # Hồi 4 - Bước 3
        t43 = row(T("Bước 3: Tìm vị trí", TEAL), M_("M", TEAL), T("tối ưu", TEAL))
        p43 = stack([
            t43,
            row(M_(r"T = 2MD + MP = 2(MD + MK)")),
            row(M_(r"T = 2(MD + MK) \ge 2DK = 200\,\text{tr}")),
            row(M_("D"), T("ngoài,"), M_("K"), T("trong"), M_("(C),"), T("cùng"), M_(r"y > 0")),
            row(T("Dấu bằng tại duy nhất"), M_(r"M_0 = DK \cap (C)", AMBER)),
        ])
        self.assert_layout_safe(VGroup(*p43), "vung3", "p43")

        # Hồi 4 - Bước 4
        t44 = row(T("Bước 4: Tính tọa độ", TEAL), M_("M_0", TEAL), T("và khoảng cách", TEAL),
                  M_("AM_0", TEAL))
        p44a = stack([
            t44,
            row(M_(r"M_0 \in KD:\; \overrightarrow{KM_0} = s\overrightarrow{KD}\;\;(0 < s < 1)"), size=26),
            row(M_(r"\overrightarrow{KD} = (-80; 60) \Rightarrow x_0 = 80 - 80s,\; y_0 = 20 + 60s"), size=26),
            row(M_(r"(-80s)^2 + (20 + 60s)^2 = 1600"), size=26),
            row(M_(r"\Leftrightarrow 25s^2 + 6s - 3 = 0"), size=26),
        ], buff=0.22)
        p44b = stack([
            t44.copy(),
            row(T("Do"), M_(r"0 < s < 1 \Rightarrow s = \dfrac{-3 + 2\sqrt{21}}{25}"), T("(loại"), M_(r"s < 0)"),
                size=26),
            row(M_(r"x_0 = 80(1 - s) = \dfrac{448 - 32\sqrt{21}}{5} \approx 60{,}27"), size=26),
            row(T("Do"), M_(r"M_0 \in (C):"), M_(r"AM_0^2 = x_0^2 + y_0^2 = 160x_0 - 4800"), size=26),
            row(M_(r"AM_0 = \sqrt{9536 - 1024\sqrt{21}} \approx 69{,}59 \approx 69{,}6\,\text{m}", TEAL), size=26),
        ], buff=0.18)
        p44b = p44b[1:]
        self.assert_layout_safe(VGroup(*p44a), "vung3", "p44a")
        self.assert_layout_safe(VGroup(t44, *p44b), "vung3", "p44b")

        # Hồi 5
        t5 = row(T("Tóm tắt tư duy giải:", TEAL))
        p5 = stack([
            t5,
            row(T("1. Tọa độ hóa"), M_(r"MA = 2ME \Rightarrow"), T("nửa đường tròn"), M_("(I; R)"), size=26),
            row(T("2. Điểm phụ"), M_("K", PINK), T("đổi"), M_("MP = 2MK"), T("để gộp hệ số"), size=26),
            row(T("3. Kéo thẳng"), M_(r"MD + MK \ge DK"), T("tìm"), M_("M_0", AMBER), T("và"),
                M_("AM_0", TEAL), size=26),
        ])
        self.assert_layout_safe(VGroup(*p5), "vung3", "p5")

        # Hồi 6
        ans = make_box(VGroup(row(T("Đáp án:", ANS_BORDER), M_(r"AM \approx 69{,}6\,\text{m}"), size=34),
                              row(T("Tổng chi phí nhỏ nhất: 200 triệu đồng", TEXT_SUB), size=24)
                              ).arrange(DOWN, buff=0.22),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=0.95)
        ans.move_to([0, -3.4, 0])
        cta2 = row(T("Theo dõi kênh Ga Toán Học để xem thêm các bài toán hay", TEAL), size=26)
        if cta2.width > MAX_ROW_W:
            cta2.scale_to_fit_width(MAX_ROW_W)
        cta2.move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.assert_layout_safe(cta2, "vung4", "cta2")

        def flash_seg(a, b, color, sw=6):
            return flash_edge(Line(a, b, color=color, stroke_width=sw))

        # =========================== HỒI 1 ===========================
        self.add(title)
        self.speak("S01",
                   LaggedStart(Create(rect), FadeIn(lake), Create(arc), FadeIn(verts), FadeIn(dM), FadeIn(lM),
                               Create(md_d), Create(mp_d), FadeIn(q1), FadeIn(cta1), lag_ratio=0.25),
                   pause=0.32, max_anim=2.6)
        dyn.live()
        self.speak("S02",
                   Succession(theta.animate.set_value(1.85), theta.animate.set_value(2.25),
                              AnimationGroup(pulse(md_d), pulse(mp_d))),
                   pause=0.72, max_anim=3.0)
        dyn.freeze()
        self.mark_qa("01_hoi1_mo_dau")

        # =========================== HỒI 2a ===========================
        self.speak("S03", FadeOut(q1), FadeOut(cta1), FadeIn(br_AD), FadeIn(br_AB), FadeIn(p2a[0]),
                   pause=0.32)
        self.speak("S04", FadeOut(br_AB), FadeIn(br_E), FadeIn(dE), FadeIn(lE), FadeIn(p2a[1]), pause=0.32)
        self.speak("S05", FadeIn(br_P), FadeIn(dP), FadeIn(lP), FadeIn(p2a[2]), pause=0.32)
        dyn.refresh()
        dyn.live()
        self.speak("S06",
                   Succession(AnimationGroup(FadeOut(md_d), FadeOut(mp_d), FadeIn(ma), FadeIn(me),
                                             FadeIn(p2a[3])),
                              theta.animate.set_value(1.95), theta.animate.set_value(2.35)),
                   pause=0.72, max_anim=3.2)
        dyn.freeze()
        self.mark_qa("02_hoi2a_du_kien_hinh")

        # =========================== HỒI 2b ===========================
        dyn.refresh()
        self.speak("S07", FadeOut(VGroup(*p2a)), FadeOut(ma), FadeOut(me), FadeIn(md), FadeIn(mp),
                   FadeIn(p2b[0]), pause=0.32)
        self.speak("S08", FadeIn(p_md), FadeIn(p_mp), FadeIn(p2b[1]),
                   AnimationGroup(flash_seg(Mpt(), sD, ORANGE), flash_seg(Mpt(), sP, PURPLE)),
                   pause=0.32)
        self.speak("S09", pulse(dM), FadeIn(q2), pause=0.72)
        self.mark_qa("03_hoi2b_muc_tieu")

        # =========================== HỒI 3 ===========================
        self.speak("S10", FadeOut(VGroup(*p2b)), FadeOut(q2), FadeOut(br_AD), FadeOut(br_E), FadeOut(br_P),
                   FadeOut(p_md), FadeOut(p_mp), FadeIn(strip), Create(ax_x), Create(ax_y),
                   FadeIn(l_ax_x), FadeIn(l_ax_y), FadeIn(p3[0]), FadeIn(p3[1]), pause=0.32, max_anim=1.6)
        self.speak("S11", AnimationGroup(flash_seg(Mpt(), sD, ORANGE), flash_seg(Mpt(), sP, PURPLE)),
                   FadeIn(p3[2]), pause=0.72)
        self.mark_qa("04_hoi3_chien_luoc")

        # =========================== HỒI 4 - BƯỚC 1 ===========================
        dyn.refresh()
        self.speak("S12", FadeOut(VGroup(*p3)), FadeOut(md), FadeOut(mp), FadeIn(ma), FadeIn(me),
                   ReplacementTransform(lA, lAc), ReplacementTransform(lE, lEc),
                   ReplacementTransform(lD, lDc), ReplacementTransform(lP, lPc),
                   FadeIn(p41a[0]), FadeIn(p41a[1]), pause=0.32)
        self.speak("S13", AnimationGroup(flash_seg(Mpt(), sA, BLUE), flash_seg(Mpt(), sE, TEAL)),
                   FadeIn(p41a[2]), FadeIn(p41a[3]), pause=0.72)
        self.mark_qa("05_buoc1a_lap_pt")

        self.speak("S14", FadeOut(VGroup(*p41a[1:])), FadeIn(p41b[0]), FadeIn(p41b[1]), pause=0.32)
        self.speak("S15", FadeIn(dI), FadeIn(lI), Create(im), FadeIn(lR), FadeIn(p41b[2]), pause=0.32)
        self.speak("S16", arc.animate.set_stroke(width=6.2), FadeOut(ma), FadeOut(me), FadeIn(p41b[3]),
                   pause=0.72)
        self.mark_qa("06_buoc1b_nua_duong_tron")

        # =========================== HỒI 4 - BƯỚC 2 ===========================
        dyn.refresh()
        self.speak("S17", FadeOut(VGroup(t41, *p41b)), FadeOut(lR), FadeIn(md), FadeIn(mp),
                   FadeIn(p42a[0]), FadeIn(p42a[1]), pause=0.32)
        self.speak("S18", Create(ip), FadeIn(lIP), FadeIn(p42a[2]), pause=0.32)
        self.speak("S19", FadeIn(dK), FadeIn(lK), FadeIn(lIK), FadeIn(p42a[3]), pulse(dK), pause=0.72)
        self.mark_qa("07_buoc2a_diem_phu_K")

        dyn.refresh()
        self.speak("S20", FadeOut(VGroup(*p42a[1:])), FadeOut(md), FadeIn(mk), FadeIn(tri_imk),
                   FadeIn(tri_ipm), FadeIn(ang), FadeIn(p42b[0]), pause=0.32)
        self.speak("S21", AnimationGroup(flash_seg(sI, sK, PINK), flash_seg(sI, Mpt(), TEXT_SUB),
                                         flash_seg(Mpt(), sP, PURPLE)),
                   FadeIn(p42b[1]), FadeIn(p42b[2]), pause=0.32)
        dyn.live()
        self.speak("S22",
                   Succession(theta.animate(rate_func=smooth).set_value(1.45),
                              theta.animate(rate_func=smooth).set_value(2.35)),
                   FadeIn(p42b[3]), pause=0.72, max_anim=3.4)
        dyn.freeze()
        self.mark_qa("08_buoc2b_dong_dang")

        # =========================== HỒI 4 - BƯỚC 3 ===========================
        dyn.refresh()
        st["mp_op"] = 0.25
        self.speak("S23", FadeOut(VGroup(t42, *p42b)), FadeOut(tri_imk), FadeOut(tri_ipm), FadeOut(im),
                   FadeOut(ang), FadeOut(lIP), FadeOut(lIK), FadeIn(md),
                   mp.animate.set_stroke(opacity=0.25), FadeIn(p43[0]), FadeIn(p43[1]), pause=0.32)
        dyn.refresh()
        dyn.live()
        self.speak("S24", Succession(AnimationGroup(Create(dk), FadeIn(p43[2])),
                                     theta.animate(rate_func=smooth).set_value(TH_OPT)),
                   pause=0.32, max_anim=2.6)
        dyn.freeze()
        self.speak("S25", Succession(pulse(dD), pulse(dK), flash_seg(sA, pt(132, 0), TEXT_SUB, 4)),
                   FadeIn(p43[3]), pause=0.32, max_anim=2.2)
        dM0 = dot_at(sM0, AMBER, 0.11)
        self.speak("S26", FadeOut(lM), FadeOut(dM), FadeIn(dM0), FadeIn(lM0), FadeIn(halo), FadeIn(p43[4]),
                   pulse(dM0), pause=0.72)
        self.mark_qa("09_buoc3_keo_thang")

        # =========================== HỒI 4 - BƯỚC 4 ===========================
        self.speak("S27", FadeOut(VGroup(*p43)), FadeOut(mp), FadeIn(p44a[0]), FadeIn(p44a[1]), pause=0.32)
        self.speak("S28", pulse(dK), pulse(dD), FadeIn(p44a[2]), pause=0.32)
        self.speak("S29", flash_edge(arc, BLUE), FadeIn(p44a[3]), FadeIn(p44a[4]), pause=0.72)
        self.mark_qa("10_buoc4a_pt_s")

        drop = DashedLine(sM0, pt(X0, 0), color=TEXT_SUB, stroke_width=2.2, dash_length=0.08).set_z_index(4)
        l_x0 = tex_lab(r"x_0 \approx 60{,}27", TEXT_SUB, DOWN, pt(X0, 0), 0.42, 24)
        am_line = Line(sA, sM0, color=TEAL, stroke_width=6).set_z_index(6)
        l_am = tex_lab(r"69{,}6\,\text{m}", TEAL, fs=28)
        u_am = unit(sM0 - sA)
        l_am.move_to((sA + sM0) / 2 + np.array([-u_am[1], u_am[0], 0.0]) * 0.40)
        self.speak("S30", FadeOut(VGroup(*p44a[1:])), FadeIn(p44b[0]), pause=0.32)
        self.speak("S31", Create(drop), FadeIn(l_x0), FadeIn(p44b[1]), pause=0.32)
        self.speak("S32", FadeOut(drop), FadeOut(l_x0), Create(am_line), FadeIn(l_am), FadeIn(p44b[2]),
                   FadeIn(p44b[3]), pause=0.72)
        self.play(pulse(am_line), run_time=0.7)
        self.mark_qa("11_buoc4b_tinh_AM")

        # =========================== HỒI 5 ===========================
        self.speak("S33", FadeOut(strip), FadeOut(VGroup(t44, *p44b)), FadeIn(p5[0]), FadeIn(p5[1]),
                   pause=0.32)
        self.speak("S34", AnimationGroup(flash_seg(sD, sK, ORANGE), flash_seg(sA, sM0, TEAL)),
                   FadeIn(p5[2]), FadeIn(p5[3]), pause=0.72)
        self.mark_qa("12_hoi5_tong_ket")

        # =========================== HỒI 6 ===========================
        self.speak("S35", FadeOut(VGroup(*p5)), pulse(am_line), pulse(dM0), FadeIn(ans), pause=0.72)
        self.speak("S36", FadeIn(cta2), pause=0.45)
        self.mark_qa("13_hoi6_chot_dap_an")
