from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    ("s1_1", "Lát đá hai mươi bốn ô nghe thì rối, nhưng bốn cổng khóa luôn cả bài."),
    ("s1_2", "Quảng trường gồm hai mươi bốn ô vuông, xếp sáu hàng: hai, bốn, sáu, sáu, bốn, hai."),
    ("s1_3", "Lát kín bằng mười hai tấm đá một nhân hai, nằm ngang hoặc thẳng đứng."),
    ("s1_4", "Một cổng lát liền bậc khi hai ô tiếp giáp cổng cùng nằm trên một tấm đá."),
    ("s1_5", "Cả bốn cổng đều liền bậc, tính xác suất số tấm ngang nhiều hơn số tấm đứng."),
    ("s2_1", "Hình có hai mươi bốn ô, đối xứng qua hai trục Đông Tây và Bắc Nam."),
    ("s2_2", "Cần lát kín bằng mười hai tấm đá, mỗi tấm phủ đúng hai ô kề nhau."),
    ("s2_3", "Điều kiện then chốt là cả bốn cổng đều lát liền bậc."),
    ("s2_4", "Tính xác suất để số tấm nằm ngang nhiều hơn số tấm thẳng đứng."),
    ("s3_1", "Bước một, xem mỗi cổng ép tấm đá nào phải xuất hiện."),
    ("s3_2", "Cổng Bắc chỉ tiếp giáp hai ô hàng trên cùng, nên hai ô đó cùng một tấm nằm ngang."),
    ("s3_3", "Tương tự, hai ô hàng dưới cùng là một tấm nằm ngang, ứng với cổng Nam."),
    ("s3_4", "Cổng Tây và cổng Đông tiếp giáp hai ô cột ngoài, nên mỗi cổng là một tấm thẳng đứng."),
    ("s3_5", "Bốn tấm này đã cố định, phần còn lại đúng là hình vuông bốn nhân bốn."),
    ("s4_1", "Bước hai, phân loại các cách lát hình vuông bốn nhân bốn theo số tấm đứng, gọi là vê."),
    ("s4_2", "Hàng một và hàng ba có tám ô, mỗi tấm đứng phủ đúng một ô của hai hàng này."),
    ("s4_3", "Nên tám bằng hai ca cộng vê, suy ra vê chẵn, chỉ có thể là không, hai, bốn, sáu, tám."),
    ("s4_4", "Không tấm đứng: đúng một cách, cả bốn hàng đều nằm ngang."),
    ("s4_5", "Hai tấm đứng: hai hàng chứa chúng phải trùng nhau, có ba cách chọn hai hàng liền kề."),
    ("s4_6", "Hai cột còn lại phải kề nhau, nên cặp cột là một hai, ba bốn, hoặc một bốn: ba cách. Vậy có chín cách."),
    ("s4_7", "Đối xứng ngang đứng cho sáu tấm đứng cũng chín cách, tám tấm đứng một cách."),
    ("s4_8", "Tổng ba mươi sáu cách, nên bốn tấm đứng có mười sáu cách."),
    ("s5_1", "Bước ba, tính tổng số tấm ngang và số tấm đứng của cả quảng trường."),
    ("s5_2", "Mỗi loại có thêm hai tấm cố định, nên chỉ cần so hát với vê trong hình vuông."),
    ("s5_3", "Hát lớn hơn vê khi vê nhỏ hơn bốn, tức vê bằng không hoặc hai."),
    ("s5_4", "Số cách thuận lợi là một cộng chín bằng mười, trên tổng ba mươi sáu cách."),
    ("s5_5", "Xác suất bằng mười phần ba mươi sáu, xấp xỉ không phẩy hai tám."),
    ("s6_1", "Tổng kết: điều kiện ở biên thường cố định vài tấm, giúp thu nhỏ bài toán."),
    ("s6_2", "Sau đó đếm theo số tấm đứng, dùng chẵn lẻ và đối xứng để khỏi liệt kê."),
    ("s6_3", "Cuối cùng lấy số cách thuận lợi chia cho tổng số cách lát."),
    ("s7_1", "Đáp số: xác suất xấp xỉ không phẩy hai tám. Nếu thấy hay, hãy theo dõi kênh Ga Toán Học."),
]

INK = TEXT_MAIN
CELL = 0.80
CX, CY = 0.0, 2.55
GRID_LINE = "#94A3B8"
ROWS = {1: (3, 4), 2: (2, 5), 3: (1, 6), 4: (1, 6), 5: (2, 5), 6: (3, 4)}


# ---------- kiểm chứng tổ hợp bằng vét cạn (trước khi render) ----------
def _tilings(cells):
    cells = frozenset(cells)
    if not cells:
        return [[]]
    first = min(cells)
    out = []
    r, c = first
    for d in ((0, 1), (1, 0)):
        nb = (r + d[0], c + d[1])
        if nb in cells:
            for rest in _tilings(cells - {first, nb}):
                out.append([(first, nb)] + rest)
    return out


_all_cells = {(r, c) for r, (a, b) in ROWS.items() for c in range(a, b + 1)}
assert len(_all_cells) == 24
_gate = [((1, 3), (1, 4)), ((6, 3), (6, 4)), ((3, 1), (4, 1)), ((3, 6), (4, 6))]
_inner = _all_cells - {p for d in _gate for p in d}
assert _inner == {(r, c) for r in range(2, 6) for c in range(2, 6)}
_t = _tilings(_inner)
assert len(_t) == 36
_cnt = {}
for _x in _t:
    _v = sum(1 for a, b in _x if a[1] == b[1])
    _cnt[_v] = _cnt.get(_v, 0) + 1
assert _cnt == {0: 1, 2: 9, 4: 16, 6: 9, 8: 1}, _cnt
assert sum(_cnt[v] for v in (0, 2)) == 10


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts))


def cell_pos(r, c, s=CELL, cx=CX, cy=CY, r0=1, c0=1, nr=6, nc=6):
    return np.array([cx + (c - c0 - (nc - 1) / 2) * s, cy - (r - r0 - (nr - 1) / 2) * s, 0])


def domino(a, b, s=CELL, color=ORANGE, fill="#FFDDB8", op=1.0, **kw):
    pa, pb = cell_pos(*a, s=s, **kw), cell_pos(*b, s=s, **kw)
    w = abs(pa[0] - pb[0]) + s - 0.1
    h = abs(pa[1] - pb[1]) + s - 0.1
    rect = RoundedRectangle(corner_radius=0.06, width=w, height=h, color=color, stroke_width=3.2,
                            fill_color=fill, fill_opacity=op)
    rect.move_to((pa + pb) / 2)
    return rect


def lab(s, anchor, direction, color=TEXT_SUB, size=19):
    t = Text(s, font=FONT_VI, font_size=size, color=color)
    t.next_to(anchor, direction, buff=0.14)
    return t


class QuangTruongLatDaScene(StudioMathScene):
    def construct(self):
        title = make_title("Lát đá quảng trường")
        step = make_step_label("Mở đầu")
        self.add(step)

        # ================= HỒI 1: Hook + toàn văn đề =================
        A = make_paragraph([("b", "Câu 6. "), ("t", "Một quảng trường có mặt bằng dạng bậc thang đối xứng qua hai trục Đông–Tây và "
                            "Bắc–Nam, gồm "), ("m", "24"), ("t", " ô vuông kích thước "), ("m", r"1\text{ m} \times 1\text{ m}"),
                            ("t", " xếp thành 6 hàng chạy theo hướng Đông–Tây với số ô ở mỗi hàng (từ Bắc xuống Nam) lần lượt là "),
                            ("m", r"2;\, 4;\, 6;\, 6;\, 4;\, 2.")])
        B = make_paragraph([("t", "Người ta lát kín mặt quảng trường bằng "), ("m", "12"), ("t", " tấm đá hình chữ nhật kích thước "),
                            ("m", r"1\text{ m} \times 2\text{ m}"),
                            ("t", " không chồng lấn lên nhau, mỗi tấm được đặt theo hướng Đông–Tây (nằm ngang) hoặc theo hướng "
                                  "Bắc–Nam (thẳng đứng).")])
        C = make_paragraph([("t", "Bốn bậc thềm cổng ở bốn phía Bắc, Nam, Tây, Đông lần lượt tiếp giáp với "), ("m", "2"),
                            ("t", " ô vuông ngoài cùng ở hàng cực Bắc, hàng cực Nam, cột cực Tây và cột cực Đông. Một cổng được gọi là "),
                            ("i", "lát liền bậc"), ("t", " nếu "), ("m", "2"),
                            ("t", " ô vuông tiếp giáp với cổng đó được phủ bởi cùng một tấm đá.")])
        D = make_paragraph([("t", "Chọn ngẫu nhiên một phương án lát trong tất cả các phương án lát hợp lệ của quảng trường "
                                  "(các phương án đều đồng khả năng). Biết rằng cả "), ("m", "4"),
                            ("t", " cổng đều được lát liền bậc, tính xác suất để số tấm đá đặt theo hướng Đông–Tây nhiều hơn "
                                  "số tấm đá đặt theo hướng Bắc–Nam. Làm tròn kết quả đến hàng phần trăm.")])
        page1 = VGroup(A, B).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        page1.move_to([page1.get_center()[0], 0.2, 0])
        page2 = VGroup(C, D).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        page2.move_to([page2.get_center()[0], 0.2, 0])
        self.assert_layout_safe(page1, "vung2_3", "trang1")
        self.assert_layout_safe(page2, "vung2_3", "trang2")
        for p in (A, B, C, D):
            p.set_opacity(0.28)
        self.add(page1)
        self.speak("s1_1", smooth_write(title), FadeIn(page1), pause=0.38)
        self.speak("s1_2", A.animate.set_opacity(1), pause=0.32)
        self.speak("s1_3", A.animate.set_opacity(0.28), B.animate.set_opacity(1), pause=0.72)
        self.speak("s1_4", FadeOut(page1, shift=UP * 0.3), FadeIn(page2), C.animate.set_opacity(1), pause=0.32)
        self.speak("s1_5", C.animate.set_opacity(0.28), D.animate.set_opacity(1), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: dựng hình =================
        cells = {}
        for r, (a, b) in ROWS.items():
            for c in range(a, b + 1):
                sq = Square(side_length=CELL, stroke_color=GRID_LINE, stroke_width=1.8,
                            fill_color="#FFFFFF", fill_opacity=0.92)
                sq.move_to(cell_pos(r, c))
                cells[(r, c)] = sq
        board = VGroup(*cells.values())
        gN = lab("Cổng Bắc", cells[(1, 3)], UP)
        gN.move_to([0, cell_pos(1, 3)[1] + CELL / 2 + 0.3, 0])
        gS = lab("Cổng Nam", cells[(6, 3)], DOWN)
        gS.move_to([0, cell_pos(6, 3)[1] - CELL / 2 - 0.3, 0])
        gW = lab("Cổng Tây", cells[(3, 1)], LEFT)
        gW.move_to([cell_pos(3, 1)[0] - CELL / 2 - 0.78, cell_pos(3, 1)[1] - CELL / 2, 0])
        gE = lab("Cổng Đông", cells[(3, 6)], RIGHT)
        gE.move_to([cell_pos(3, 6)[0] + CELL / 2 + 0.74, cell_pos(3, 6)[1] - CELL / 2, 0])
        gates_lab = VGroup(gN, gS, gW, gE)
        fig = VGroup(board, gates_lab)
        self.assert_layout_safe(fig, "vung2_3", "hinh")

        r1 = row(T("Gồm"), M_("24"), T("ô, mỗi hàng"), M_(r"2;\, 4;\, 6;\, 6;\, 4;\, 2"))
        r2 = row(T("Lát kín bằng"), M_("12"), T("tấm đá"), M_(r"1 \times 2"))
        r3 = row(T("Cả"), M_("4"), T("cổng đều lát liền bậc"))
        g2 = layout_left_column([r1, r2, r3])
        self.assert_layout_safe(g2, "vung3", "hoi2")
        step2 = make_step_label("Đề bài · Dữ kiện")
        self.speak("s2_1", FadeOut(page2, shift=UP * 0.3), FadeOut(step), smooth_reveal(step2),
                   LaggedStart(*[FadeIn(c) for c in cells.values()], lag_ratio=0.03),
                   FadeIn(gates_lab), smooth_reveal(r1), pause=0.38)
        self.speak("s2_2", smooth_reveal(r2), pause=0.38)
        self.speak("s2_3", Indicate(gates_lab, color=ORANGE, scale_factor=1.05), smooth_reveal(r3), pause=0.38)
        qbox = make_box(VGroup(row(T("Tính xác suất số tấm ngang")),
                               row(T("nhiều hơn số tấm đứng."))).arrange(DOWN, buff=0.18),
                        border_color=TEAL)
        qbox.move_to([0, -4.6, 0])
        self.assert_layout_safe(qbox, "vung3", "qbox")
        self.speak("s2_4", FadeIn(qbox), pause=0.72)
        self.mark_qa("hoi2_dung_hinh")

        # ================= HỒI 3: Bước 1 - cổng ép tấm đá =================
        step3 = make_step_label("Bước 1 · Bốn cổng khóa bốn tấm đá")
        dN = domino((1, 3), (1, 4))
        dS = domino((6, 3), (6, 4))
        dW = domino((3, 1), (4, 1))
        dE = domino((3, 6), (4, 6))
        a1 = row(T("Cổng Bắc và Nam cho"), M_("2"), T("tấm nằm ngang"))
        a2 = row(T("Cổng Tây và Đông cho"), M_("2"), T("tấm thẳng đứng"))
        a3 = row(T("Còn lại"), M_("16"), T("ô, thành hình vuông"), M_(r"4 \times 4"))
        a4 = row(T("Cần lát bằng"), M_(r"16 \div 2 = 8"), T("tấm đá."))
        g3 = layout_left_column([a1, a2, a3, a4], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g3, "vung3", "buoc1")
        self.speak("s3_1", FadeOut(g2), FadeOut(qbox), FadeOut(step2), smooth_reveal(step3), pause=0.38)
        self.speak("s3_2", FadeIn(dN), smooth_reveal(a1), pause=0.38)
        self.speak("s3_3", FadeIn(dS), pause=0.38)
        self.speak("s3_4", FadeIn(dW), FadeIn(dE), smooth_reveal(a2), pause=0.38)
        inner_hl = VGroup(*[cells[(r, c)].copy().set_fill(TEAL, 0.14).set_stroke(TEAL, 2.4)
                            for r in range(2, 6) for c in range(2, 6)])
        self.speak("s3_5", FadeIn(inner_hl), smooth_reveal(a3), smooth_reveal(a4), pause=0.72)
        self.mark_qa("hoi3_buoc1")

        # ================= HỒI 4: Bước 2 - đếm cách lát 4x4 =================
        S2 = 1.1
        kw = dict(s=S2, cx=0.0, cy=CY, r0=2, c0=2, nr=4, nc=4)
        sq4 = VGroup(*[Square(side_length=S2, stroke_color=GRID_LINE, stroke_width=1.8, fill_color="#FFFFFF",
                              fill_opacity=0.92).move_to(cell_pos(r, c, **kw))
                       for r in range(2, 6) for c in range(2, 6)])
        sq4_frame = Square(side_length=4 * S2, stroke_color=TEAL, stroke_width=3.0).move_to([0, CY, 0])

        def tiling(pairs, col, fill):
            return VGroup(*[domino(a, b, color=col, fill=fill, op=1.0, **kw) for a, b in pairs])

        t0 = [((r, 2), (r, 3)) for r in range(2, 6)] + [((r, 4), (r, 5)) for r in range(2, 6)]
        t2 = [((2, 2), (3, 2)), ((2, 3), (3, 3)), ((2, 4), (2, 5)), ((3, 4), (3, 5)),
              ((4, 2), (4, 3)), ((4, 4), (4, 5)), ((5, 2), (5, 3)), ((5, 4), (5, 5))]
        til0 = tiling(t0, BLUE, "#CFE3FD")
        til2 = tiling(t2, BLUE, "#CFE3FD")
        for k in (0, 1):
            til2[k].set_color(ORANGE).set_fill("#FFDDB8", 1.0)
        vlab = row(T("Hình vuông"), M_(r"4 \times 4"), T("(phóng to)"))
        vlab.move_to([0, CY + 2 * S2 + 0.4, 0])
        step4 = make_step_label("Bước 2 · Đếm cách lát hình vuông")
        b1 = row(T("Gọi"), M_("V"), T("là số tấm đứng, số tấm ngang"), M_(r"H = 8 - V"))
        b2 = row(T("Hàng 1 và hàng 3 có"), M_("8"), T("ô, nên"), M_(r"8 = 2k + V"))
        b3 = row(T("Suy ra"), M_("V"), T("chẵn:"), M_(r"V \in \{0;\, 2;\, 4;\, 6;\, 8\}"))
        g4a = layout_left_column([b1, b2, b3], top_y=-1.18, buff=0.32)
        self.assert_layout_safe(g4a, "vung3", "buoc2a")
        self.assert_layout_safe(VGroup(sq4, vlab), "vung2_3", "hinh4x4")
        self.speak("s4_1", FadeOut(fig), FadeOut(VGroup(dN, dS, dW, dE)), FadeOut(inner_hl), FadeOut(g3),
                   FadeOut(step3), smooth_reveal(step4), FadeIn(sq4), FadeIn(sq4_frame), smooth_reveal(vlab),
                   smooth_reveal(b1), pause=0.38)
        self.speak("s4_2", FadeIn(til0), smooth_reveal(b2), pause=0.38)
        self.speak("s4_3", smooth_reveal(b3), pause=0.72)

        c1 = row(M_(r"V = 0{:}"), T("đúng"), M_("1"), T("cách"))
        c2 = row(M_(r"V = 2{:}"), M_(r"3 \times 3 = 9"), T("cách (chọn hàng, chọn cột)"))
        c3 = row(M_(r"V = 6{:}"), M_("9"), T("cách,"), M_(r"V = 8{:}"), M_("1"), T("cách"))
        c4 = row(M_(r"V = 4{:}"), M_(r"36 - 1 - 9 - 9 - 1 = 16"), T("cách"))
        g4b = layout_left_column([c1, c2, c3, c4], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g4b, "vung3", "buoc2b")
        self.speak("s4_4", FadeOut(g4a), smooth_reveal(c1), pause=0.38)
        self.speak("s4_5", ReplacementTransform(til0, til2), smooth_reveal(c2), pause=0.38)
        self.speak("s4_6", pulse(til2[0]), pulse(til2[1]), pause=0.38)
        self.speak("s4_7", smooth_reveal(c3), pause=0.38)
        self.speak("s4_8", smooth_reveal(c4), pause=0.72)
        self.mark_qa("hoi4_buoc2")

        # ================= Bước 3: xác suất =================
        step5 = make_step_label("Bước 3 · Xác suất")
        d1 = row(T("Số tấm ngang"), M_(r"2 + H{,}"), T("số tấm đứng"), M_(r"2 + V"))
        d2 = row(T("Ngang nhiều hơn đứng"), M_(r"\Leftrightarrow H > V \Leftrightarrow V < 4"))
        d3 = row(T("Nên"), M_(r"V \in \{0;\, 2\}"), T("có"), M_(r"1 + 9 = 10"), T("cách thuận lợi"))
        d4 = row(M_(r"P = \dfrac{10}{36} = \dfrac{5}{18} \approx 0{,}28"))
        g5 = layout_left_column([d1, d2, d3, d4], top_y=-1.18, buff=0.3)
        self.assert_layout_safe(g5, "vung3", "buoc3")
        self.speak("s5_1", FadeOut(g4b), FadeOut(step4), smooth_reveal(step5), smooth_reveal(d1), pause=0.38)
        self.speak("s5_2", pulse(til2), pause=0.38)
        self.speak("s5_3", smooth_reveal(d2), pause=0.38)
        self.speak("s5_4", smooth_reveal(d3), pause=0.38)
        self.speak("s5_5", smooth_reveal(d4), pause=0.72)
        self.mark_qa("hoi4_buoc3")

        # ================= HỒI 5: tổng kết =================
        step6 = make_step_label("Tổng kết")
        e1 = row(T("Điều kiện ở biên cố định vài tấm, thu bài về hình nhỏ."))
        e2 = row(T("Đếm theo số tấm đứng, dùng chẵn lẻ và đối xứng."))
        e3 = row(T("Xác suất bằng số cách thuận lợi chia tổng số cách."))
        g6 = layout_left_column([e1, e2, e3])
        self.assert_layout_safe(g6, "vung3", "hoi5")
        self.speak("s6_1", FadeOut(g5), FadeOut(step5), smooth_reveal(step6), smooth_reveal(e1), pause=0.38)
        self.speak("s6_2", smooth_reveal(e2), pause=0.38)
        self.speak("s6_3", smooth_reveal(e3), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: đáp án + CTA =================
        step7 = make_step_label("Kết quả")
        ans = make_box(row(T("Đáp số:", ANS_BORDER), M_(r"P \approx 0{,}28")),
                       border_color=ANS_BORDER, fill_color=ANS_BG)
        ans.move_to([0, -3.0, 0])
        cta = row(T("Theo dõi kênh Ga Toán Học.", TEXT_SUB)).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s7_1", FadeOut(g6), FadeOut(step6), smooth_reveal(step7), FadeIn(ans), FadeIn(cta), pause=0.85)
        self.mark_qa("hoi6_dap_an")
