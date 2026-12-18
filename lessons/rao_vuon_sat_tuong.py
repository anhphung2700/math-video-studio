from manim import *
from studio_core import *
import numpy as np

DE_BAI = ("Bác An có bốn mươi mét lưới để rào một mảnh vườn hình chữ nhật sát một bức tường dài. "
          "Cạnh sát tường không cần rào. "
          "Hỏi diện tích lớn nhất của mảnh vườn bằng bao nhiêu mét vuông?")

SEGMENTS = [
    # Hồi 1 - Hook + đọc nguyên văn đề
    ("s1_0", "Cùng một cuộn lưới, rào khéo một chút là được thêm cả trăm mét vuông."),
    ("s1_1", "Bác An có bốn mươi mét lưới để rào một mảnh vườn hình chữ nhật sát một bức tường dài. "
             "Cạnh sát tường không cần rào."),
    ("s1_2", "Hỏi diện tích lớn nhất của mảnh vườn bằng bao nhiêu mét vuông?"),
    # Hồi 2 - Tóm tắt & dựng hình
    ("s2_1", "Tóm tắt lại, bốn mươi mét lưới chỉ rào ba cạnh, cạnh thứ tư là bức tường."),
    ("s2_2", "Gọi cạnh vuông góc với tường là ích mét. Hai cạnh này tốn hai ích, "
             "nên cạnh song song với tường dài bốn mươi trừ hai ích."),
    ("s2_3", "Ta cần tìm diện tích lớn nhất của mảnh vườn."),
    # Hồi 3 - Định hướng & Bước 1
    ("s3_0", "Hướng đi là đưa diện tích về một hàm bậc hai theo ích, rồi tìm đỉnh của nó."),
    ("s3_1", "Bước một. Cạnh song song tường phải dương, nên ích lớn hơn không và nhỏ hơn hai mươi."),
    ("s3_2", "Diện tích hình chữ nhật bằng chiều rộng nhân chiều dài."),
    ("s3_3", "Trên hình, chiều rộng là ích, chiều dài là bốn mươi trừ hai ích."),
    ("s3_4", "Thay vào, ta được ét bằng ích nhân bốn mươi trừ hai ích, "
             "rút gọn thành âm hai ích bình phương cộng bốn mươi ích."),
    # Hồi 4 - Bước 2
    ("s4_1", "Bước hai. Hàm bậc hai có a bằng âm hai, nhỏ hơn không, nên đạt lớn nhất tại đỉnh."),
    ("s4_2", "Hoành độ đỉnh là trừ bê chia hai a, bằng trừ bốn mươi chia âm bốn, bằng mười."),
    ("s4_3", "Thử kéo ích từ nhỏ đến lớn: vườn quá dẹt hay quá sâu đều nhỏ, đẹp nhất khi ích bằng mười."),
    ("s4_4", "Thay ích bằng mười, ta được ét bằng mười nhân hai mươi, bằng hai trăm mét vuông."),
    # Hồi 5 - Tổng kết khung tư duy
    ("s5_1", "Khung tư duy cho dạng này: đặt ẩn cho một cạnh, dùng tổng chiều dài lưới để biểu diễn cạnh còn lại."),
    ("s5_2", "Diện tích thành hàm bậc hai có a âm, giá trị lớn nhất nằm ngay tại đỉnh."),
    # Hồi 6 - Đáp án & CTA
    ("s6_1", "Vậy diện tích lớn nhất là hai trăm mét vuông, khi vườn rộng mười mét, dài hai mươi mét. "
             "Theo dõi kênh Ga Toán Học để xem thêm nhiều bài toán thực tế."),
]

INK = TEXT_MAIN
K = 0.16                       # 1 m = 0.16 đơn vị khung
WALL_Y = 4.55
WALL_HALF = 3.5
TEXT_SZ = 30


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts), text_size=TEXT_SZ)


def area(x):
    return x * (40 - 2 * x)


# Kiểm toán học trước khi render
assert area(10) == 200
assert all(area(10) >= area(x / 10) for x in range(1, 200))
assert -40 / (2 * -2) == 10


def corners(x):
    half = (40 - 2 * x) * K / 2
    top, bot = WALL_Y, WALL_Y - x * K
    return (np.array([-half, top, 0]), np.array([-half, bot, 0]),
            np.array([half, bot, 0]), np.array([half, top, 0]))


class RaoVuonSatTuongScene(StudioMathScene):
    def construct(self):
        title = make_title("Rào vườn sát tường")
        step = make_step_label("Đề bài")
        self.add(title)

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        # ================= HỒI 1: HOOK + ĐỀ =================
        sz, pt = 30, 0.62
        p1 = make_paragraph([T("Bác An có"), M_(r"40\text{ m}"), T("lưới để rào một mảnh vườn hình chữ nhật"
                             " sát một bức tường dài. Cạnh sát tường không cần rào.")], text_size=sz, pitch=pt)
        p2 = make_paragraph([T("Hỏi diện tích lớn nhất của mảnh vườn bằng bao nhiêu mét vuông?")],
                            text_size=sz, pitch=pt)
        top = Z2_STAGE[1] - 0.4
        for para, gap in ((p1, 0.5), (p2, 0)):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        page = VGroup(p1, p2)
        self.assert_layout_safe(page, "vung2_3", "de_bai")

        self.speak("s1_0", smooth_write(title[0]), smooth_reveal(step), max_anim=1.6)
        self.speak("s1_1", smooth_write(page, lag_ratio=0.04), p2.animate.set_opacity(0.28), max_anim=3.2)
        self.speak("s1_2", p1.animate.set_opacity(0.28), p2.animate.set_opacity(1), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT + HÌNH =================
        xt = ValueTracker(6.0)
        wall = Line([-WALL_HALF, WALL_Y, 0], [WALL_HALF, WALL_Y, 0], color=INK, stroke_width=5)
        hatch = VGroup(*[Line([x0, WALL_Y + 0.02, 0], [x0 + 0.22, WALL_Y + 0.24, 0], color=TEXT_SUB,
                              stroke_width=1.6) for x0 in np.arange(-WALL_HALF, WALL_HALF - 0.1, 0.28)])
        wall_lab = make_inline_row([("t", "bức tường", TEXT_SUB)], text_size=24)
        wall_lab.next_to(hatch, UP, buff=0.1).align_to(hatch, RIGHT)

        def garden():
            a, b, c, d = corners(xt.get_value())
            fill = Polygon(a, b, c, d, stroke_width=0, fill_color=BLUE_FILL, fill_opacity=BLUE_FILL_OPACITY)
            fence = VMobject(color=ORANGE, stroke_width=5).set_points_as_corners([a, b, c, d])
            return VGroup(fill, fence)

        def dims():
            a, b, c, d = corners(xt.get_value())
            return VGroup(dimension_brace(a, b, "x", offset=-0.36, font_size=38),
                          dimension_brace(b, c, "40 - 2x", offset=-0.36, font_size=38))

        g_garden = always_redraw(garden)
        g_dims = always_redraw(dims)
        stage = VGroup(wall, hatch, wall_lab)

        r1 = row(T("Lưới"), M_(r"40\text{ m}"), T("rào ba cạnh, cạnh thứ tư là tường."))
        r2 = row(T("Đặt rộng"), M_(r"x\text{ m}"), T("thì dài"), M_(r"40 - 2x\text{ m}.", ORANGE))
        g2 = layout_left_column([r1, r2], top_y=-1.12, buff=0.32)
        q_box = make_box(row(T("Tìm diện tích lớn nhất"), M_(r"S_{\max}.")), border_color=TEAL)
        q_box.move_to([0, -3.9, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak("s2_1", FadeOut(page, shift=UP * 0.3), new_step("Tóm tắt đề"),
                   LaggedStart(Create(wall), Create(hatch, lag_ratio=0.05), FadeIn(wall_lab),
                               Create(g_garden), lag_ratio=0.3),
                   smooth_write(r1), max_anim=2.4)
        self.speak("s2_2", FadeIn(g_dims), smooth_write(r2), max_anim=1.8)
        self.speak("s2_3", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3: ĐỊNH HƯỚNG + BƯỚC 1 =================
        a0 = row(T("Đưa"), M_("S"), T("về hàm bậc hai theo"), M_("x,"), T("rồi tìm đỉnh."))
        g30 = layout_left_column([a0], top_y=-1.12)
        self.assert_layout_safe(g30, "vung3", "dinh_huong")
        self.speak("s3_0", FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08),
                   new_step("Định hướng"), smooth_write(a0), pause=0.72)

        b1 = row(T("Vì"), M_("40 - 2x > 0"), T("nên"), M_("0 < x < 20.", TEAL))
        b2 = row(T("Diện tích bằng rộng nhân dài."))
        b3 = row(T("Trên hình, rộng là"), M_("x,"), T("dài là"), M_("40 - 2x.", ORANGE))
        b4 = row(T("Thay vào:"), M_("S(x)"), M_("= x(40 - 2x)"))
        b5 = row(M_(r"= -2x^2 + 40x.", BLUE))
        g31 = layout_left_column([b1, b2, b3, b4, b5], top_y=-1.12, buff=0.26)
        b5.shift([b4[2].get_left()[0] - b5.get_left()[0], 0, 0])
        self.assert_layout_safe(g31, "vung3", "buoc1")
        self.speak("s3_1", FadeOut(g30, shift=UP * 0.08), new_step("Bước 1 · Lập hàm diện tích"),
                   smooth_write(b1), max_anim=1.6)
        self.speak("s3_2", smooth_write(b2))
        self.speak("s3_3", smooth_write(b3), flash_edge(garden()[1], AMBER), max_anim=1.6)
        self.speak("s3_4", LaggedStart(smooth_write(b4), smooth_write(b5), lag_ratio=0.6),
                   pause=0.72, max_anim=2.4)
        self.mark_qa("hoi3_buoc1")

        # ================= HỒI 4: BƯỚC 2 =================
        c1 = row(T("Vì"), M_("a = -2 < 0"), T("nên"), M_("S"), T("lớn nhất tại đỉnh."))
        c2 = row(T("Hoành độ đỉnh:"), M_(r"x = -\dfrac{b}{2a} = -\dfrac{40}{2\cdot(-2)} = 10.", TEAL))
        c3 = row(T("Thay"), M_("x = 10{:}"), M_(r"S = 10 \cdot 20 = 200\text{ m}^2.", BLUE))
        g4 = layout_left_column([c1, c2, c3], top_y=-1.12, buff=0.34)
        self.assert_layout_safe(g4, "vung3", "buoc2")

        def readout():
            x = xt.get_value()
            r = make_inline_row([("m", rf"x = {x:.1f}".replace(".", "{,}"), INK),
                                 ("m", rf"\;\Rightarrow\; S = {area(x):.0f}\text{{ m}}^2", BLUE)],
                                text_size=28)
            r.move_to([0, 1.05, 0])
            return r

        g_read = always_redraw(readout)
        self.speak("s4_1", FadeOut(g31, shift=UP * 0.08), new_step("Bước 2 · Tìm giá trị lớn nhất"),
                   smooth_write(c1), max_anim=1.6)
        self.speak("s4_2", smooth_write(c2), max_anim=1.8)
        self.add(g_read)
        self.speak("s4_3", Succession(xt.animate(rate_func=smooth).set_value(2.5),
                                      xt.animate(rate_func=smooth).set_value(16.5),
                                      xt.animate(rate_func=smooth).set_value(10.0)),
                   max_anim=5.0)
        self.speak("s4_4", smooth_write(c3), flash_edge(garden()[1], AMBER), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi4_buoc2")

        # ================= HỒI 5: TỔNG KẾT =================
        d1 = row(T("Đặt ẩn một cạnh, suy cạnh kia từ tổng lưới."))
        d2 = row(M_("S"), T("bậc hai có"), M_("a < 0"), T("nên lớn nhất tại đỉnh."))
        g5 = layout_left_column([d1, d2], top_y=-1.12, buff=0.34)
        self.assert_layout_safe(g5, "vung3", "tong_ket")
        self.speak("s5_1", FadeOut(g4, shift=UP * 0.08), new_step("Tổng kết cách nghĩ"),
                   smooth_write(d1), max_anim=1.8)
        self.speak("s5_2", smooth_write(d2), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: ĐÁP ÁN + CTA =================
        ans = make_box(VGroup(row(T("Đáp số:", ANS_BORDER), M_(r"S_{\max} = 200\text{ m}^2")),
                              row(T("khi rộng"), M_(r"10\text{ m},"), T("dài"), M_(r"20\text{ m}."))
                              ).arrange(DOWN, buff=0.18),
                       fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -2.9, 0])
        cta = make_inline_row([("t", "Theo dõi Ga Toán Học để xem thêm bài hay.", TEXT_SUB)], text_size=26)
        cta.move_to([0, -6.7, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s6_1", FadeOut(g5, shift=UP * 0.08), new_step("Đáp số"),
                   smooth_reveal(ans), smooth_reveal(cta), pause=1.0, max_anim=1.8)
        self.mark_qa("hoi6_dap_an")
