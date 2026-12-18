from manim import *
from studio_core import *
import numpy as np

use_serif_text()  # toàn bộ chữ tiếng Việt dùng serif Latin Modern (nét LaTeX)

# Toàn văn đề ở dạng đọc thành lời (build.py kiểm từng câu xuất hiện nguyên văn trong thoại Hồi 1)
DE_BAI = (
    'Một bảng đèn LED trang trí hình vuông kích thước năm nhân năm gồm hai mươi lăm ô vuông nhỏ, năm hàng đánh số từ một đến năm từ trên xuống dưới và năm cột đánh số từ một đến năm từ trái sang phải. Mỗi ô đèn phát sáng đúng một trong ba màu: Đỏ, Vàng, Xanh sao cho hai ô chung cạnh luôn khác màu nhau.'
    " " 'Khi xét từ một ô sang một ô kề nó, chung cạnh, sự chuyển màu theo đúng thứ tự vòng tròn Đỏ sang Vàng sang Xanh sang Đỏ được gọi là chuyển màu thuận, còn theo chiều ngược lại, Đỏ sang Xanh sang Vàng sang Đỏ, được gọi là chuyển màu ngược.'
    " " 'Một cách hiển thị của bảng đèn được gọi là đạt chuẩn nếu thỏa mãn đồng thời hai yêu cầu sau:'
    " " 'Trên viền ngoài của bảng đèn: Dọc hàng một và hàng năm, từ trái sang phải, cả bốn lần chuyển màu liên tiếp đều là chuyển màu ngược.'
    " " 'Dọc cột một, từ trên xuống dưới, hai lần chuyển màu đầu là chuyển màu ngược và hai lần chuyển màu sau là chuyển màu thuận. Dọc cột năm, từ trên xuống dưới, hai lần chuyển màu đầu là chuyển màu thuận và hai lần chuyển màu sau là chuyển màu ngược.'
    " " 'Không có khối vuông hai nhân hai ô nào trên bảng đèn mà cả bốn lần chuyển màu, theo chiều sang phải và xuống dưới, đều là chuyển màu thuận.'
    " " 'Chọn ngẫu nhiên một cách hiển thị đạt chuẩn của bảng đèn. Biết rằng ô bốn bốn khác màu với ô năm năm, tính xác suất để ô hai hai cùng màu với ô một một. Làm tròn đến hàng phần trăm.'
)

SEGMENTS = [
    # Hồi 1 - cảnh mở đầu (hook) rồi đọc NGUYÊN VĂN đề, đúng chữ trên màn hình
    ("s1_0", "Đoán nhanh nhé. Ô này cùng màu ô góc với xác suất bao nhiêu?"),
    ("s1_1", "Đề hơi dài, mình cùng đọc kỹ nhé."),
    ("s1_2", "Câu hai. " + 'Một bảng đèn LED trang trí hình vuông kích thước năm nhân năm gồm hai mươi lăm ô vuông nhỏ, năm hàng đánh số từ một đến năm từ trên xuống dưới và năm cột đánh số từ một đến năm từ trái sang phải. Mỗi ô đèn phát sáng đúng một trong ba màu: Đỏ, Vàng, Xanh sao cho hai ô chung cạnh luôn khác màu nhau.'),
    ("s1_3", 'Khi xét từ một ô sang một ô kề nó, chung cạnh, sự chuyển màu theo đúng thứ tự vòng tròn Đỏ sang Vàng sang Xanh sang Đỏ được gọi là chuyển màu thuận, còn theo chiều ngược lại, Đỏ sang Xanh sang Vàng sang Đỏ, được gọi là chuyển màu ngược.'),
    ("s1_4", 'Một cách hiển thị của bảng đèn được gọi là đạt chuẩn nếu thỏa mãn đồng thời hai yêu cầu sau:'),
    ("s1_5", "Yêu cầu thứ nhất. " + 'Trên viền ngoài của bảng đèn: Dọc hàng một và hàng năm, từ trái sang phải, cả bốn lần chuyển màu liên tiếp đều là chuyển màu ngược.'),
    ("s1_6", 'Dọc cột một, từ trên xuống dưới, hai lần chuyển màu đầu là chuyển màu ngược và hai lần chuyển màu sau là chuyển màu thuận. Dọc cột năm, từ trên xuống dưới, hai lần chuyển màu đầu là chuyển màu thuận và hai lần chuyển màu sau là chuyển màu ngược.'),
    ("s1_7", "Yêu cầu thứ hai. " + 'Không có khối vuông hai nhân hai ô nào trên bảng đèn mà cả bốn lần chuyển màu, theo chiều sang phải và xuống dưới, đều là chuyển màu thuận.'),
    ("s1_8", 'Chọn ngẫu nhiên một cách hiển thị đạt chuẩn của bảng đèn. Biết rằng ô bốn bốn khác màu với ô năm năm, tính xác suất để ô hai hai cùng màu với ô một một. Làm tròn đến hàng phần trăm.'),
    # Hồi 2 - tóm tắt
    ("s2_1", "Tóm tắt lại. Ta có bảng năm nhân năm, hàng đánh số từ trên xuống, cột đánh số từ trái sang."),
    ("s2_2", "Vòng màu thuận là đỏ sang vàng, vàng sang xanh, xanh về đỏ. Đi ngược vòng này là chuyển ngược."),
    ("s2_3", "Viền ngoài có quy luật chuyển màu cố định, và trong bảng không được có khối hai nhân hai nào toàn thuận."),
    ("s2_4", "Giả thiết là ô bốn bốn khác màu ô năm năm. Ta cần xác suất để ô hai hai cùng màu ô một một."),
    # Hồi 3 - Bước 1
    ("s3_1", "Bước một, tô viền. Xoay vòng ba màu không làm đổi thuận hay ngược, "
             "nên ta có thể giả sử ô một một màu đỏ."),
    ("s3_2", "Hàng một chuyển ngược cả bốn lần, ta được đỏ, xanh, vàng, đỏ, xanh."),
    ("s3_3", "Cột một ngược hai lần rồi thuận hai lần: đỏ, xanh, vàng, xanh, đỏ. "
             "Hàng năm lại chuyển ngược: đỏ, xanh, vàng, đỏ, xanh."),
    ("s3_4", "Cột năm bắt đầu từ xanh, thuận hai lần rồi ngược hai lần: xanh, đỏ, vàng, đỏ, xanh. "
             "Khớp đúng với góc dưới bên phải."),
    # Bước 2
    ("s3_5", "Bước hai. Ô hai bốn kề hai ô đỏ, nên chỉ có thể là vàng hoặc xanh."),
    ("s3_6", "Giả sử ô hai bốn màu xanh. Ô ba bốn kề cả xanh lẫn vàng, nên phải là đỏ."),
    ("s3_7", "Khi đó khối hai nhân hai ở góc trên bên phải có cả bốn lần chuyển màu đều thuận, trái yêu cầu thứ hai. "
             "Vậy ô hai bốn phải màu vàng."),
    ("s3_8", "Lập luận hoàn toàn tương tự ở góc dưới bên trái, ô bốn hai cũng phải màu vàng."),
    # Bước 3
    ("s3_9", "Bước ba, dùng giả thiết. Ô năm năm màu xanh, còn ô bốn bốn kề hai ô đỏ nên là vàng hoặc xanh."),
    ("s3_10", "Vì ô bốn bốn khác màu ô năm năm, nó phải là vàng."),
    ("s3_11", "Còn ô hai hai kề hai ô xanh, nên chỉ có thể là đỏ hoặc vàng. Ta chia hai trường hợp."),
    # Bước 4
    ("s3_12", "Trường hợp một, ô hai hai màu đỏ. Khi đó ô hai ba và ô ba hai kề cả đỏ lẫn vàng, nên đều là xanh."),
    ("s3_13", "Hai ô ba bốn và bốn ba đều kề ô vàng, mỗi ô chọn đỏ hoặc xanh, còn ô chính giữa tô vàng. "
              "Có bốn cách."),
    ("s3_14", "Riêng khi hai ô này cùng xanh, ô giữa còn có thể là đỏ, thêm một cách. "
              "Không có khối nào toàn thuận, nên trường hợp này có năm cách."),
    # Bước 5
    ("s3_15", "Trường hợp hai, ô hai hai màu vàng. Bốn ô quanh tâm là hai ba, ba hai, ba bốn, bốn ba "
              "đều kề ô vàng, nên chỉ có thể đỏ hoặc xanh."),
    ("s3_16", "Nếu ô giữa không phải vàng, bốn ô này buộc cùng một màu, và khi đó luôn có một khối toàn thuận. "
              "Vậy ô giữa màu vàng."),
    ("s3_17", "Cặp ô hai ba và ba bốn không được là đỏ và xanh, vì sẽ tạo khối toàn thuận ở góc trên bên phải. "
              "Cặp này còn ba cách."),
    ("s3_18", "Tương tự, cặp ô ba hai và bốn ba cũng có ba cách. Trường hợp này có ba nhân ba bằng chín cách."),
    # Hồi 4
    ("s4_1", "Tổng hợp lại, có năm cộng chín bằng mười bốn cách thỏa giả thiết. "
             "Ba màu của ô một một có vai trò như nhau, nên tỉ lệ này là tỉ lệ chung."),
    ("s4_2", "Trong đó có năm cách ô hai hai cùng màu đỏ với ô một một."),
    ("s4_3", "Vậy xác suất cần tìm bằng năm phần mười bốn, xấp xỉ không phẩy ba sáu."),
    # Hồi 5
    ("s5_1", "Đáp số: xác suất xấp xỉ không phẩy ba sáu. Chúc các bạn học tốt."),
]

INK = TEXT_MAIN
C_D, C_V, C_X = "D", "V", "X"
FILL = {C_D: "#FCA5A5", C_V: "#FDE68A", C_X: "#86EFAC"}
NAME = {C_D: "Đ", C_V: "V", C_X: "X"}
CELL = 0.8
GX0, GY0 = -3.25, 4.62          # mép trái / mép trên của bảng 5x5
TEXT_SZ = 28


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts), text_size=TEXT_SZ)


def cpos(i, j):
    return np.array([GX0 + (j - 0.5) * CELL, GY0 - (i - 0.5) * CELL, 0.0])


# ---- Cảnh mở đầu: bảng LED thật (nền tối, ô phát sáng) ----
LED = {C_D: "#F87171", C_V: "#FBBF24", C_X: "#4ADE80"}
LED_OFF = "#334155"
PANEL = "#1E293B"
HCELL = 0.98
HOOK_C = np.array([0.0, 2.62, 0.0])
NEXT = {C_D: C_V, C_V: C_X, C_X: C_D}       # chuyển màu thuận
# Một cách hiển thị đạt chuẩn (đúng lời giải, trường hợp ô (2;2) màu Đỏ)
HOOK_BOARD = ["DXVDX",
              "XDXVD",
              "VXVDV",
              "XVDVD",
              "DXVDX"]


def _check_hook_board():
    b = HOOK_BOARD
    thuan = lambda a, c: NEXT[a] == c
    for i in range(5):
        for j in range(5):
            if j < 4:
                assert b[i][j] != b[i][j + 1]
            if i < 4:
                assert b[i][j] != b[i + 1][j]
    for r in (0, 4):
        assert all(not thuan(b[r][j], b[r][j + 1]) for j in range(4))
    col = lambda j: [b[i][j] for i in range(5)]
    c1, c5 = col(0), col(4)
    assert [thuan(c1[k], c1[k + 1]) for k in range(4)] == [False, False, True, True]
    assert [thuan(c5[k], c5[k + 1]) for k in range(4)] == [True, True, False, False]
    for i in range(4):
        for j in range(4):
            assert not (thuan(b[i][j], b[i][j + 1]) and thuan(b[i + 1][j], b[i + 1][j + 1])
                        and thuan(b[i][j], b[i + 1][j]) and thuan(b[i][j + 1], b[i + 1][j + 1]))
    assert b[3][3] != b[4][4]


_check_hook_board()


def hpos(i, j):
    return HOOK_C + np.array([(j - 3) * HCELL, (3 - i) * HCELL, 0.0])


def serif(s, size, color=INK, weight=NORMAL):
    return Text(s, font=SERIF_FONT, font_size=size, color=color, weight=weight)


class Led5x5ChuyenMauScene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # Bảng đèn: tô màu, ghi ứng viên, khối 2x2
    # ------------------------------------------------------------------ #
    def build_grid(self):
        self.sq, self.lab, self.cand = {}, {}, {}
        cells = VGroup()
        for i in range(1, 6):
            for j in range(1, 6):
                s = Square(CELL, stroke_color=TEXT_SUB, stroke_width=1.6, fill_color=BG, fill_opacity=0)
                s.move_to(cpos(i, j))
                self.sq[(i, j)] = s
                cells.add(s)
        nums = VGroup()
        for k in range(1, 6):
            nums.add(MathTex(str(k), font_size=30, color=TEXT_SUB).move_to(cpos(1, k) + UP * 0.66))
            nums.add(MathTex(str(k), font_size=30, color=TEXT_SUB).move_to(cpos(k, 1) + LEFT * 0.64))
        return cells, nums

    def paint(self, i, j, c, opacity=0.92):
        anims = [self.sq[(i, j)].animate.set_fill(FILL[c], opacity)]
        old = self.lab.pop((i, j), None)
        if old is not None:
            anims.append(FadeOut(old))
        cd = self.cand.pop((i, j), None)
        if cd is not None:
            anims.append(FadeOut(cd))
        lab = serif(NAME[c], 30).move_to(cpos(i, j))
        lab.set_z_index(5)
        self.lab[(i, j)] = lab
        anims.append(Write(lab))
        return AnimationGroup(*anims)

    def unpaint(self, i, j):
        anims = [self.sq[(i, j)].animate.set_fill(BG, 0)]
        old = self.lab.pop((i, j), None)
        if old is not None:
            anims.append(FadeOut(old))
        return AnimationGroup(*anims)

    def candidate(self, i, j, text):
        old = self.cand.pop((i, j), None)
        lab = serif(text, 22, TEXT_SUB).move_to(cpos(i, j))
        lab.set_z_index(5)
        self.cand[(i, j)] = lab
        return AnimationGroup(*([FadeOut(old)] if old else []), Write(lab))

    def drop_candidate(self, i, j):
        old = self.cand.pop((i, j), None)
        return FadeOut(old) if old else Wait(0)

    def paint_run(self, cells, lag=0.22):
        return LaggedStart(*[self.paint(i, j, c) for (i, j, c) in cells], lag_ratio=lag)

    @staticmethod
    def block(i, j, color=PURPLE):
        """Khung khối 2x2 (góc trên trái (i;j)) + 4 mũi tên chuyển màu sang phải / xuống dưới."""
        center = (cpos(i, j) + cpos(i + 1, j + 1)) / 2
        frame = Square(2 * CELL, stroke_color=color, stroke_width=4.2, fill_opacity=0).move_to(center)
        arrows = VGroup()
        for a, b in (((i, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1)),
                     ((i, j), (i + 1, j)), ((i, j + 1), (i + 1, j + 1))):
            p, q = cpos(*a), cpos(*b)
            d = (q - p) / np.linalg.norm(q - p)
            arrows.add(Arrow(p + d * 0.2, q - d * 0.2, buff=0, color=color, stroke_width=3.2,
                             tip_length=0.12, max_tip_length_to_length_ratio=0.4))
        g = VGroup(frame, arrows)
        g.set_z_index(8)
        return g

    def build_wheel(self):
        """Vòng màu thuận Đỏ -> Vàng -> Xanh -> Đỏ (theo chiều kim đồng hồ)."""
        c0, r = np.array([2.45, 3.05, 0.0]), 0.82
        ang = {C_D: 90, C_V: -30, C_X: 210}
        nodes, pts = VGroup(), {}
        for c in (C_D, C_V, C_X):
            p = c0 + r * np.array([np.cos(np.radians(ang[c])), np.sin(np.radians(ang[c])), 0])
            pts[c] = p
            disk = Circle(0.27, stroke_color=TEXT_SUB, stroke_width=1.4, fill_color=FILL[c], fill_opacity=0.95)
            nodes.add(VGroup(disk.move_to(p), serif(NAME[c], 26).move_to(p)))
        arcs = VGroup()
        for a, b in ((C_D, C_V), (C_V, C_X), (C_X, C_D)):
            arcs.add(CurvedArrow(pts[a], pts[b], angle=-TAU / 5, color=TEAL, stroke_width=2.6,
                                 tip_length=0.14).scale(0.62, about_point=(pts[a] + pts[b]) / 2))
        title = serif("thuận", 22, TEAL).move_to(c0)
        return VGroup(arcs, nodes, title)

    # ------------------------------------------------------------------ #
    def page(self, paragraphs, gaps):
        """Xếp các đoạn văn đề bài thành 1 trang lề trái, trả về list đoạn (để làm nổi từng ý)."""
        top = Z2_STAGE[1] - 0.12
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus(page, keep):
        anims = []
        for para in page:
            target = 1.0 if any(para is k for k in keep) else 0.28
            anims.append(para.animate.set_opacity(target))
        return AnimationGroup(*anims)

    # ------------------------------------------------------------------ #
    def build_hook_board(self):
        """Bảng LED 5x5 nền tối, ô bo góc phát sáng; trả (nhóm, dict ô)."""
        panel = RoundedRectangle(corner_radius=0.22, width=5 * HCELL + 0.36, height=5 * HCELL + 0.36,
                                 fill_color=PANEL, fill_opacity=1, stroke_color="#0F172A", stroke_width=2)
        panel.move_to(HOOK_C)
        cells = {}
        for i in range(1, 6):
            for j in range(1, 6):
                c = RoundedRectangle(corner_radius=0.12, width=HCELL - 0.12, height=HCELL - 0.12,
                                     fill_color=LED_OFF, fill_opacity=1, stroke_width=0)
                cells[(i, j)] = c.move_to(hpos(i, j))
        return VGroup(panel, *cells.values()), cells

    def flicker(self, cells, seed=7, frames=9):
        """Ô đổi màu loạn xạ rồi khựng lại từng ô, lan từ góc dưới phải về ô (1;1)."""
        rng = np.random.default_rng(seed)
        keys = list(cells)
        seq = {k: [LED[c] for c in rng.choice([C_D, C_V, C_X], frames)] for k in keys}
        order = sorted(keys, key=lambda k: (-(k[0] + k[1]), k[0]))
        lock_at = {k: 0.42 + 0.55 * n / (len(order) - 1) for n, k in enumerate(order)}

        def upd(group, a):
            f = int(a * 26) % frames
            for k, cell in cells.items():
                col = LED[HOOK_BOARD[k[0] - 1][k[1] - 1]] if a >= lock_at[k] else seq[k][f]
                cell.set_fill(col, 1)
        return UpdateFromAlphaFunc(VGroup(*cells.values()), upd)

    def cold_open(self):
        board, cells = self.build_hook_board()
        # khung hình đầu tiên đã có bảng sáng (làm ảnh bìa TikTok)
        rng = np.random.default_rng(3)
        for cell in cells.values():
            cell.set_fill(LED[rng.choice([C_D, C_V, C_X])], 1)
        self.add(board)

        ring = RoundedRectangle(corner_radius=0.14, width=HCELL - 0.02, height=HCELL - 0.02,
                                stroke_color="#F8FAFC", stroke_width=6, fill_opacity=0).move_to(hpos(1, 1))
        qmark = MathTex("?", font_size=64, color="#F8FAFC").move_to(hpos(2, 2))
        link = CurvedArrow(hpos(1, 1) + np.array([0.30, -0.06, 0]), hpos(2, 2) + np.array([0.06, 0.30, 0]),
                           angle=-TAU / 6, color="#F8FAFC", stroke_width=4, tip_length=0.16)
        hook_q = make_inline_row([T("Ô"), M_(r"\boldsymbol{(2;2)}"), T("cùng màu ô"), M_(r"\boldsymbol{(1;1)?}")],
                                 text_size=42, weight=BOLD, buff=0.18)
        hook_q.move_to([0, -1.75, 0])
        sub = make_inline_row([T("Đoán trước khi xem lời giải.", TEXT_SUB)], text_size=26)
        sub.next_to(hook_q, DOWN, buff=0.34)
        self.assert_layout_safe(board, "vung2", "hook_board")
        self.assert_layout_safe(VGroup(hook_q, sub), "vung3", "hook_text")

        self.speak("s1_0", Succession(
            self.flicker(cells, ).set_run_time(1.7),
            AnimationGroup(cells[(2, 2)].animate.set_fill(LED_OFF, 1), Create(ring),
                           FadeIn(qmark, scale=1.6), run_time=0.45),
            AnimationGroup(Create(link), smooth_write(hook_q), run_time=0.6),
            smooth_reveal(sub, run_time=0.35),
        ), pause=0.32, max_anim=3.1)
        self.mark_qa("hoi1_hook")
        mini = VGroup(board, ring, qmark, link)
        return mini, VGroup(hook_q, sub)

    def construct(self):
        mini, hook_text = self.cold_open()
        title = make_title("Bảng LED ba màu")
        step = make_step_label("Đề bài · trang 1/2")
        mini_target = mini.copy().scale(0.80 / mini.height).move_to([3.3, 6.52, 0])
        mini_target[1].set_stroke(width=1.6)   # viền ô (1;1)
        mini_target[3].set_stroke(width=1.2)   # mũi tên
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.3:
            raise ValueError("bảng thu nhỏ đè tiêu đề")
        if mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.08:
            raise ValueError("bảng thu nhỏ đè huy hiệu")
        self.speak("s1_1", FadeOut(hook_text, shift=DOWN * 0.2),
                   Transform(mini, mini_target), smooth_write(title), smooth_reveal(step),
                   pause=0.32, max_anim=1.8)

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), FadeIn(step, shift=UP * 0.08))

        # ================= HỒI 1: TRÍCH ĐỀ =================
        sz, pt = 27, 0.545
        p1 = make_paragraph([("b", "Câu 2."), T("Một bảng đèn LED trang trí hình vuông kích thước"),
                             M_(r"5 \times 5"), T("gồm"), M_("25"), T("ô vuông nhỏ"), M_("(5"),
                             T("hàng đánh số từ"), M_("1"), T("đến"), M_("5"), T("từ trên xuống dưới và"),
                             M_("5"), T("cột đánh số từ"), M_("1"), T("đến"), M_("5"),
                             T("từ trái sang phải). Mỗi ô đèn phát sáng đúng một trong ba màu: Đỏ, Vàng, Xanh"
                               " sao cho hai ô chung cạnh luôn khác màu nhau.")], text_size=sz, pitch=pt)
        p2 = make_paragraph([T("Khi xét từ một ô sang một ô kề nó (chung cạnh), sự chuyển màu theo đúng thứ tự"
                               " vòng tròn Đỏ"), M_(r"\to"), T("Vàng"), M_(r"\to"), T("Xanh"), M_(r"\to"),
                             T("Đỏ được gọi là"), ("i", "chuyển màu thuận"), T(", còn theo chiều ngược lại (Đỏ"),
                             M_(r"\to"), T("Xanh"), M_(r"\to"), T("Vàng"), M_(r"\to"), T("Đỏ) được gọi là"),
                             ("i", "chuyển màu ngược"), T(".")], text_size=sz, pitch=pt)
        p3 = make_paragraph([T("Một cách hiển thị của bảng đèn được gọi là"), ("i", "đạt chuẩn"),
                             T("nếu thỏa mãn đồng thời hai yêu cầu sau:")], text_size=sz, pitch=pt)
        page1 = self.page([p1, p2, p3], [0.34, 0.34, 0])
        self.assert_layout_safe(page1, "vung2_3", "de_trang1")

        self.speak("s1_2", Succession(Write(page1, lag_ratio=0.04, run_time=2.6),
                                      self.focus(page1, [p1]).set_run_time(0.4)), pause=0.32, max_anim=3.0)
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_trang1")

        bullet_ind = 0.72
        p4 = make_paragraph([M_("1."), T("Trên viền ngoài của bảng đèn:")], text_size=sz, pitch=pt, indent=0.2)

        def bullet(parts):
            para = make_paragraph(parts, text_size=sz, pitch=pt, indent=bullet_ind)
            dot = MathTex(r"\bullet", font_size=sz * 1.1, color=INK)
            dot.move_to([LEFT_COL_X + bullet_ind - 0.24, para[0].get_center()[1], 0])
            return VGroup(dot, *para)

        p5 = bullet([T("Dọc hàng"), M_("1"), T("và hàng"), M_("5"), T("(từ trái sang phải), cả"), M_("4"),
                     T("lần chuyển màu liên tiếp đều là chuyển màu ngược.")])
        p6 = bullet([T("Dọc cột"), M_("1"), T("(từ trên xuống dưới),"), M_("2"),
                     T("lần chuyển màu đầu là chuyển màu ngược và"), M_("2"),
                     T("lần chuyển màu sau là chuyển màu thuận.")])
        p7 = bullet([T("Dọc cột"), M_("5"), T("(từ trên xuống dưới),"), M_("2"),
                     T("lần chuyển màu đầu là chuyển màu thuận và"), M_("2"),
                     T("lần chuyển màu sau là chuyển màu ngược.")])
        p8 = make_paragraph([M_("2."), T("Không có khối vuông"), M_(r"2 \times 2"),
                             T("ô nào trên bảng đèn mà cả"), M_("4"),
                             T("lần chuyển màu (theo chiều sang phải và xuống dưới) đều là chuyển màu thuận.")],
                            text_size=sz, pitch=pt, indent=0.2)
        p9 = make_paragraph([T("Chọn ngẫu nhiên một cách hiển thị đạt chuẩn của bảng đèn. Biết rằng ô"),
                             M_("(4;4)"), T("khác màu với ô"), M_("(5;5)"), T(", tính xác suất để ô"),
                             M_("(2;2)"), T("cùng màu với ô"), M_("(1;1)"), T(". Làm tròn đến hàng phần trăm.")],
                            text_size=sz, pitch=pt)
        page2 = self.page([p4, p5, p6, p7, p8, p9], [0.2, 0.2, 0.2, 0.34, 0.34, 0])
        self.assert_layout_safe(page2, "vung2_3", "de_trang2")
        page2.set_opacity(1)
        self.speak("s1_5", Succession(
            AnimationGroup(FadeOut(page1, shift=UP * 0.3), new_step("Đề bài · trang 2/2"), run_time=0.5),
            Write(page2, lag_ratio=0.04, run_time=2.6),
            self.focus(page2, [p4, p5]).set_run_time(0.4)), pause=0.32, max_anim=3.5)
        self.speak("s1_6", self.focus(page2, [p4, p6, p7]), pause=0.32)
        self.speak("s1_7", self.focus(page2, [p8]), pause=0.32)
        self.speak("s1_8", self.focus(page2, [p9]), pause=0.72)
        self.mark_qa("hoi1_de_trang2")

        # ================= HỒI 2: TÓM TẮT =================
        cells, nums = self.build_grid()
        wheel = self.build_wheel()
        self.assert_layout_safe(VGroup(cells, nums, wheel), "vung2", "hinh")
        r1 = row(T("Mỗi ô một trong ba màu; ô kề nhau khác màu."))
        r2 = row(T("Hàng"), M_("1"), T("và hàng"), M_("5{:}"), T("cả bốn lần đều ngược."))
        r3 = row(T("Cột"), M_("1{:}"), T("ngược, ngược, thuận, thuận."))
        r4 = row(T("Cột"), M_("5{:}"), T("thuận, thuận, ngược, ngược."))
        r5 = row(T("Không có khối"), M_(r"2 \times 2"), T("nào toàn thuận."))
        g2 = layout_left_column([r1, r2, r3, r4, r5], top_y=-1.08, buff=0.2)
        q_box = make_box(VGroup(row(T("Biết"), M_("(4;4)"), T("khác màu"), M_("(5;5)")),
                                row(T("Tính xác suất"), M_("(2;2)"), T("cùng màu"), M_("(1;1)"))
                                ).arrange(DOWN, buff=0.16), border_color=TEAL)
        q_box.move_to([0, -4.98, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak("s2_1", FadeOut(page2, shift=UP * 0.3), FadeOut(mini), new_step("Tóm tắt đề"),
                   LaggedStart(Create(cells, lag_ratio=0.03), Write(nums), lag_ratio=0.4),
                   Write(r1), max_anim=2.2)
        self.speak("s2_2", LaggedStart(*[FadeIn(n, scale=0.85) for n in wheel[1]], Create(wheel[0]),
                                       Write(wheel[2]), lag_ratio=0.3), max_anim=2.2)
        self.speak("s2_3", LaggedStart(Write(r2), Write(r3), Write(r4), Write(r5), lag_ratio=0.5),
                   max_anim=2.6)
        self.speak("s2_4", FadeIn(q_box, shift=UP * 0.1), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= BƯỚC 1: TÔ VIỀN =================
        pin = make_pin_note([T("Biết"), M_("(4;4)"), T("khác màu"), M_("(5;5)")])
        a1 = row(T("Ba màu vai trò như nhau: giả sử ô"), M_("(1;1)"), T("màu Đỏ."))
        a2 = row(T("Hàng"), M_("1"), T("và hàng"), M_("5{:}"), T("Đỏ, Xanh, Vàng, Đỏ, Xanh."))
        a3 = row(T("Cột"), M_("1{:}"), T("Đỏ, Xanh, Vàng, Xanh, Đỏ."))
        a4 = row(T("Cột"), M_("5{:}"), T("Xanh, Đỏ, Vàng, Đỏ, Xanh."))
        g31 = layout_left_column([a1, a2, a3, a4], top_y=-1.12, buff=0.3)
        self.assert_layout_safe(g31, "vung3", "buoc1")
        self.assert_layout_safe(pin, "vung2", "pin")
        R = [C_D, C_X, C_V, C_D, C_X]
        self.speak("s3_1", FadeOut(g2), FadeOut(q_box), new_step("Bước 1 · Tô viền"), FadeIn(pin),
                   Write(a1), self.paint(1, 1, C_D), max_anim=1.8)
        self.speak("s3_2", self.paint_run([(1, j, R[j - 1]) for j in range(2, 6)]), Write(a2), max_anim=2.2)
        self.speak("s3_3", self.paint_run([(i, 1, c) for i, c in zip(range(2, 6), [C_X, C_V, C_X, C_D])]
                                          + [(5, j, R[j - 1]) for j in range(2, 6)], lag=0.14),
                   Write(a3), max_anim=2.6)
        self.speak("s3_4", self.paint_run([(i, 5, c) for i, c in zip(range(2, 5), [C_D, C_V, C_D])]),
                   Write(a4), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: HAI Ô BỊ ÉP =================
        b1 = row(T("Ô"), M_("(2;4)"), T("kề hai ô Đỏ nên là Vàng hoặc Xanh."))
        b2 = row(T("Nếu"), M_("(2;4)"), T("Xanh thì"), M_("(3;4)"), T("phải Đỏ,"))
        b2b = row(T("tạo khối"), M_(r"2 \times 2"), T("toàn thuận: loại."))
        b3 = row(T("Vậy"), M_("(2;4)"), T("màu Vàng; tương tự"), M_("(4;2)"), T("màu Vàng."))
        g32 = layout_left_column([b1, b2, b2b, b3], top_y=-1.12, buff=0.3)
        b2b.shift(RIGHT * 0.5)
        self.assert_layout_safe(g32, "vung3", "buoc2")
        blk = self.block(2, 4)
        blk2 = self.block(3, 1)
        self.speak("s3_5", FadeOut(g31), new_step("Bước 2 · Hai ô bị ép màu"),
                   self.candidate(2, 4, "V/X"), Write(b1))
        self.speak("s3_6", self.paint(2, 4, C_X, opacity=0.55), self.paint(3, 4, C_D, opacity=0.55),
                   Write(b2), Write(b2b), max_anim=1.8)
        self.speak("s3_7", Create(blk), max_anim=1.2, pause=0.1)
        self.play(FadeOut(blk), self.unpaint(3, 4), self.paint(2, 4, C_V), Write(b3), run_time=1.2)
        self.wait(0.3)
        self.speak("s3_8", Succession(Create(blk2, run_time=0.8), FadeOut(blk2, run_time=0.5)),
                   self.paint(4, 2, C_V), max_anim=1.8, pause=0.72)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: DÙNG GIẢ THIẾT =================
        c1 = row(T("Ô"), M_("(4;4)"), T("kề hai ô Đỏ nên là Vàng hoặc Xanh."))
        c2 = row(T("Mà"), M_("(5;5)"), T("Xanh,"), M_("(4;4)"), T("khác màu nên là Vàng."))
        c3 = row(T("Ô"), M_("(2;2)"), T("kề hai ô Xanh nên là Đỏ hoặc Vàng."))
        g33 = layout_left_column([c1, c2, c3], top_y=-1.12, buff=0.3)
        self.assert_layout_safe(g33, "vung3", "buoc3")
        self.speak("s3_9", FadeOut(g32), new_step("Bước 3 · Dùng giả thiết"),
                   self.candidate(4, 4, "V/X"), Write(c1), max_anim=1.8)
        self.speak("s3_10", self.paint(4, 4, C_V), Write(c2))
        self.speak("s3_11", self.candidate(2, 2, "Đ/V"), Write(c3), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: (2;2) ĐỎ =================
        d1 = row(M_("(2;3), (3;2)"), T("kề Đỏ và Vàng nên đều Xanh."))
        d2 = row(M_("(3;4), (4;3)"), T("là Đỏ hoặc Xanh,"), M_("(3;3)"), T("Vàng:"), M_("4"), T("cách."))
        d3 = row(T("Khi"), M_("(3;4), (4;3)"), T("cùng Xanh, ô"), M_("(3;3)"))
        d3b = row(T("còn có thể là Đỏ: thêm"), M_("1"), T("cách."))
        d4 = row(T("Trường hợp"), M_("(2;2)"), T("Đỏ có"), M_("4 + 1 = 5", TEAL), T("cách."))
        g34 = layout_left_column([d1, d2, d3, d3b, d4], top_y=-1.12, buff=0.26)
        d3b.shift(RIGHT * 0.5)
        self.assert_layout_safe(g34, "vung3", "buoc4")
        self.speak("s3_12", FadeOut(g33), new_step("Bước 4 · Ô (2;2) màu Đỏ"), self.paint(2, 2, C_D),
                   LaggedStart(self.paint(2, 3, C_X), self.paint(3, 2, C_X), lag_ratio=0.4),
                   Write(d1), max_anim=1.8)
        self.speak("s3_13", self.candidate(3, 4, "Đ/X"), self.candidate(4, 3, "Đ/X"),
                   self.candidate(3, 3, "V"), Write(d2), max_anim=1.8)
        self.speak("s3_14", self.candidate(3, 3, "V/Đ"), Write(d3), Write(d3b), Write(d4), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi3_buoc4")

        # ================= BƯỚC 5: (2;2) VÀNG =================
        e1 = row(T("Bốn ô"), M_("(2;3), (3;2), (3;4), (4;3)"), T("kề ô Vàng,"))
        e1b = row(T("nên chỉ là Đỏ hoặc Xanh."))
        e2 = row(T("Nếu"), M_("(3;3)"), T("khác Vàng thì có khối toàn thuận,"))
        e2b = row(T("nên"), M_("(3;3)"), T("màu Vàng."))
        e3 = row(T("Cặp"), M_("(2;3), (3;4)"), T("không là Đỏ, Xanh:"), M_("3"), T("cách."))
        e4 = row(T("Cặp"), M_("(3;2), (4;3)"), T("cũng vậy, nên có"), M_(r"3 \cdot 3 = 9", TEAL), T("cách."))
        g35 = layout_left_column([e1, e1b, e2, e2b, e3, e4], top_y=-1.12, buff=0.22)
        e1b.shift(RIGHT * 0.5)
        e2b.shift(RIGHT * 0.5)
        self.assert_layout_safe(g35, "vung3", "buoc5")
        ring = [(2, 3), (3, 2), (3, 4), (4, 3)]
        blk3 = self.block(2, 3)
        self.speak("s3_15", FadeOut(g34), new_step("Bước 5 · Ô (2;2) màu Vàng"),
                   self.unpaint(2, 3), self.unpaint(3, 2), self.drop_candidate(3, 3),
                   self.paint(2, 2, C_V),
                   *[self.candidate(i, j, "Đ/X") for (i, j) in ring], Write(e1), Write(e1b), max_anim=1.8)
        self.speak("s3_16", self.paint(3, 3, C_V), Write(e2), Write(e2b), max_anim=1.6)
        self.speak("s3_17", self.paint(2, 3, C_D, opacity=0.55), self.paint(3, 4, C_X, opacity=0.55),
                   Create(blk3), Write(e3), max_anim=1.8, pause=0.1)
        self.play(FadeOut(blk3), self.unpaint(2, 3), self.unpaint(3, 4),
                  self.candidate(2, 3, "Đ/X"), self.candidate(3, 4, "Đ/X"), run_time=0.9)
        self.wait(0.2)
        self.speak("s3_18", Write(e4), pause=0.72)
        self.mark_qa("hoi3_buoc5")

        # ================= HỒI 4: KẾT LUẬN =================
        f1 = row(T("Số cách thỏa giả thiết:"), M_("5 + 9 = 14."))
        f2 = row(T("Số cách"), M_("(2;2)"), T("cùng màu"), M_(r"(1;1){:}\; 5."))
        f3 = row(T("Xác suất"), M_(r"P = \dfrac{5}{14} \approx 0{,}36", TEAL))
        g4 = layout_left_column([f1, f2, f3], top_y=-1.12, buff=0.34)
        self.assert_layout_safe(g4, "vung3", "ket_luan")
        self.speak("s4_1", FadeOut(g35), new_step("Kết luận"), Write(f1))
        self.speak("s4_2", Write(f2))
        self.speak("s4_3", Write(f3), pause=0.72)
        self.mark_qa("hoi4_ket_luan")

        # ================= HỒI 5: ĐÁP SỐ =================
        ans = make_box(row(T("Đáp số:", ANS_BORDER), M_(r"P = \dfrac{5}{14} \approx 0{,}36")),
                       fill_color=ANS_BG, border_color=ANS_BORDER)
        ans.move_to([0, -3.0, 0])
        cta = row(T("Lưu lại để ôn thi nhé.", TEXT_SUB)).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s5_1", FadeOut(g4), new_step("Đáp số"), FadeIn(ans, shift=UP * 0.1), FadeIn(cta),
                   pause=0.85)
        self.mark_qa("hoi5_dap_so")
