from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    # HỒI 1: MỞ ĐẦU & BỐI CẢNH
    ("s01", "Trong một cảnh phim hành động, đặc vụ bắn tia la-de phá khóa phòng thí nghiệm.", 0.32),
    ("s02", "Tia la-de phải bật qua tường kính rồi xuống sàn mới trúng mục tiêu, vậy đường đi ngắn nhất là bao nhiêu?", 0.72),

    # HỒI 2a: DỮ KIỆN VỊ TRÍ & KHÔNG GIAN
    ("s03", "Ta đặt bài toán trong không gian o ích y dét, với đơn vị trên mỗi trục là mét.", 0.32),
    ("s04", "Máy phát la-de đặt tại điểm A có tọa độ một, hai, năm, còn công tắc mục tiêu đặt tại B năm, bốn, ba.", 0.32),
    ("s05", "Sàn phòng là mặt phẳng o ích y có phương trình dét bằng không, còn tường kính là mặt phẳng P, ích cộng y trừ hai bằng không.", 0.32),
    ("s06", "Toàn bộ phòng thí nghiệm nằm trong miền ích cộng y trừ hai lớn hơn hoặc bằng không và dét không âm.", 0.72),

    # HỒI 2b: QUY LUẬT PHẢN XẠ & CÂU HỎI
    ("s07", "Tia la-de tuân theo định luật phản xạ như gương phẳng, đi theo đúng thứ tự bắt buộc.", 0.32),
    ("s08", "Trước tiên phản xạ qua tường kính P tại điểm M, rồi bật xuống sàn o ích y tại điểm N, sau đó mới chiếu trúng B.", 0.32),
    ("s09", "Đề bài hỏi tổng quãng đường ngắn nhất mà tia la-de đi được bằng bao nhiêu mét, làm tròn đến hàng phần trăm.", 0.72),

    # HỒI 3: CHIẾN LƯỢC DUỖI THẲNG QUA GƯƠNG PHẲNG
    ("s10", "Đường gấp khúc ba đoạn trong không gian rất khó tìm trực tiếp điểm M và N.", 0.32),
    ("s11", "Để duỗi thẳng tia la-de, ta lấy ảnh đối xứng A phẩy của A qua tường kính P, khi đó A M luôn bằng A phẩy M.", 0.32),
    ("s12", "Tương tự, lấy ảnh đối xứng B phẩy của B qua mặt sàn o ích y, khi đó N B luôn bằng N B phẩy.", 0.32),
    ("s13", "Nhờ vậy tổng đường đi biến thành đường gấp khúc A phẩy M N B phẩy, và ngắn nhất đúng khi bốn điểm thẳng hàng, bằng đoạn A phẩy B phẩy.", 0.72),

    # HỒI 4 - BƯỚC 1: TÌM A' ĐỐI XỨNG A QUA (P)
    ("s14", "Bước một, ta tìm tọa độ ảnh A phẩy đối xứng với A qua bức tường kính P.", 0.32),
    ("s15", "Mặt phẳng P có véc-tơ pháp tuyến là một, một, không, nên đường thẳng đi qua A vuông góc với P có dạng một cộng tê, hai cộng tê, và năm.", 0.32),
    ("s16", "Thay vào phương trình mặt phẳng P, ta được hai tê cộng một bằng không, suy ra tê bằng trừ một phần hai và hình chiếu H là một phần hai, ba phần hai, năm.", 0.32),
    ("s17", "Vì H là trung điểm của đoạn A A phẩy, lấy hai lần H trừ đi A, ta tìm được A phẩy có tọa độ không, một, năm.", 0.72),

    # HỒI 4 - BƯỚC 2: TÌM B' ĐỐI XỨNG B QUA (Oxy)
    ("s18", "Bước hai, ta tìm ảnh B phẩy đối xứng với điểm B qua mặt sàn o ích y.", 0.32),
    ("s19", "Do mặt sàn có phương trình dét bằng không, ta chỉ cần giữ nguyên ích, y và đổi dấu cao độ dét, được ngay B phẩy năm, bốn, trừ ba.", 0.72),

    # HỒI 4 - BƯỚC 3: KIỂM TRA THỨ TỰ & MIỀN PHÒNG (ANTI-TRAP)
    ("s20", "Bước ba là bước kiểm tra cực quan trọng để tránh bẫy đề bài, liệu đoạn A phẩy B phẩy có cắt tường trước rồi mới cắt sàn hay không?", 0.32),
    ("s21", "Ta có véc-tơ A phẩy B phẩy bằng năm, ba, trừ tám, nên mỗi điểm trên đoạn này có tọa độ năm tê, một cộng ba tê, và năm trừ tám tê.", 0.32),
    ("s22", "Giao với tường kính P cho tám tê trừ một bằng không, tức tê M bằng một phần tám, khi đó cao độ dét M bằng bốn, lớn hơn không.", 0.32),
    ("s23", "Giao với sàn o ích y cho năm trừ tám tê bằng không, tức tê N bằng năm phần tám, thỏa mãn ích cộng y trừ hai bằng bốn, lớn hơn không.", 0.32),
    ("s24", "Vì tê M nhỏ hơn tê N và cùng nằm giữa không với một, tia la-de đập tường trước, xuống sàn sau và đi trọn trong phòng thí nghiệm.", 0.72),

    # HỒI 4 - BƯỚC 4: TÍNH ĐỘ DÀI & BẪY LÀM TRÒN
    ("s25", "Bước bốn, ta tính ngay độ dài đoạn thẳng A phẩy B phẩy bằng căn bậc hai của năm bình cộng ba bình cộng trừ tám tất cả bình.", 0.32),
    ("s26", "Cộng lại ta được căn chín mươi tám, rút gọn bằng bảy căn hai mét.", 0.32),
    ("s27", "Đổi sang số thập phân là chín phẩy tám chín chín bốn chín, cẩn thận khi làm tròn đến hàng phần trăm sẽ thành chín phẩy chín mươi mét.", 0.72),

    # HỒI 5: TỔNG KẾT KHUNG TƯ DUY
    ("s28", "Tóm lại, với bài toán phản xạ liên tiếp qua hai mặt phẳng, ta nhớ ba bước, lấy đối xứng hai đầu, kiểm tra đúng thứ tự và miền phòng.", 0.32),
    ("s29", "Sau đó tính ngay độ dài đoạn thẳng nối hai ảnh đối xứng là ra quãng đường ngắn nhất.", 0.72),

    # HỒI 6: CHỐT ĐÁP ÁN & MỜI THEO DÕI KÊNH
    ("s30", "Vậy tổng quãng đường ngắn nhất mà tia la-de đi được là bảy căn hai, xấp xỉ chín phẩy chín mươi mét.", 0.72),
    ("s31", "Cùng theo dõi kênh Ga Toán Học để xem thêm các bài toán hay nhé.", 0.60),
]
PAUSES = {s[0]: s[2] for s in SEGMENTS}

INK = TEXT_MAIN

# --------------------------------------------------------------------------- #
# Phép chiếu 3D -> 2D (hệ trực chuẩn gắn góc tường (P) và sàn (Oxy))
# --------------------------------------------------------------------------- #
_ORG = np.array([-2.05, 2.28, 0.0])
_E_XI = np.array([0.86, -0.10, 0.0])
_E_ETA = np.array([0.46, 0.34, 0.0])
_E_Z = np.array([0.0, 0.36, 0.0])


def proj(p):
    x, y, z = float(p[0]), float(p[1]), float(p[2])
    xi = (x + y - 2.0) / np.sqrt(2.0)
    eta = (x - y) / np.sqrt(2.0)
    return _ORG + xi * _E_XI + eta * _E_ETA + z * _E_Z


def proj_local(xi, eta, z):
    return _ORG + xi * _E_XI + eta * _E_ETA + z * _E_Z


A_3d = np.array([1.0, 2.0, 5.0])
H_3d = np.array([0.5, 1.5, 5.0])
Ap_3d = np.array([0.0, 1.0, 5.0])
B_3d = np.array([5.0, 4.0, 3.0])
K_3d = np.array([5.0, 4.0, 0.0])
Bp_3d = np.array([5.0, 4.0, -3.0])
M_3d = np.array([0.625, 1.375, 4.0])
N_3d = np.array([3.125, 2.875, 0.0])
S2 = np.sqrt(2.0)
M_test_3d = np.array([1 + 0.75 / S2, 1 - 0.75 / S2, 2.6])
N_test_3d = np.array([1 + (3.4 - 0.85) / S2, 1 + (3.4 + 0.85) / S2, 0.0])


def tx(s, c=INK):
    return ("t", s, c)


def mx(s, c=INK):
    return ("m", s, c)


def row(*parts, **kw):
    return make_inline_row(list(parts), **kw)


def plabel(tex, anchor, direction, color, font_size=26, buff=0.12):
    """Nhãn điểm có nền kem mảnh, kẹp trong lề an toàn."""
    lab = MathTex(tex, font_size=font_size, color=color)
    lab.next_to(np.array(anchor), direction, buff=buff)
    if lab.get_left()[0] < -3.8:
        lab.shift(RIGHT * (-3.8 - lab.get_left()[0]))
    if lab.get_right()[0] > 3.8:
        lab.shift(LEFT * (lab.get_right()[0] - 3.8))
    bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.85, buff=0.04)
    g = VGroup(bg, lab)
    g.lab = lab
    return g


def pdot(p3, color, hollow=False, r=0.075):
    if hollow:
        return Dot(proj(p3), radius=r, color=color, fill_color=BG, fill_opacity=1).set_stroke(color, width=2.4)
    return Dot(proj(p3), radius=r, color=color)


# --------------------------------------------------------------------------- #
# Tia la-de: hạt sáng chạy A -> M -> N -> B theo ValueTracker
# --------------------------------------------------------------------------- #
def make_laser(s_trk, fade_trk):
    pts = [proj(A_3d), proj(M_3d), proj(N_3d), proj(B_3d)]
    lens = [float(np.linalg.norm(pts[i + 1] - pts[i])) for i in range(3)]
    total = sum(lens)
    cols = [BLUE, PURPLE, ORANGE]
    cum = [0.0, lens[0], lens[0] + lens[1]]

    def build():
        s, f = s_trk.get_value(), fade_trk.get_value()
        g = VGroup()
        if s <= 1e-4 or f <= 1e-4:
            return g
        d = s * total
        pos, ci = pts[0], 0
        for i in range(3):
            if d <= cum[i]:
                break
            e = min(d - cum[i], lens[i])
            end = pts[i] + (pts[i + 1] - pts[i]) * e / lens[i]
            g.add(Line(pts[i], end, color=cols[i], stroke_width=4.4, stroke_opacity=f))
            pos, ci = end, i
        for i in (1, 2):  # vòng sáng nở nhẹ lúc bật gương
            if d > cum[i]:
                k = float(np.clip((d - cum[i]) / 0.9, 0, 1))
                g.add(Circle(radius=0.10 + 0.38 * k, color=cols[i - 1 if i == 1 else 2],
                             stroke_width=3.0, stroke_opacity=(1 - k) * f))
        if d < total - 1e-3 or f > 0.5:
            g.add(Dot(pos, radius=0.17, color=cols[ci], fill_opacity=0.25 * f))
            g.add(Dot(pos, radius=0.085, color=cols[ci], fill_opacity=f).set_stroke(WHITE, width=2, opacity=f))
        return g

    return always_redraw(build)


class TiaLaserPhanXaOxyz(StudioMathScene):
    def say(self, sid, *anims, **kw):
        kw.setdefault("pause", PAUSES[sid])
        self.speak(sid, *anims, **kw)

    def construct(self):
        # ============================ HÌNH 3D ============================ #
        wall = Polygon(proj_local(0, -1.8, 0), proj_local(0, 1.8, 0), proj_local(0, 1.8, 5.5),
                       proj_local(0, -1.8, 5.5), color=BLUE, stroke_width=1.6,
                       fill_color=BLUE_FILL, fill_opacity=0.14)
        hatch = VGroup()
        for a, b in [((-1.8, 3.2), (-0.2, 5.0)), ((-1.8, 4.6), (1.0, 5.5)), ((-0.6, 0.2), (1.8, 2.8)),
                     ((0.4, 0.2), (1.8, 1.6)), ((-1.8, 1.4), (0.2, 3.7))]:
            hatch.add(Line(proj_local(0, a[0], a[1]), proj_local(0, b[0], b[1]),
                           color=BLUE, stroke_width=1.0, stroke_opacity=0.28))
        floor = Polygon(proj_local(0, -1.8, 0), proj_local(0, 1.8, 0), proj_local(5.45, 1.8, 0),
                        proj_local(5.45, -1.8, 0), color=ORANGE, stroke_width=1.6,
                        fill_color=ORANGE_FILL, fill_opacity=0.12)
        grid = VGroup()
        for xi in (1.09, 2.18, 3.27, 4.36):
            grid.add(Line(proj_local(xi, -1.8, 0), proj_local(xi, 1.8, 0), color=ORANGE,
                          stroke_width=1.0, stroke_opacity=0.20))
        for eta in (-1.2, -0.6, 0.0, 0.6, 1.2):
            grid.add(Line(proj_local(0, eta, 0), proj_local(5.45, eta, 0), color=ORANGE,
                          stroke_width=1.0, stroke_opacity=0.20))
        seam = Line(proj_local(0, -1.8, 0), proj_local(0, 1.8, 0), color=INK, stroke_width=3.6)
        ra = studio_right_angle(Line(proj_local(0, -0.3, 0), proj_local(0, -0.3, 1.6)),
                                Line(proj_local(0, -0.3, 0), proj_local(1.6, -0.3, 0)), length=0.3)
        lab_P = MathTex(r"(P):\ x+y-2=0", font_size=24, color=BLUE)
        lab_P.move_to([-2.2, 4.8, 0])
        lab_P.shift(RIGHT * (-1.5 - lab_P.get_right()[0]) + UP * (4.66 - lab_P.get_bottom()[1]))
        lab_Oxy = MathTex(r"(Oxy):\ z=0", font_size=24, color=ORANGE)
        lab_Oxy.move_to([-1.95, 1.27, 0])
        room = VGroup(floor, grid, wall, hatch, seam, ra)
        room_labels = VGroup(lab_P, lab_Oxy)

        dA, dB = pdot(A_3d, BLUE), pdot(B_3d, ORANGE)
        M_dot, N_dot = pdot(M_3d, BLUE), pdot(N_3d, ORANGE)
        lA = plabel(r"A(1;2;5)", proj(A_3d), UR, BLUE, 26, 0.12)
        lB = plabel(r"B(5;4;3)", proj(B_3d), UR, ORANGE, 26, 0.12)
        lM = plabel("M", proj(M_3d), DL, BLUE, 26, 0.14)
        lN = plabel("N", proj(N_3d), DOWN, ORANGE, 26, 0.16)

        # ---- trục Oxyz nhỏ ----
        O2 = proj([0, 0, 0])
        ax_x = Arrow(O2, proj([1.6, 0, 0]), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.16)
        ax_y = Arrow(O2, proj([0, 1.4, 0]), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.16)
        ax_z = Arrow(O2, proj([0, 0, 2.4]), buff=0, color=TEXT_SUB, stroke_width=2.2, tip_length=0.16)
        ax_lab = VGroup(
            MathTex("x", font_size=24, color=TEXT_SUB).next_to(ax_x.get_end(), UP, buff=0.1),
            MathTex("y", font_size=24, color=TEXT_SUB).next_to(ax_y.get_end(), DOWN, buff=0.05),
            MathTex("z", font_size=24, color=TEXT_SUB).next_to(ax_z.get_end(), UP, buff=0.05),
            MathTex("O", font_size=24, color=TEXT_SUB).next_to(O2, LEFT, buff=0.08),
        )
        axes3 = VGroup(ax_x, ax_y, ax_z, ax_lab)

        title = make_title("Tia laser phản xạ ngắn nhất", "trong Oxyz")

        # ============================ HỒI 1 ============================ #
        s_trk, fade_trk = ValueTracker(0.0), ValueTracker(1.0)
        laser = make_laser(s_trk, fade_trk)
        self.add(title)
        self.say("s01", AnimationGroup(FadeIn(floor), FadeIn(grid), FadeIn(wall), FadeIn(hatch),
                                       Create(seam), Create(ra), FadeIn(room_labels),
                                       FadeIn(dA), FadeIn(dB), lag_ratio=0.15))
        q1 = make_box(VGroup(row(tx("Tìm tổng quãng đường ngắn nhất")),
                             row(tx("từ"), mx("A", BLUE), tx("đến"), mx("B", ORANGE), mx("?"))
                             ).arrange(DOWN, buff=0.18), border_color=TEAL)
        q1.move_to([0, -2.9, 0])
        cta1 = row(tx("Cùng phân tích bài toán Oxyz thực tế", TEAL)).move_to([0, -6.8, 0])
        self.add(laser)
        self.assert_layout_safe(q1, "vung3", "q1")
        self.assert_layout_safe(cta1, "vung4", "cta1")
        self.say("s02", FadeIn(q1), FadeIn(cta1), s_trk.animate.set_value(1.0), max_anim=2.2)
        self.mark_qa("hoi1")

        # ============================ HỒI 2a ============================ #
        r1 = row(tx("Không gian"), mx("Oxyz,"), tx("đơn vị mỗi trục:"), mx(r"\text{m}"), text_size=27)
        r2 = row(tx("Máy phát"), mx("A(1;\\,2;\\,5),", BLUE), tx("mục tiêu"), mx("B(5;\\,4;\\,3)", ORANGE), text_size=27)
        r3 = row(tx("Sàn"), mx(r"(Oxy):\; z = 0,", ORANGE), tx("tường"), mx(r"(P):\; x + y - 2 = 0", BLUE), text_size=27)
        r4 = row(tx("Miền phòng:"), mx(r"x + y - 2 \ge 0,\; z \ge 0"), text_size=27)
        g2a = layout_left_column([r1, r2, r3, r4], top_y=-1.4)
        self.assert_layout_safe(g2a, "vung3", "hoi2a")
        self.say("s03", FadeOut(q1), FadeOut(cta1), fade_trk.animate.set_value(0.0),
                 FadeIn(axes3), FadeIn(r1))
        self.remove(laser)
        s_trk.set_value(0.0)
        fade_trk.set_value(1.0)
        self.say("s04", FadeIn(lA), FadeIn(lB), FadeIn(r2))
        self.say("s05", FadeIn(r3), AnimationGroup(flash_edge(wall, BLUE), flash_edge(floor, ORANGE)))
        self.say("s06", FadeIn(r4), AnimationGroup(pulse(wall), pulse(floor)))
        self.mark_qa("hoi2a")

        # ============================ HỒI 2b ============================ #
        b1 = row(tx("Thứ tự phản xạ:"), mx(r"A \to M \in (P) \to N \in (Oxy) \to B"), text_size=26)
        b2 = row(tx("Tuân theo định luật phản xạ ánh sáng như gương phẳng"), text_size=26)
        g2b_rows = layout_left_column([b1, b2], top_y=-1.4)
        self.assert_layout_safe(g2b_rows, "vung3", "hoi2b_rows")
        q2 = make_box(VGroup(row(tx("Tìm"), mx(r"L_{\min} = AM + MN + NB\;(\text{m})", TEAL)),
                             row(tx("(làm tròn đến hàng phần trăm)", TEXT_SUB))
                             ).arrange(DOWN, buff=0.18), border_color=TEAL)
        q2.move_to([0, -4.3, 0])
        self.assert_layout_safe(q2, "vung3", "q2")
        self.say("s07", FadeOut(g2a), FadeOut(axes3), FadeIn(b1), FadeIn(b2))
        self.add(laser)
        self.say("s08", FadeIn(M_dot), FadeIn(N_dot), FadeIn(lM), FadeIn(lN),
                 s_trk.animate.set_value(1.0), max_anim=2.2)
        self.say("s09", FadeIn(q2))
        self.mark_qa("hoi2b")

        # ============================ HỒI 3 ============================ #
        strip = make_strip_summary([mx("A(1;2;5)", BLUE), mx(r"\mid", TEXT_SUB), mx("B(5;4;3)", ORANGE), mx(r"\mid", TEXT_SUB),
                                    mx(r"(P):\; x+y-2=0", BLUE), mx(r"\mid", TEXT_SUB), mx(r"(Oxy):\; z=0", ORANGE)])
        self.assert_layout_safe(strip, "vung2", "strip")
        h1 = row(tx("Ý tưởng chìa khóa: Duỗi thẳng qua gương phẳng", TEAL), text_size=27)
        h2 = row(tx("Lấy"), mx("A'", BLUE), tx("đối xứng"), mx("A", BLUE), tx("qua"),
                 mx(r"(P) \Rightarrow AM = A'M", BLUE), text_size=27)
        h3 = row(tx("Lấy"), mx("B'", ORANGE), tx("đối xứng"), mx("B", ORANGE), tx("qua"),
                 mx(r"(Oxy) \Rightarrow NB = NB'", ORANGE), text_size=27)
        h4 = row(mx(r"L = A'M + MN + NB' \ge A'B'", PURPLE), text_size=27)
        g3 = layout_left_column([h1, h2, h3, h4], top_y=-1.4)
        self.assert_layout_safe(g3, "vung3", "hoi3")

        # --- đường gấp khúc có thể duỗi (ValueTracker u) ---
        u = ValueTracker(0.0)
        vr = ValueTracker(0.0)   # độ hiện đường thật
        va = ValueTracker(0.0)   # độ hiện nhánh ảnh A'
        vb = ValueTracker(0.0)   # độ hiện nhánh ảnh B'

        def Mc():
            return (1 - u.get_value()) * M_test_3d + u.get_value() * M_3d

        def Nc():
            return (1 - u.get_value()) * N_test_3d + u.get_value() * N_3d

        def real_path():
            o = vr.get_value()
            return VGroup(
                Line(proj(A_3d), proj(Mc()), color=BLUE, stroke_width=3.6, stroke_opacity=o),
                Line(proj(Mc()), proj(Nc()), color=PURPLE, stroke_width=3.6, stroke_opacity=o),
                Line(proj(Nc()), proj(B_3d), color=ORANGE, stroke_width=3.6, stroke_opacity=o),
            )

        def img_a():
            o = va.get_value()
            return DashedLine(proj(Ap_3d), proj(Mc()), color=BLUE, stroke_width=3.0, stroke_opacity=o,
                              dash_length=0.12, dashed_ratio=0.55) if o > 1e-3 else VGroup()

        def img_b():
            o = vb.get_value()
            return DashedLine(proj(Nc()), proj(Bp_3d), color=ORANGE, stroke_width=3.0, stroke_opacity=o,
                              dash_length=0.12, dashed_ratio=0.55) if o > 1e-3 else VGroup()

        real_mob, img_a_mob, img_b_mob = always_redraw(real_path), always_redraw(img_a), always_redraw(img_b)
        Mu = Dot(radius=0.075, color=BLUE).add_updater(lambda m: m.move_to(proj(Mc())))
        Nu = Dot(radius=0.075, color=ORANGE).add_updater(lambda m: m.move_to(proj(Nc())))
        Mu.set_opacity(0)
        Nu.set_opacity(0)
        Mu.move_to(proj(M_test_3d))
        Nu.move_to(proj(N_test_3d))
        lMu_mob = MathTex("M", font_size=26, color=BLUE)
        lNu_mob = MathTex("N", font_size=26, color=ORANGE)
        lMu_mob.add_updater(lambda m: m.next_to(Mu.get_center(), DL, buff=0.14))
        lNu_mob.add_updater(lambda m: m.next_to(Nu.get_center(), DOWN, buff=0.16))
        lMu_mob.set_opacity(0)
        lNu_mob.set_opacity(0)
        lMu_mob.next_to(proj(M_test_3d), DL, buff=0.14)
        lNu_mob.next_to(proj(N_test_3d), DOWN, buff=0.16)

        # ảnh đối xứng
        dAp = pdot(Ap_3d, BLUE, hollow=True)
        dBp = pdot(Bp_3d, ORANGE, hollow=True)
        lAp_s = plabel("A'", proj(Ap_3d), UL, BLUE, 26, 0.12)
        lBp_s = plabel("B'", proj(Bp_3d), RIGHT, ORANGE, 26, 0.14)
        AB_line = Line(proj(Ap_3d), proj(Bp_3d), color=PURPLE, stroke_width=4.4, stroke_opacity=0.55)
        AA_line = DashedLine(proj(A_3d), proj(Ap_3d), color=BLUE, stroke_width=2.0, stroke_opacity=0.75,
                             dash_length=0.1, dashed_ratio=0.5)
        BB_line = DashedLine(proj(B_3d), proj(Bp_3d), color=ORANGE, stroke_width=2.0, stroke_opacity=0.75,
                             dash_length=0.1, dashed_ratio=0.5)

        # s10: tắt tia thật, hiện đường gấp khúc thử M_test, N_test
        self.add(AB_line)
        AB_line.set_opacity(0)
        self.add(img_a_mob, img_b_mob, real_mob, Mu, Nu, lMu_mob, lNu_mob)
        self.say("s10", FadeOut(q2), FadeOut(b1), FadeOut(b2), FadeIn(strip), FadeIn(h1),
                 fade_trk.animate.set_value(0.0),
                 FadeOut(M_dot), FadeOut(N_dot), FadeOut(lM), FadeOut(lN),
                 vr.animate.set_value(1.0),
                 Mu.animate.set_opacity(1), Nu.animate.set_opacity(1),
                 lMu_mob.animate.set_opacity(1), lNu_mob.animate.set_opacity(1))
        self.remove(laser)
        self.say("s11", FadeIn(h2), FadeIn(dAp), FadeIn(lAp_s), Create(AA_line), va.animate.set_value(1.0))
        self.say("s12", FadeIn(h3), FadeIn(dBp), FadeIn(lBp_s), Create(BB_line), vb.animate.set_value(1.0))
        self.say("s13", FadeIn(h4),
                 Succession(AB_line.animate(run_time=0.5).set_opacity(0.55),
                            u.animate(run_time=2.3, rate_func=smooth).set_value(1.0)),
                 max_anim=3.2)
        self.mark_qa("hoi3")

        # ============================ HỒI 4 - BƯỚC 1 ============================ #
        c1 = row(tx("Bước 1: Tìm ảnh đối xứng", TEAL), mx("A'", BLUE), tx("qua", TEAL), mx("(P)", BLUE))
        c2 = row(mx("(P)", BLUE), tx("có"), mx(r"\vec{n}_P = (1;\,1;\,0) \Rightarrow d_1: (1+t;\; 2+t;\; 5)"))
        c3 = row(mx(r"H = d_1 \cap (P) \Rightarrow (1+t) + (2+t) - 2 = 0"))
        c4 = row(mx(r"\Leftrightarrow 2t + 1 = 0 \Leftrightarrow t = -\tfrac{1}{2} \Rightarrow H\!\left(\tfrac{1}{2};\, \tfrac{3}{2};\, 5\right)"))
        c5 = row(mx(r"A' = 2H - A = (0;\,1;\,5)", BLUE))
        g41 = layout_left_column([c1, c2, c3, c4, c5], top_y=-1.3, buff=0.26)
        self.assert_layout_safe(g41, "vung3", "buoc1")
        dH = pdot(H_3d, PURPLE)
        lH = plabel("H", proj(H_3d), UP, PURPLE, 22, 0.14)
        lAp_f = plabel(r"A'(0;1;5)", proj(Ap_3d), UL, BLUE, 24, 0.12)
        self.say("s14", FadeOut(g3), FadeIn(c1))
        self.say("s15", FadeIn(c2), pulse(AA_line))
        self.say("s16", FadeIn(c3), FadeIn(c4), FadeIn(dH), FadeIn(lH), max_anim=1.6)
        self.say("s17", FadeIn(c5), ReplacementTransform(lAp_s, lAp_f), pulse(dAp))
        self.mark_qa("buoc1")

        # ============================ HỒI 4 - BƯỚC 2 ============================ #
        d1 = row(tx("Bước 2: Tìm ảnh đối xứng", TEAL), mx("B'", ORANGE), tx("qua", TEAL), mx("(Oxy)", ORANGE), text_size=27)
        d2 = row(tx("Mặt sàn"), mx("(Oxy)", ORANGE), tx("có phương trình"), mx("z = 0"), text_size=27)
        d3 = row(tx("Đối xứng qua"), mx("(Oxy)", ORANGE), tx(": giữ nguyên"), mx("x, y,"), tx("đổi dấu"), mx("z"), text_size=27)
        d4 = row(mx(r"B(5;\,4;\,3) \Rightarrow B'(5;\,4;\,-3)", ORANGE), text_size=27)
        g42 = layout_left_column([d1, d2, d3, d4], top_y=-1.4)
        self.assert_layout_safe(g42, "vung3", "buoc2")
        dK = pdot(K_3d, ORANGE)
        lK = plabel("K", proj(K_3d), RIGHT, ORANGE, 22, 0.12)
        lBp_f = plabel(r"B'(5;4;-3)", proj(Bp_3d), RIGHT, ORANGE, 22, 0.12)
        BK_line = DashedLine(proj(B_3d), proj(K_3d), color=ORANGE, stroke_width=2.0, stroke_opacity=0.75,
                             dash_length=0.1, dashed_ratio=0.5)
        self.say("s18", FadeOut(g41), FadeOut(dH), FadeOut(lH), FadeIn(d1))
        self.say("s19", FadeIn(d2), FadeIn(d3), FadeIn(d4), FadeIn(dK), FadeIn(lK),
                 ReplacementTransform(lBp_s, lBp_f), Create(BK_line), max_anim=1.6)
        self.mark_qa("buoc2")

        # ============================ HỒI 4 - BƯỚC 3 ============================ #
        e1 = row(tx("Bước 3: Kiểm tra thứ tự phản xạ & miền phòng", TEAL), text_size=24)
        e2 = row(mx(r"\overrightarrow{A'B'} = (5;\,3;\,-8) \Rightarrow A'B': (5t;\; 1+3t;\; 5-8t)"), text_size=24)
        e3 = row(mx(r"M \in (P): 8t - 1 = 0 \Rightarrow t_M = \tfrac{1}{8},\; z_M = 4 > 0", BLUE), text_size=24)
        e4 = row(mx(r"N \in (Oxy): 5 - 8t = 0 \Rightarrow t_N = \tfrac{5}{8},\; x_N + y_N - 2 = 4 > 0", ORANGE), text_size=24)
        e5 = row(mx(r"0 < t_M < t_N < 1", PURPLE), tx("— Đúng thứ tự và nằm trọn trong phòng!", PURPLE), text_size=24)
        g43 = layout_left_column([e1, e2, e3, e4, e5], top_y=-1.4, buff=0.28)
        self.assert_layout_safe(g43, "vung3", "buoc3")
        t_trk = ValueTracker(0.0)

        def tpt():
            t = t_trk.get_value()
            return Dot(proj(Ap_3d + t * (Bp_3d - Ap_3d)), radius=0.11, color=PURPLE).set_stroke(WHITE, width=2)

        tdot = always_redraw(tpt)
        tM = plabel(r"t_M=\tfrac{1}{8}", proj(M_3d), LEFT, PURPLE, 22, 0.55)
        tN = plabel(r"t_N=\tfrac{5}{8}", proj(N_3d), UP, PURPLE, 22, 0.42)
        self.say("s20", FadeOut(g42), FadeOut(dK), FadeOut(lK), FadeIn(e1))
        self.say("s21", FadeIn(e2), FadeIn(tdot))
        self.say("s22", FadeIn(e3), t_trk.animate(rate_func=smooth).set_value(1 / 8), FadeIn(tM))
        self.say("s23", FadeIn(e4), FadeOut(tM), t_trk.animate(rate_func=smooth).set_value(5 / 8), FadeIn(tN))
        self.say("s24", FadeIn(e5), FadeOut(tN), t_trk.animate(rate_func=smooth).set_value(1.0))
        self.mark_qa("buoc3")

        # ============================ HỒI 4 - BƯỚC 4 ============================ #
        f1 = row(tx("Bước 4: Tính tổng quãng đường ngắn nhất", TEAL))
        f2 = row(mx(r"L_{\min} = A'B' = \sqrt{5^2 + 3^2 + (-8)^2}"))
        f3 = row(mx(r"L_{\min} = \sqrt{25 + 9 + 64} = \sqrt{98} = 7\sqrt{2}\;(\text{m})", PURPLE))
        f4 = row(mx(r"7\sqrt{2} \approx 9{,}89949\ldots \approx 9{,}90\;(\text{m})"))
        f5 = row(tx("(làm tròn đến hàng phần trăm)", TEXT_SUB), text_size=26)
        g44 = layout_left_column([f1, f2, f3, f4, f5], top_y=-1.4)
        self.assert_layout_safe(g44, "vung3", "buoc4")
        self.say("s25", FadeOut(g43), FadeOut(tdot), FadeIn(f1), FadeIn(f2))
        self.say("s26", FadeIn(f3))
        self.say("s27", FadeIn(f4), FadeIn(f5))
        self.mark_qa("buoc4")

        # ============================ HỒI 5 ============================ #
        k1 = row(tx("1. Lấy ảnh đối xứng hai đầu qua từng mặt phẳng"), mx("(A', B')"), text_size=24)
        k2 = row(tx("2. Kiểm tra đoạn"), mx("A'B'"), tx("cắt đúng thứ tự và thuộc miền phòng"), text_size=24)
        k3 = row(tx("3. Quãng đường ngắn nhất bằng"), mx(r"L_{\min} = A'B'", PURPLE), text_size=24)
        g5 = layout_left_column([k1, k2, k3], top_y=-1.6, buff=0.5)
        self.assert_layout_safe(g5, "vung3", "hoi5")
        self.say("s28", FadeOut(g44), FadeOut(strip), FadeIn(k1), FadeIn(k2))
        self.say("s29", FadeIn(k3))
        self.mark_qa("hoi5")

        # ============================ HỒI 6 ============================ #
        ans = make_box(row(tx("Đáp số:", TEXT_MAIN), mx(r"L_{\min} = 7\sqrt{2} \approx 9{,}90\;\text{m}", TEXT_MAIN)),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=1.0)
        ans.move_to([0, -3.4, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        cta2 = row(tx("Theo dõi kênh Ga Toán Học để xem thêm các bài toán hay", TEAL), text_size=26)
        cta2.scale_to_fit_width(min(cta2.width, 7.4)).move_to([0, -6.8, 0])
        self.assert_layout_safe(cta2, "vung4", "cta2")
        s_trk.set_value(0.0)
        fade_trk.set_value(1.0)
        laser2 = make_laser(s_trk, fade_trk)
        self.add(laser2)
        self.say("s30", FadeOut(g5), FadeIn(ans),
                 Succession(s_trk.animate(run_time=1.5).set_value(1.0), pulse(dB)),
                 max_anim=2.3)
        self.say("s31", FadeIn(cta2))
        self.mark_qa("hoi6")
        self.wait(0.8)
