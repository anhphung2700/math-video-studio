from manim import *
from studio_core import *
import numpy as np
from itertools import product
from math import comb

SEGMENTS = [
    # Hồi 1 - hook + đề
    ("h1_1", "Thêm đúng một nhịp ray ảo, bài đếm tàu lượn khó này gọn hẳn."),
    ("h1_2", "Tuyến tàu lượn nối ga A với ga Bê, cả hai nằm ở mặt đất. Tuyến gồm mười sáu nhịp, "
             "mỗi nhịp đi lên hoặc đi xuống đúng một đơn vị, và không bao giờ thấp hơn mặt đất."),
    ("h1_3", "Thiết kế phải có đúng bốn đỉnh dốc, tức là vị trí chuyển từ đi lên sang đi xuống."),
    ("h1_4", "Ngay sau mỗi đỉnh là một đoạn đổ dốc gồm các nhịp đi xuống liên tiếp. "
             "Trên mỗi đoạn đổ dốc, ta chọn đúng một nhịp để lắp cảm biến giảm tốc."),
    ("h1_5", "Hỏi có bao nhiêu phương án, biết khác hình dạng đường ray hoặc khác vị trí cảm biến "
             "đều tính là khác nhau."),
    # Hồi 2 - tóm tắt
    ("h2_1", "Dựng một phương án mẫu. Đầu và cuối đều ở mặt đất, nên mười sáu nhịp gồm tám nhịp lên và tám nhịp xuống."),
    ("h2_2", "Đường ray có bốn đỉnh, sau mỗi đỉnh là một đoạn đổ dốc, trên đó gắn một cảm biến màu cam."),
    ("h2_3", "Ta cần đếm số cặp gồm hình dạng đường ray và vị trí của bốn cảm biến."),
    # Bước 1
    ("b1_1", "Bước một, mã hóa. Bốn đỉnh chia đường ray thành bốn khối, "
             "mỗi khối gồm một đoạn đi lên rồi một đoạn đổ dốc."),
    ("b1_2", "Gọi độ dài đoạn lên là a i, đoạn đổ dốc là đê i, đều ít nhất bằng một. "
             "Tổng các a bằng tám, tổng các đê cũng bằng tám."),
    ("b1_3", "Đoạn đổ dốc dài đê i nhịp thì có đê i cách gắn cảm biến. "
             "Vậy mỗi hình dạng cho tích đê một, đê hai, đê ba, đê bốn phương án."),
    ("b1_4", "Cái khó duy nhất là điều kiện không xuống dưới mặt đất. Ta khử nó bằng một mẹo nhỏ."),
    # Bước 2
    ("b2_1", "Bước hai, thêm một nhịp lên ảo ngay trước ga A. Cả đường ray được nâng lên đúng một đơn vị."),
    ("b2_2", "Điều kiện không thấp hơn mặt đất trở thành: sau nhịp đầu tiên, "
             "đường ray luôn nằm hẳn phía trên mặt đất."),
    ("b2_3", "Đường mới có chín nhịp lên, tám nhịp xuống, kết thúc ở độ cao một, "
             "và vẫn gồm bốn khối lên rồi xuống."),
    # Bước 3
    ("b3_1", "Bước ba, tạm bỏ điều kiện mặt đất, đếm mọi dãy bốn khối có gắn cảm biến."),
    ("b3_2", "Bốn đoạn lên có tổng chín, mỗi đoạn ít nhất một. Theo chia kẹo, "
             "có tổ hợp chập ba của tám, bằng năm mươi sáu cách."),
    ("b3_3", "Cảm biến chia đoạn đổ dốc thành ích i nhịp phía trước, nhịp gắn cảm biến, và y i nhịp phía sau."),
    ("b3_4", "Tám số ích, y không âm có tổng bằng tám trừ bốn, bằng bốn. "
             "Nên có tổ hợp chập bảy của mười một, bằng ba trăm ba mươi cách."),
    ("b3_5", "Tổng cộng có năm mươi sáu nhân ba trăm ba mươi, bằng mười tám nghìn bốn trăm tám mươi dãy."),
    # Bước 4
    ("b4_1", "Bước bốn, xoay vòng. Lấy một dãy bất kỳ, chuyển khối đầu xuống cuối, "
             "ta được bốn cách xoay, cảm biến đi theo khối."),
    ("b4_2", "Đường đi lên tổng cộng một đơn vị. Xuất phát ngay sau điểm thấp nhất, "
             "nếu nhiều điểm thấp nhất thì lấy điểm cuối cùng, đường luôn nằm trên mặt đất."),
    ("b4_3", "Các cách xoay còn lại đều chạm hoặc chui xuống mặt đất. "
             "Vậy trong bốn cách xoay có đúng một cách hợp lệ."),
    ("b4_4", "Bốn cách xoay luôn khác nhau, vì chín nhịp lên là số lẻ, không thể lặp lại theo chu kỳ hai khối."),
    ("b4_5", "Bỏ nhịp ảo, ta được đúng một phương án ban đầu. "
             "Số phương án là mười tám nghìn bốn trăm tám mươi chia bốn, bằng bốn nghìn sáu trăm hai mươi."),
    # Hồi 5
    ("h5_1", "Tổng kết khung tư duy. Chọn một vị trí trong mỗi đoạn thì tách đoạn quanh vị trí đó, "
             "đưa về chia kẹo."),
    ("h5_2", "Gặp điều kiện không xuống dưới mặt đất, thêm một nhịp ảo, đếm thả lỏng, "
             "rồi chia cho số cách xoay vòng."),
    # Hồi 6
    ("h6_1", "Vậy có bốn nghìn sáu trăm hai mươi phương án thiết kế. "
             "Theo dõi kênh Ga Toán Học để học thêm nhiều mẹo đếm hay nhé."),
]

INK = TEXT_MAIN
BLOCK_COLORS = [BLUE, ORANGE, PURPLE, PINK]
SENSOR = AMBER


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=28):
    return make_inline_row(list(parts), text_size=size)


# ---------------- kiểm chứng đáp số bằng vét cạn ----------------
def _brute():
    total = 0
    for s in product((1, -1), repeat=16):
        h, ok = 0, True
        for x in s:
            h += x
            if h < 0:
                ok = False
                break
        if not ok or h:
            continue
        peaks = [i for i in range(15) if s[i] == 1 and s[i + 1] == -1]
        if len(peaks) != 4:
            continue
        p = 1
        for i in peaks:
            j, L = i + 1, 0
            while j < 16 and s[j] == -1:
                L, j = L + 1, j + 1
            p *= L
        total += p
    return total


assert comb(8, 3) * comb(11, 7) == 18480
assert 18480 // 4 == 4620 == _brute()

# Phương án mẫu: khối (a_i; d_i) và vị trí cảm biến (thứ tự nhịp trong đoạn đổ dốc, tính từ 1)
EX_A, EX_D, EX_S = (3, 1, 2, 2), (2, 1, 1, 4), (2, 1, 1, 2)
# Dãy thả lỏng dùng minh họa xoay vòng (tổng a = 9, tổng d = 8)
ROT_BLOCKS = [(1, 3), (2, 1), (4, 2), (2, 2)]
ROT_SENS = [1, 1, 2, 1]


def block_heights(blocks):
    h, out = 0, [0]
    for a, d in blocks:
        h += a - d
        out.append(h)
    return out


def track(blocks, sens, x0, y0, s, colors=BLOCK_COLORS, width=5.0, dot_r=0.075, extra_first=False):
    """Đường ray dạng bậc thang 45°. Trả VGroup(seg_blocks, sensors) + danh sách điểm."""
    pts = [np.array([x0, y0, 0.0])]
    blocks_g, sensors = VGroup(), VGroup()
    peaks = []
    for bi, ((a, d), sp) in enumerate(zip(blocks, sens)):
        g = VGroup()
        for k in range(a + d):
            p = pts[-1]
            q = p + np.array([s, s if k < a else -s, 0.0])
            ln = Line(p, q, color=colors[bi % len(colors)], stroke_width=width)
            g.add(ln)
            pts.append(q)
            if k == a - 1:
                peaks.append(q)
            if k == a + sp - 1:
                mid = (p + q) / 2
                sensors.add(Circle(dot_r, stroke_color=WHITE, stroke_width=1.4,
                                   fill_color=SENSOR, fill_opacity=1).move_to(mid))
        blocks_g.add(g)
    sensors.set_z_index(6)
    return blocks_g, sensors, pts, peaks


class TauLuonBonDinhDocScene(StudioMathScene):
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.12
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus(page, keep):
        return AnimationGroup(*[p.animate.set_opacity(1.0 if any(p is k for k in keep) else 0.28)
                                for p in page])

    def construct(self):
        title = make_title("Tuyến tàu bốn đỉnh dốc")
        step = make_step_label("Đề bài · trang 1/2")

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        # ================= HỒI 1: HOOK + ĐỀ =================
        sz, pt = 27, 0.56
        p1 = make_paragraph([("b", "Câu 1."), T("Một tuyến tàu lượn siêu tốc nối ga"), M_("A"), T("với ga"), M_("B,"),
                             T("cả hai ga đều nằm ở độ cao"), M_("0"), T("(mặt đất). Tuyến đường gồm"), M_("16"),
                             T("nhịp ray liên tiếp; khi đi từ"), M_("A"), T("đến"), M_("B,"),
                             T("mỗi nhịp đi lên hoặc đi xuống đúng"), M_("1"), T("đơn vị độ cao (với bề rộng theo"
                             " phương ngang là"), M_("1"), T("đơn vị) và toàn bộ tuyến đường không bao giờ hạ thấp"
                             " hơn mặt đất.")], text_size=sz, pitch=pt)
        p2 = make_paragraph([T("Thiết kế của tuyến đường cần thỏa mãn:")], text_size=sz, pitch=pt)

        def bullet(parts):
            para = make_paragraph(parts, text_size=sz, pitch=pt, indent=0.5)
            dot = MathTex(r"\bullet", font_size=sz * 1.1, color=INK)
            dot.move_to([LEFT_COL_X + 0.26, para[0].get_center()[1], 0])
            return VGroup(dot, *para)

        p3 = bullet([T("Có đúng"), M_("4"), ("i", "đỉnh dốc"), T("(vị trí chuyển từ đi lên sang đi xuống).")])
        page1 = self.page([p1, p2, p3], [0.34, 0.26, 0])
        self.assert_layout_safe(page1, "vung2_3", "de_trang1")

        self.add(step)
        self.speak("h1_1", smooth_write(title), Write(page1, lag_ratio=0.03), max_anim=3.0)
        self.speak("h1_2", self.focus(page1, [p1]))
        self.speak("h1_3", self.focus(page1, [p2, p3]), pause=0.72)
        self.mark_qa("hoi1_de_trang1")

        p4 = bullet([T("Ngay sau mỗi đỉnh dốc là một"), ("i", "đoạn đổ dốc"),
                     T("gồm các nhịp đi xuống liên tiếp cho đến khi chuyển sang đi lên hoặc về tới ga"),
                     M_("B."), T("Trên mỗi đoạn đổ dốc, người ta chọn đúng"), M_("1"),
                     T("nhịp để lắp cảm biến giảm tốc.")])
        p5 = make_paragraph([T("Hỏi có bao nhiêu phương án thiết kế thỏa mãn? (Hai phương án khác nhau về"
                               " hình dạng đường ray hoặc vị trí lắp cảm biến được tính là khác nhau.)")],
                            text_size=sz, pitch=pt)
        page2 = self.page([p4, p5], [0.34, 0])
        self.assert_layout_safe(page2, "vung2_3", "de_trang2")
        self.speak("h1_4", FadeOut(page1, shift=UP * 0.3), new_step("Đề bài · trang 2/2"),
                   Write(page2, lag_ratio=0.03), max_anim=3.0, pause=0.1)
        self.play(self.focus(page2, [p4]), run_time=0.4)
        self.speak("h1_5", self.focus(page2, [p5]), pause=0.72)
        self.mark_qa("hoi1_de_trang2")

        # ================= HỒI 2: TÓM TẮT & DỰNG HÌNH =================
        S = 0.44
        GROUND_Y = 1.55
        X_A = -3.52
        X_A2 = X_A + S / 2
        blocks = list(zip(EX_A, EX_D))
        segs, sens, pts, peaks = track(blocks, EX_S, X_A, GROUND_Y, S)
        ground = Line([-3.85, GROUND_Y, 0], [3.85, GROUND_Y, 0], color=TEXT_SUB, stroke_width=3)
        hatch = VGroup(*[Line([x, GROUND_Y, 0], [x - 0.16, GROUND_Y - 0.16, 0], color=HAIRLINE, stroke_width=1.6)
                         for x in np.arange(-3.6, 3.86, 0.3)])
        dA = Dot(pts[0], radius=0.07, color=INK)
        dB = Dot(pts[-1], radius=0.07, color=INK)
        labA = row(T("Ga"), M_("A"), size=24).next_to(dA, DOWN, buff=0.28)
        labA.shift([max(0, -3.76 - labA.get_left()[0]), 0, 0])
        labB = row(T("Ga"), M_("B"), size=24).next_to(dB, DOWN, buff=0.28)
        labB.shift([min(0, 3.76 - labB.get_right()[0]), 0, 0])
        peak_labs = VGroup(*[row(T("Đỉnh", TEXT_SUB), M_(str(i + 1), TEXT_SUB), size=22).next_to(p, UP, buff=0.18)
                             for i, p in enumerate(peaks)])
        base_fig = VGroup(ground, hatch, dA, dB, labA, labB)
        fig = VGroup(base_fig, segs.copy().set_color(INK), sens, peak_labs)
        self.assert_layout_safe(fig, "vung2", "hinh_mau")
        segs_ink = fig[1]

        r1 = row(T("Mỗi nhịp lên hoặc xuống"), M_("1"), T("đơn vị."))
        r2 = row(T("Có"), M_("8"), T("nhịp lên,"), M_("8"), T("nhịp xuống, đúng"), M_("4"), T("đỉnh."))
        r3 = row(T("Không lúc nào thấp hơn mặt đất."))
        r4 = row(T("Mỗi đoạn đổ dốc gắn"), M_("1"), T("cảm biến.", SENSOR))
        g2 = layout_left_column([r1, r2, r3, r4], top_y=-1.12, buff=0.28)
        q_box = make_box(VGroup(row(T("Đếm số cặp (hình dạng đường ray,")),
                                row(T("vị trí"), M_("4"), T("cảm biến)."))).arrange(DOWN, buff=0.14),
                         border_color=TEAL)
        q_box.move_to([0, -4.75, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak("h2_1", FadeOut(page2, shift=UP * 0.3), new_step("Tóm tắt đề"),
                   LaggedStart(Create(base_fig), Create(segs_ink, lag_ratio=1), lag_ratio=0.3),
                   smooth_write(r1), smooth_write(r2), max_anim=2.6)
        self.speak("h2_2", LaggedStart(*[smooth_reveal(p) for p in peak_labs], lag_ratio=0.25),
                   LaggedStart(*[GrowFromCenter(d) for d in sens], lag_ratio=0.25),
                   smooth_write(r3), smooth_write(r4), max_anim=2.4)
        self.speak("h2_3", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= BƯỚC 1: MÃ HÓA =================
        blab = VGroup()
        for i, g in enumerate(segs):
            cx = g.get_center()[0]
            blab.add(MathTex(rf"({EX_A[i]};{EX_D[i]})", font_size=30, color=BLOCK_COLORS[i])
                     .move_to([cx, GROUND_Y - 0.80, 0]))
        blab_gen = VGroup(*[MathTex(rf"(a_{i + 1};d_{i + 1})", font_size=30, color=BLOCK_COLORS[i])
                            .move_to(blab[i]) for i in range(4)])
        self.assert_layout_safe(VGroup(fig, blab_gen, blab), "vung2", "hinh_khoi")
        c1 = row(T("Khối"), M_("i{:}"), M_("a_i"), T("nhịp lên, rồi"), M_("d_i"), T("nhịp xuống,"))
        c2 = row(M_(r"a_i, d_i \geq 1,\quad a_1 + \dots + a_4 = d_1 + \dots + d_4 = 8."))
        c3 = row(T("Đoạn đổ dốc dài"), M_("d_i"), T("có"), M_("d_i"), T("cách gắn cảm biến,"))
        c4 = row(T("nên mỗi hình dạng cho"), M_(r"d_1 d_2 d_3 d_4", SENSOR), T("phương án."))
        c5 = row(T("Ví dụ:"), M_(r"2 \cdot 1 \cdot 1 \cdot 4 = 8"), T("phương án."))
        g31 = layout_left_column([c1, c2, c3, c4, c5], top_y=-1.12, buff=0.28)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak("b1_1", FadeOut(g2), FadeOut(q_box), FadeOut(peak_labs), new_step("Bước 1 · Mã hóa bốn khối"),
                   ReplacementTransform(segs_ink, segs), smooth_write(c1), max_anim=1.8)
        self.speak("b1_2", smooth_write(blab_gen), smooth_write(c2), max_anim=2.0)
        self.speak("b1_3", ReplacementTransform(blab_gen, blab), smooth_write(c3), smooth_write(c4), max_anim=2.2)
        self.speak("b1_4", smooth_write(c5), Indicate(ground, color=PINK, scale_factor=1.0), pause=0.72)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: NHỊP ẢO =================
        up = UP * S + RIGHT * (S / 2)
        v_step = DashedLine([X_A2 - S, GROUND_Y, 0], [X_A2, GROUND_Y + S, 0], color=TEAL, stroke_width=5,
                            dash_length=0.08)
        v_lab = row(T("nhịp ảo", TEAL), size=22).next_to(v_step.get_start(), UP, buff=0.5).align_to(
            v_step, LEFT).shift(RIGHT * 0.02)
        dA2 = Dot(v_step.get_start(), radius=0.07, color=TEAL)
        moving = VGroup(segs, sens, dA, dB)
        d1 = row(T("Thêm"), M_("1", TEAL), T("nhịp lên ảo", TEAL), T("trước ga"), M_("A,"))
        d2 = row(T("cả tuyến được nâng lên"), M_("1"), T("đơn vị."))
        d3 = row(T("Không thấp hơn mặt đất"), M_(r"\Longleftrightarrow"), T("sau nhịp đầu,"))
        d4 = row(T("đường ray luôn nằm hẳn trên mặt đất."))
        d5 = row(T("Đường mới:"), M_("9"), T("lên,"), M_("8"), T("xuống, vẫn"), M_("4"), T("khối."))
        g32 = layout_left_column([d1, d2, d3, d4, d5], top_y=-1.12, buff=0.28)
        self.assert_layout_safe(g32, "vung3", "buoc2")
        fig2 = VGroup(ground, hatch, segs.copy().shift(up), v_step, dA2, blab.copy().shift(RIGHT * S / 2))
        self.assert_layout_safe(fig2, "vung2", "hinh_nhip_ao")

        self.speak("b2_1", FadeOut(g31), new_step("Bước 2 · Thêm một nhịp ảo"),
                   moving.animate.shift(up), FadeOut(labA), FadeOut(labB),
                   blab.animate.shift(RIGHT * S / 2), Create(v_step), FadeIn(dA2), smooth_write(d1), max_anim=2.0)
        self.speak("b2_2", smooth_write(d2), smooth_write(d3), max_anim=2.0)
        self.speak("b2_3", smooth_write(d4), smooth_write(d5), pause=0.72)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: ĐẾM THẢ LỎNG =================
        # minh họa tách đoạn đổ dốc khối 4 (d_4 = 4, cảm biến ở nhịp 2): x_4 = 1, y_4 = 2
        seg4 = segs[3]
        down4 = [seg4[k] for k in range(EX_A[3], EX_A[3] + EX_D[3])]
        nrm = np.array([1.0, 1.0, 0]) / np.sqrt(2)
        x_lab = MathTex("x_4", font_size=28, color=PINK).move_to(down4[0].get_center() + nrm * 0.34)
        y_lab = MathTex("y_4", font_size=28, color=PINK).move_to(
            (down4[2].get_center() + down4[3].get_center()) / 2 + nrm * 0.34)
        e1 = row(T("Bỏ điều kiện mặt đất:"), M_(r"a_1 + \dots + a_4 = 9,"))
        e2 = row(T("mỗi số"), M_(r"\geq 1"), T("nên có"), M_(r"\dbinom{8}{3} = 56"), T("cách."))
        e3 = row(T("Tách"), M_(r"d_i = x_i + 1 + y_i"), T("với"), M_(r"x_i, y_i \geq 0{:}"))
        e4 = row(M_(r"\textstyle\sum (x_i + y_i) = 8 - 4 = 4"), T("nên có"), M_(r"\dbinom{11}{7} = 330"), T("cách."))
        e5 = row(T("Tổng số dãy:"), M_(r"56 \cdot 330 = 18480.", TEAL))
        g33 = layout_left_column([e1, e2, e3, e4, e5], top_y=-1.12, buff=0.26)
        self.assert_layout_safe(g33, "vung3", "buoc3")
        self.assert_layout_safe(VGroup(fig2, x_lab, y_lab), "vung2", "hinh_tach")

        self.speak("b3_1", FadeOut(g32), new_step("Bước 3 · Đếm thả lỏng"), smooth_write(e1), max_anim=1.6)
        self.speak("b3_2", smooth_write(e2))
        self.speak("b3_3", smooth_write(x_lab), smooth_write(y_lab), smooth_write(e3), max_anim=1.8)
        self.speak("b3_4", smooth_write(e4), max_anim=1.8)
        self.speak("b3_5", smooth_write(e5), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: XOAY VÒNG =================
        s_m = 0.205
        mini_all = VGroup()
        verdicts = VGroup()
        bad_marks = VGroup()
        good_idx = None
        cells = [(-3.70, 3.75), (0.18, 3.75), (-3.70, 0.62), (0.18, 0.62)]
        for r in range(4):
            order = [(r + k) % 4 for k in range(4)]
            bl = [ROT_BLOCKS[k] for k in order]
            sp = [ROT_SENS[k] for k in order]
            cols = [BLOCK_COLORS[k] for k in order]
            x0, gy = cells[r]
            sg, sn, ps, _ = track(bl, sp, x0, gy, s_m, colors=cols, width=3.6, dot_r=0.05)
            gl = Line([x0 - 0.05, gy, 0], [x0 + 17 * s_m + 0.05, gy, 0], color=TEXT_SUB, stroke_width=2)
            hs = [p[1] - gy for p in ps]
            bad = [p for p in ps[1:] if p[1] - gy < s_m * 0.5]
            ok = not bad
            if ok:
                good_idx = r
            lab = MathTex(rf"({r + 1})", font_size=26, color=TEXT_SUB).move_to([x0 + 0.18, gy + 5.4 * s_m + 0.25, 0])
            vd = MathTex(r"\checkmark" if ok else r"\times", font_size=40,
                         color=TEAL if ok else PINK).move_to([x0 + 17 * s_m - 0.15, gy + 5.4 * s_m + 0.25, 0])
            for p in bad:
                bad_marks.add(Dot(p, radius=0.06, color=PINK).set_z_index(7))
            mini_all.add(VGroup(gl, sg, sn, lab))
            verdicts.add(vd)
            assert min(hs) >= -2 * s_m - 1e-9 and max(hs) <= 5 * s_m + 1e-9
        assert good_idx == 1
        # kiểm điểm thấp nhất cuối cùng (Raney): mốc khối đầu của cách xoay hợp lệ
        hb = block_heights(ROT_BLOCKS)[:4]
        last_min = max(i for i, h in enumerate(hb) if h == min(hb))
        assert last_min == good_idx
        self.assert_layout_safe(VGroup(mini_all, verdicts), "vung2", "xoay_vong")

        f1 = row(T("Xoay vòng"), M_("4"), T("khối, tích"), M_(r"d_1 d_2 d_3 d_4", SENSOR), T("giữ nguyên."))
        f2 = row(T("Đúng"), M_("1"), T("cách hợp lệ: xuất phát ngay sau"))
        f3 = row(T("điểm thấp nhất cuối cùng."))
        f4 = row(T("Bốn cách xoay khác nhau vì"), M_("9"), T("lẻ."))
        f5 = row(T("Số phương án:"), M_(r"18480 : 4 = 4620.", TEAL))
        g34 = layout_left_column([f1, f2, f3, f4, f5], top_y=-1.12, buff=0.28)
        self.assert_layout_safe(g34, "vung3", "buoc4")

        self.speak("b4_1", FadeOut(g33), FadeOut(VGroup(ground, hatch, segs, sens, dA, dB, v_step, dA2,
                                                        blab, x_lab, y_lab)),
                   new_step("Bước 4 · Xoay vòng bốn khối"),
                   LaggedStart(*[FadeIn(m, shift=UP * 0.08) for m in mini_all], lag_ratio=0.3),
                   smooth_write(f1), max_anim=2.4)
        self.speak("b4_2", smooth_reveal(verdicts[good_idx]), smooth_write(f2), smooth_write(f3), max_anim=2.2)
        self.speak("b4_3", LaggedStart(*[GrowFromCenter(d) for d in bad_marks], lag_ratio=0.1),
                   *[smooth_reveal(verdicts[i]) for i in range(4) if i != good_idx], max_anim=1.8)
        self.speak("b4_4", smooth_write(f4))
        self.speak("b4_5", smooth_write(f5), pause=0.72)
        self.mark_qa("hoi4_buoc4")

        # ================= HỒI 5: KHUNG TƯ DUY =================
        k1 = row(T("Chọn"), M_("1"), T("vị trí trong mỗi đoạn: tách đoạn"))
        k2 = row(T("quanh vị trí đó, đưa về chia kẹo."))
        k3 = row(T("Không xuống dưới mặt đất: thêm"), M_("1"), T("nhịp ảo,"))
        k4 = row(T("đếm thả lỏng rồi chia cho số cách xoay."))
        g5 = layout_left_column([k1, k2, k3, k4], top_y=-1.12, buff=0.3)
        self.assert_layout_safe(g5, "vung3", "khung_tu_duy")
        self.speak("h5_1", FadeOut(g34), new_step("Tổng kết khung tư duy"), smooth_write(k1), smooth_write(k2),
                   max_anim=2.0)
        self.speak("h5_2", smooth_write(k3), smooth_write(k4), max_anim=2.0, pause=0.72)
        self.mark_qa("hoi5_khung_tu_duy")

        # ================= HỒI 6: ĐÁP ÁN & CTA =================
        ans = make_box(row(T("Đáp số:", ANS_BORDER), M_("4620"), T("phương án.")),
                       fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -3.2, 0])
        cta = row(T("Theo dõi Ga Toán Học để học thêm mẹo đếm.", TEXT_SUB), size=26).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("h6_1", FadeOut(g5), new_step("Đáp số"), smooth_reveal(ans), smooth_reveal(cta), pause=0.9)
        self.mark_qa("hoi6_dap_so")
