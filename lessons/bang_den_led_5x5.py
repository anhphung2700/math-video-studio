from manim import *
from studio_core import *
import numpy as np
import studio_core.tts_ffmpeg as _tts

_tts.RATE = "+5%"  # bài này dùng giọng nhanh hơn mặc định (+5%), pitch -2Hz giữ nguyên

SEGMENTS = [
    ("s01", "Đếm trực tiếp bảng đèn ba màu này thì rối tung, nhưng biến màu thành số thì giải cực mượt."),
    ("s02", "Ta xét ngay bài toán bảng đèn lét năm nhân năm sau."),
    ("s03", "Bảng đèn hình vuông năm nhân năm gồm hai mươi lăm ô, hàng cột đánh số từ một đến năm."),
    ("s04", "Mỗi ô sáng một trong ba màu đỏ, vàng, xanh sao cho hai ô chung cạnh luôn khác màu."),
    ("s05", "Đi theo vòng đỏ, vàng, xanh, đỏ là chuyển màu thuận; đi theo chiều ngược lại là chuyển màu ngược."),
    ("s06", "Cách hiển thị đạt chuẩn cần thỏa mãn hai yêu cầu. Thứ nhất, dọc hàng một và hàng năm từ trái sang phải, cả bốn bước đều là ngược."),
    ("s07", "Dọc cột một từ trên xuống có hai bước ngược rồi hai bước thuận; còn cột năm thì ngược lại, hai thuận rồi hai ngược."),
    ("s08", "Thứ hai, không có khối hai nhân hai nào mà cả bốn bước sang phải và xuống dưới đều là chuyển màu thuận."),
    ("s09", "Biết ô bốn bốn khác màu ô năm năm, tính xác suất để ô hai hai cùng màu ô một một, làm tròn đến hàng phần trăm."),
    ("s10", "Để gỡ nút thắt, ta gán ba màu theo số dư chia ba: đỏ không, vàng một, xanh hai."),
    ("s11", "Mỗi bước thuận tăng một đơn vị, bước ngược giảm một đơn vị. Xét một vòng kín hai nhân hai bất kỳ."),
    ("s12", "Tổng bốn bước cộng trừ một phải chia hết cho ba, nên bắt buộc bằng không."),
    ("s13", "Do đó khi đặt hát một một bằng không, mỗi ô có đúng một số nguyên duy nhất, và mỗi bảng số ứng với ba cách tô màu."),
    ("s14", "Bước một, xuất phát từ hát một một bằng không, ta điền ngay được toàn bộ viền ngoài theo đúng quy luật cộng trừ một."),
    ("s15", "Đáng chú ý là đi theo hai nhánh khác nhau đều hội tụ khớp đúng âm bốn tại góc năm năm."),
    ("s16", "Với mỗi khối hai nhân hai, hiệu hai ô chéo nhau chỉ nhận âm hai, không hoặc dương hai; bằng dương hai khi và chỉ khi cả bốn bước đều thuận."),
    ("s17", "Vậy điều kiện cấm khối hai nhân hai tương đương dọc mọi đường chéo từ trên trái xuống dưới phải, giá trị hát không tăng."),
    ("s18", "Bước hai, nhìn hai đường chéo phụ hai bên: kẹp giữa hai số âm hai nên ô hai bốn và ô bốn hai bị khóa cứng bằng âm hai."),
    ("s19", "Đặt bảy ô lõi còn lại là a, e, ca trên chéo chính, cùng bê, ép và dê, hát ở hai chéo kề."),
    ("s20", "Vì đều kề số âm hai nên bê, ép, dê, hát chỉ nhận âm một hoặc âm ba, thỏa mãn bê lớn hơn bằng ép và dê lớn hơn bằng hát."),
    ("s21", "Ô bốn bốn kề âm ba nên ca thuộc âm hai hoặc âm bốn; để khác màu với ô năm năm bằng âm bốn, bắt buộc ca bằng âm hai."),
    ("s22", "Tương tự, ô hai hai kề âm một nên a thuộc không hoặc âm hai; để cùng màu với ô một một bằng không, ta cần a bằng không."),
    ("s23", "Bước ba, dọc chéo chính ta có a lớn hơn bằng e lớn hơn bằng âm hai, với e chẵn nên chỉ có đúng ba bộ a, e, ca."),
    ("s24", "Trường hợp một: a bằng không, e bằng không, ca bằng âm hai. Vì e bằng không kề cả bốn ô chéo phụ nên ép cả bốn ô đều bằng âm một, được một bảng."),
    ("s25", "Trường hợp hai: a bằng không, e bằng âm hai, ca bằng âm hai. Do a bằng không nên bê và dê bắt buộc bằng âm một."),
    ("s26", "Còn e và ca bằng âm hai kề được cả âm một lẫn âm ba, nên ép và hát mỗi ô có hai cách chọn độc lập, được hai nhân hai bằng bốn bảng."),
    ("s27", "Trường hợp ba: cả a, e, ca đều bằng âm hai. Lúc này mọi giá trị âm một hay âm ba đều tự động thỏa điều kiện kề nhau."),
    ("s28", "Ta chỉ cần giữ điều kiện không tăng theo đường chéo: cặp bê ép có ba cách chọn, cặp dê hát cũng có ba cách chọn."),
    ("s29", "Hai cặp này hoàn toàn độc lập nên trường hợp ba có ba nhân ba bằng chín bảng."),
    ("s30", "Bước bốn, tổng cộng có một cộng bốn cộng chín bằng mười bốn bảng thỏa điều kiện, trong đó năm bảng có a bằng không."),
    ("s31", "Vì mỗi bảng số ứng với đúng ba cách tô màu nên hệ số ba triệt tiêu gọn khi lập tỉ số."),
    ("s32", "Xác suất cần tìm bằng năm phần mười bốn, xấp xỉ không phẩy ba năm bảy một, làm tròn đến hàng phần trăm là không phẩy ba sáu."),
    ("s33", "Tóm lại, chìa khóa của bài toán là số hóa ba màu thành hàm độ cao để biến ràng buộc khối hai nhân hai thành tính không tăng theo đường chéo."),
    ("s34", "Từ đó khóa cứng hai ô phụ, chia gọn ba trường hợp trên đường chéo chính là ra ngay đáp số."),
    ("s35", "Vậy xác suất cần tìm làm tròn đến hàng phần trăm là không phẩy ba sáu."),
    ("s36", "Đừng quên theo dõi kênh Ga Toán Học để đón xem thêm nhiều bài toán hay nữa nhé."),
]

# ------------------------------------------------------------------ #
# Hằng số hình học & màu
# ------------------------------------------------------------------ #
INK = TEXT_MAIN
RED_S, YEL_S, BLU_S = "#DC2626", "#D97706", "#2563EB"
COL = {0: ("#FCA5A5", 0.85, RED_S), 1: ("#FDE68A", 0.90, YEL_S), 2: ("#93C5FD", 0.85, BLU_S)}
ST = {
    "blank": ("#FFFFFF", 0.55, "#94A3B8"),
    "num": ("#FFFFFF", 0.92, "#64748B"),
    "amber": ("#FEF3C7", 1.0, YEL_S),
    "teal": ("#CCFBF1", 1.0, TEAL),
    "purple": ("#EDE9FE", 1.0, PURPLE),
}
GRID_CENTER = np.array([-0.65, 2.45, 0.0])
CELL = 0.72
CYCLE_CENTER = np.array([2.82, 3.38, 0.0])
INSET_CENTER = np.array([2.82, 1.45, 0.0])
IS = 0.56  # cạnh ô của khối 2x2 phóng to
PAUSE_N, PAUSE_S = 0.24, 0.55


def cc(r, c):
    return GRID_CENTER + np.array([(c - 3) * CELL, (3 - r) * CELL, 0.0])


def icc(i, j):
    return INSET_CENTER + np.array([(j - 0.5) * IS, (0.5 - i) * IS, 0.0])


def hboard(f, h):
    return [[0, -1, -2, -3, -4], [-1, 0, -1, -2, -3], [-2, -1, -2, f, -2],
            [-1, -2, h, -2, -3], [0, -1, -2, -3, -4]]


HA, HB = hboard(-1, -3), hboard(-3, -1)  # hai cấu hình hợp lệ (H(1;1)=0, H(2;2)=0, H(4;4)=-2, H(5;5)=-4)


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def RW(*parts, size=25, weight=NORMAL):
    return make_inline_row(list(parts), text_size=size, weight=weight)


def LABEL(*parts):
    return RW(*parts, size=25, weight=BOLD)


def sty(cell, s, w=2.4):
    fill, op, stroke = s
    return cell.animate.set_fill(fill, opacity=op).set_stroke(stroke, width=w)


def apply_style(cell, s, w=2.4):
    fill, op, stroke = s
    cell.set_fill(fill, opacity=op)
    cell.set_stroke(stroke, width=w)


def arr(p, q, color, width=5.0, tip=0.16):
    return Arrow(p, q, buff=0, color=color, stroke_width=width, tip_length=tip,
                 max_tip_length_to_length_ratio=0.6, max_stroke_width_to_length_ratio=30)


def edge_arrow(a, b, color):
    pa, pb = cc(*a), cc(*b)
    mid, d = (pa + pb) / 2, (pb - pa) / np.linalg.norm(pb - pa)
    return arr(mid - 0.21 * d, mid + 0.21 * d, color, 5.5, 0.17).set_z_index(3)


def cross(center, half, color=RED_S, width=6.0):
    center = np.array(center)
    return VGroup(Line(center + [-half, half, 0], center + [half, -half, 0], color=color, stroke_width=width),
                  Line(center + [-half, -half, 0], center + [half, half, 0], color=color, stroke_width=width))


def poly(pts, color, width=8):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners(pts)
    return m


def pol(center, rad, deg):
    a = np.deg2rad(deg)
    return center + rad * np.array([np.cos(a), np.sin(a), 0.0])


class BangDenLed5x5Scene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # tiện ích
    # ------------------------------------------------------------------ #
    def num_mob(self, r, c, s, color=INK, size=44, letter=False):
        tex = r"\boldsymbol{%s}" % s if letter else r"\mathbf{%s}" % s
        return MathTex(tex, font_size=size, color=color).move_to(cc(r, c)).set_z_index(2)

    def put(self, r, c, s, color=INK, size=44, letter=False):
        """Điền/đổi giá trị ô (r;c): FadeIn nếu trống, Transform nếu đã có."""
        new = self.num_mob(r, c, s, color, size, letter)
        old = self.nums.get((r, c))
        if old is None:
            self.nums[(r, c)] = new
            return FadeIn(new, scale=0.6)
        return Transform(old, new)

    def outline(self, r, c, color, w=5.5):
        sq = Square(side_length=CELL + 0.02, fill_opacity=0, stroke_color=color, stroke_width=w)
        sq.move_to(cc(r, c)).set_z_index(5)
        return sq

    def rv(self, *rows):
        self.shown.extend(rows)
        return AnimationGroup(*[FadeIn(r, shift=UP * 0.08) for r in rows])

    def clr(self):
        outs = [FadeOut(r) for r in self.shown]
        self.shown = []
        return outs

    def page(self, rows, name, top_y=-1.18, buff=0.22):
        for i, row in enumerate(rows):
            if row.width > MAX_ROW_W:
                print(f"[warn] {name} dòng {i + 1} rộng {row.width:.2f} > {MAX_ROW_W} (co {MAX_ROW_W / row.width:.2f})")
        grp = layout_left_column(rows, top_y=top_y, buff=buff)
        self.assert_layout_safe(grp, "vung3", name)
        return grp

    def board_nums_anims(self, board):
        outs = []
        for r in range(1, 6):
            for c in range(1, 6):
                m = self.num_mob(r, c, str(board[r - 1][c - 1]))
                self.nums[(r, c)] = m
                outs.append(FadeIn(m))
        return outs

    # ------------------------------------------------------------------ #
    def construct(self):
        self.nums, self.shown = {}, []

        # ---------------- Vùng 1 / dải tóm tắt ----------------
        title = make_title("BẢNG ĐÈN LED 5×5", "& HÀM ĐỘ CAO")
        strip = make_strip_summary([
            M_(r"5\times5"), T("|"), T("3 màu"), T("|"), T("Cấm"), M_(r"2\times2"), T("toàn thuận"), T("|"),
            M_(r"(4;4)\neq(5;5)", ORANGE), M_(r"\to"), M_(r"P\big((2;2)=(1;1)\big)", PURPLE)])
        self.assert_layout_safe(title, "vung1", "title")

        # ---------------- lưới 5x5 ----------------
        cells = {}
        for r in range(1, 6):
            for c in range(1, 6):
                sq = Square(side_length=CELL).move_to(cc(r, c))
                apply_style(sq, COL[HA[r - 1][c - 1] % 3], 2.6)
                cells[(r, c)] = sq
        grid = VGroup(*cells.values())
        row_labels = VGroup(*[Text(str(r), font=FONT_VI, font_size=28, color=TEXT_SUB, weight=BOLD)
                              .move_to([-2.76, cc(r, 1)[1], 0]) for r in range(1, 6)])
        col_labels = VGroup(*[Text(str(c), font=FONT_VI, font_size=28, color=TEXT_SUB, weight=BOLD)
                              .move_to([cc(1, c)[0], 4.56, 0]) for c in range(1, 6)])
        diag_pairs = [(r, c) for r in range(1, 5) for c in range(1, 5)]

        # ---------------- vòng tròn 3 màu ----------------
        node_ang = {0: 90, 1: -30, 2: 210}
        node_lbl = {0: "Đ", 1: "V", 2: "X"}
        nodes, node_txt = {}, {}
        for k in range(3):
            p = pol(CYCLE_CENTER, 0.62, node_ang[k])
            nodes[k] = Circle(radius=0.24, fill_color=COL[k][0], fill_opacity=0.95,
                              stroke_color=COL[k][2], stroke_width=3).move_to(p)
            node_txt[k] = Text(node_lbl[k], font=FONT_VI, font_size=22, color=INK, weight=BOLD).move_to(p)
        cyc_nodes = VGroup(*[VGroup(nodes[k], node_txt[k]) for k in range(3)])
        outer = VGroup(*[Arc(radius=0.95, start_angle=np.deg2rad(a0), angle=np.deg2rad(-90), arc_center=CYCLE_CENTER,
                             color=BLUE, stroke_width=4.5).add_tip(tip_length=0.17, tip_width=0.17)
                         for a0 in (75, -45, 195)])
        inner = VGroup(*[Arc(radius=0.30, start_angle=np.deg2rad(a0), angle=np.deg2rad(90), arc_center=CYCLE_CENTER,
                             color=ORANGE, stroke_width=2.4).add_tip(tip_length=0.1, tip_width=0.1)
                         for a0 in (105, 225, 345)])
        digit_pos = {0: pol(CYCLE_CENTER, 0.62, 90) + [0, 0.46, 0], 1: pol(CYCLE_CENTER, 0.62, -30) + [0.46, 0, 0],
                     2: pol(CYCLE_CENTER, 0.62, 210) + [-0.46, 0, 0]}
        digits = VGroup(*[MathTex(r"\mathbf{%d}" % k, font_size=34, color=COL[k][2]).move_to(digit_pos[k])
                          for k in range(3)])
        lab_plus = MathTex(r"+1", font_size=30, color=BLUE).move_to([1.72, 4.02, 0])
        lab_minus = MathTex(r"-1", font_size=24, color=ORANGE).move_to(CYCLE_CENTER)

        # ---------------- khối 2x2 phóng to ----------------
        def inset_cells():
            g = VGroup()
            for i in range(2):
                for j in range(2):
                    s = Square(side_length=IS).move_to(icc(i, j))
                    apply_style(s, ST["num"], 2.2)
                    g.add(s)
            return g

        def iarrow(a, b, color=BLUE):
            pa, pb = icc(*a), icc(*b)
            d = (pb - pa) / np.linalg.norm(pb - pa)
            return arr(pa + 0.11 * d, pb - 0.11 * d, color, 4.2, 0.13)

        inset1 = inset_cells()
        inset_arrows = VGroup(iarrow((0, 0), (0, 1)), iarrow((1, 0), (1, 1)),
                              iarrow((0, 0), (1, 0)), iarrow((0, 1), (1, 1)))
        inset_x = cross(INSET_CENTER, IS + 0.08)
        pm = [MathTex(r"\pm1", font_size=22, color=TEXT_SUB) for _ in range(4)]
        pm[0].move_to(INSET_CENTER + [0, IS + 0.19, 0])
        pm[1].move_to(INSET_CENTER + [0, -IS - 0.19, 0])
        pm[2].move_to(INSET_CENTER + [-IS - 0.26, 0, 0])
        pm[3].move_to(INSET_CENTER + [IS + 0.26, 0, 0])
        pm_group = VGroup(*pm)
        loop_path = VMobject(stroke_color=PURPLE, stroke_width=2.0, stroke_opacity=0.7)
        loop_path.set_points_as_corners([icc(0, 0), icc(0, 1), icc(1, 1), icc(1, 0), icc(0, 0)])
        loop_dot = Dot(icc(0, 0), radius=0.1, color=AMBER).set_z_index(6)
        s_zero = MathTex(r"S=0", font_size=34, color=TEAL).move_to(INSET_CENTER + [0, -1.08, 0])

        # ---------------- trang Vùng 3 ----------------
        # Hồi 2a
        A1 = RW(T("Bảng"), M_(r"5\times5"), T("gồm 25 ô (hàng 1–5, cột 1–5)."))
        A2 = RW(T("Mỗi ô sáng 1 trong 3 màu:"), T("Đỏ,", RED_S), T("Vàng,", YEL_S), T("Xanh", BLU_S))
        A2b = RW(T("(hai ô kề nhau luôn khác màu)", TEXT_SUB))
        A3 = RW(T("Thuận:", BLUE), T("Đỏ", RED_S), M_(r"\to"), T("Vàng", YEL_S), M_(r"\to"),
                T("Xanh", BLU_S), M_(r"\to"), T("Đỏ", RED_S))
        A4 = RW(T("Ngược:", ORANGE), T("Đỏ", RED_S), M_(r"\to"), T("Xanh", BLU_S), M_(r"\to"),
                T("Vàng", YEL_S), M_(r"\to"), T("Đỏ", RED_S))
        pageA = self.page([A1, A2, A2b, A3, A4], "trangA")
        # Hồi 2b
        B1 = RW(T("1) Hàng 1, hàng 5: cả 4 bước đều ngược."))
        B2 = RW(T("Cột 1: 2 bước ngược, rồi 2 bước thuận."))
        B2b = RW(T("Cột 5: 2 bước thuận, rồi 2 bước ngược."))
        B3 = RW(T("2) Không có khối"), M_(r"2\times2"), T("nào mà cả 4 bước"))
        B3b = RW(T("(phải, xuống) đều là chuyển màu thuận."))
        pageB = self.page([B1, B2, B2b, B3, B3b], "trangB")
        # Hồi 3 (2 trang)
        C0 = LABEL(T("Chiến lược: Số hóa thành hàm độ cao", TEAL), M_("H", TEAL))
        C1 = RW(T("Đỏ", RED_S), M_(r"\equiv 0,"), T("Vàng", YEL_S), M_(r"\equiv 1,"), T("Xanh", BLU_S),
                M_(r"\equiv 2\ (\mathrm{mod}\ 3)"))
        C2 = RW(T("Bước thuận:"), M_(r"+1,", BLUE), T("bước ngược:"), M_(r"-1.", ORANGE))
        pageC = self.page([C0, C1, C2], "trangC")
        C3 = RW(T("Tổng 4 bước"), M_(r"\pm1:"), M_(r"S\in\{-4,-2,0,2,4\}"))
        C3b = RW(T("và"), M_(r"S\equiv0\ (\mathrm{mod}\ 3)\Rightarrow S=0."))
        C4 = RW(T("Đặt"), M_(r"H(1;1)=0\Rightarrow"), T("mỗi bảng"), M_("H"), T("duy nhất,"))
        C4b = RW(T("ứng với 3 cách tô màu."))
        pageC2 = self.page([C3, C3b, C4, C4b], "trangC2")
        # Bước 1 (2 trang)
        D0 = LABEL(T("Bước 1: Điền viền ngoài & Dịch điều kiện", TEAL), M_(r"2\times2", TEAL))
        D1 = RW(T("Từ"), M_(r"H(1;1)=0"), T(", điền viền ngoài theo bước"), M_(r"\pm1."))
        D2 = RW(T("Hai nhánh biên khớp"), M_(r"H(5;5)=-4."))
        pageD = self.page([D0, D1, D2], "trangD")
        D3 = RW(M_(r"H(i{+}1;j{+}1)-H(i;j)\in\{-2,0,+2\};"))
        D3b = RW(T("bằng"), M_(r"+2"), M_(r"\Leftrightarrow"), T("cả 4 bước đều"), M_(r"+1."))
        D4 = RW(T("Cấm"), M_(r"2\times2"), M_(r"\Leftrightarrow"), M_(r"H(i{+}1;j{+}1)\le H(i;j)"))
        D4b = RW(T("(dọc đường chéo, giá trị không tăng)", TEXT_SUB))
        pageD2 = self.page([D3, D3b, D4, D4b], "trangD2")
        # Bước 2
        E0 = LABEL(T("Bước 2: Khóa ô cố định & Dịch hai biến cố", TEAL))
        E1 = RW(M_(r"-2\ge H(2;4)\ge-2\Rightarrow H(2;4)=H(4;2)=-2."))
        E2 = RW(T("Chéo chính"), M_(r"(a,e,k);"), T("chéo phụ"), M_(r"(b,f),\ (d,h)."))
        E3 = RW(T("Kề"), M_(r"-2:"), M_(r"b,f,d,h\in\{-1;-3\};\ b\ge f,\ d\ge h."))
        E4 = RW(M_(r"k\in\{-2;-4\};"), T("(4;4) khác (5;5)"), M_(r"\Leftrightarrow k=-2."))
        E5 = RW(M_(r"a\in\{0;-2\};"), T("(2;2) cùng màu (1;1)"), M_(r"\Leftrightarrow a=0."))
        pageE = self.page([E0, E1, E2, E3, E4, E5], "trangE")
        # Bước 3a
        F0 = LABEL(T("Bước 3a: Xét hai trường hợp có", TEAL), M_(r"a=0", TEAL))
        F1 = RW(M_(r"a\ge e\ge-2"), T("(e chẵn)"), M_(r"\Rightarrow"), T("chỉ 3 bộ"), M_(r"(a,e,k)."))
        F2 = RW(M_(r"\mathrm{TH1}:\ (0,0,-2)\Rightarrow\ b=d=f=h=-1"), T("(1 bảng)."))
        F3 = RW(M_(r"\mathrm{TH2}:\ (0,-2,-2)\Rightarrow\ b=-1,\ d=-1."))
        F4 = RW(T("Chọn độc lập"), M_(r"f,h\in\{-1;-3\}\Rightarrow 2\times2=4"), T("bảng."))
        pageF = self.page([F0, F1, F2, F3, F4], "trangF")
        # Bước 3b
        G0 = LABEL(T("Bước 3b: Xét trường hợp", TEAL), M_(r"a=-2", TEAL))
        G1 = RW(M_(r"\mathrm{TH3}:\ (a,e,k)=(-2,-2,-2)."))
        G2 = RW(T("Mọi ô chéo chính bằng"), M_(r"-2\Rightarrow"), T("tự thỏa điều kiện kề."))
        G3 = RW(T("Mỗi cặp"), M_(r"(b,f),\ (d,h)"), T("không tăng có 3 cách."))
        G4 = RW(T("Chọn độc lập"), M_(r"\Rightarrow 3\times3=9"), T("bảng."))
        pageG = self.page([G0, G1, G2, G3, G4], "trangG")
        # Bước 4
        H0 = LABEL(T("Bước 4: Tính xác suất có điều kiện", TEAL))
        H1 = RW(T("Tổng:"), M_(r"1+4+9=14"), T("bảng thỏa"), M_(r"(4;4)\neq(5;5)."))
        H2 = RW(T("Thỏa thêm"), M_(r"(2;2)=(1;1):"), M_(r"1+4=5"), T("bảng."))
        H3 = RW(T("Mỗi bảng"), M_("H"), T("ứng 3 cách tô"), M_(r"\Rightarrow"), T("hệ số 3 triệt tiêu."))
        eq = align_equation_chain([r"P=\frac{3\times5}{3\times14}",
                                   r"=\frac{5}{14}\approx0{,}3571\approx0{,}36"], math_size=34)
        top = layout_left_column([H0, H1, H2, H3], top_y=-1.18, buff=0.22)
        eq.shift([0, (top.get_bottom()[1] - 0.34) - eq.get_top()[1], 0])
        pageH = VGroup(top, eq)
        for i, rr in enumerate([H0, H1, H2, H3]):
            if rr.width > MAX_ROW_W - 0.01:
                print(f"[warn] trangH dòng {i + 1} rộng {rr.width:.2f}")
        self.assert_layout_safe(pageH, "vung3", "trangH")
        # Tổng kết
        S1 = RW(T("1. Số hóa 3 màu thành hàm độ cao"), M_("H"))
        S1b = RW(T("(+1 thuận, -1 ngược).", TEXT_SUB))
        S2 = RW(T("2. Đổi điều kiện cấm"), M_(r"2\times2"), T("thành"), M_("H"))
        S2b = RW(T("không tăng theo đường chéo.", TEXT_SUB))
        S3 = RW(T("3. Khóa hai ô phụ, chia 3 trường hợp"))
        S3b = RW(T("chéo chính rồi tính"), M_("P."))
        cursor = -1.3
        for grp in ([S1, S1b], [S2, S2b], [S3, S3b]):
            g = layout_left_column(grp, top_y=cursor, buff=0.1)
            cursor = g.get_bottom()[1] - 0.42
        pageS = VGroup(S1, S1b, S2, S2b, S3, S3b)
        self.assert_layout_safe(pageS, "vung3", "trangTongKet")

        # =============== HỒI 1 ===============
        step1 = AnimationGroup(FadeIn(title), LaggedStart(*[FadeIn(cells[k], scale=0.7) for k in cells], lag_ratio=0.04))
        step2 = AnimationGroup(*[sty(cells[(r, c)], COL[(HB[r - 1][c - 1] + 1) % 3], 2.6)
                                 for r in range(1, 6) for c in range(1, 6)])
        num_fades = self.board_nums_anims(HB)
        step3 = AnimationGroup(*[sty(cells[k], ST["num"], 2.2) for k in cells], *num_fades)
        self.speak("s01", Succession(step1, step2, step3), pause=PAUSE_N, max_anim=4.8)

        q_box = make_box(RW(T("Biến 3 màu thành hàm số nguyên"), M_("H", TEAL), size=27), border_color=TEAL)
        q_box.move_to([0, -2.9, 0])
        lead4 = RW(T("Tổ hợp — Xác suất có điều kiện", TEXT_SUB), size=26).move_to([0, -7.05, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        self.assert_layout_safe(lead4, "vung4", "lead4")
        self.speak("s02", FadeIn(q_box, scale=0.95), FadeIn(lead4), pause=PAUSE_S)
        self.mark_qa("hoi1_hook")

        # =============== HỒI 2a ===============
        reset = [FadeOut(m) for m in self.nums.values()]
        self.nums = {}
        self.speak("s03", FadeOut(q_box), FadeOut(lead4), *reset,
                   *[sty(cells[k], ST["blank"], 2.2) for k in cells],
                   FadeIn(row_labels), FadeIn(col_labels), self.rv(A1), pause=PAUSE_N)

        patch = {(1, 1): 0, (1, 2): 1, (1, 3): 2, (2, 1): 1, (2, 2): 0}
        paint = AnimationGroup(*[sty(cells[k], COL[v], 2.6) for k, v in patch.items()])
        self.speak("s04", Succession(paint, AnimationGroup(pulse(cells[(1, 1)]), pulse(cells[(1, 2)]))),
                   self.rv(A2, A2b), pause=PAUSE_N, max_anim=2.6)

        cyc_anim = Succession(FadeIn(cyc_nodes, lag_ratio=0.3), LaggedStart(*[Create(a) for a in outer], lag_ratio=0.5),
                              LaggedStart(*[Create(a) for a in inner], lag_ratio=0.5))
        self.speak("s05", cyc_anim, self.rv(A3, A4), pause=PAUSE_S, max_anim=3.2)
        self.assert_layout_safe(pageA, "vung3", "trangA_end")
        self.mark_qa("hoi2a_quyuoc")

        # =============== HỒI 2b ===============
        row1 = VGroup(*[edge_arrow((1, c), (1, c + 1), ORANGE) for c in range(1, 5)])
        row5 = VGroup(*[edge_arrow((5, c), (5, c + 1), ORANGE) for c in range(1, 5)])
        col1 = VGroup(*[edge_arrow((r, 1), (r + 1, 1), ORANGE if r <= 2 else BLUE) for r in range(1, 5)])
        col5 = VGroup(*[edge_arrow((r, 5), (r + 1, 5), BLUE if r <= 2 else ORANGE) for r in range(1, 5)])
        self.speak("s06", *self.clr(), *[sty(cells[k], ST["blank"], 2.2) for k in cells],
                   Succession(LaggedStart(*[GrowArrow(a) for a in row1], lag_ratio=0.25),
                              LaggedStart(*[GrowArrow(a) for a in row5], lag_ratio=0.25)),
                   self.rv(B1), pause=PAUSE_N, max_anim=3.0)
        self.speak("s07", LaggedStart(*[GrowArrow(a) for a in col1], lag_ratio=0.2),
                   LaggedStart(*[GrowArrow(a) for a in col5], lag_ratio=0.2), self.rv(B2, B2b),
                   pause=PAUSE_N, max_anim=2.6)
        self.mark_qa("hoi2b_mui_ten")
        self.speak("s08", Succession(FadeIn(inset1), LaggedStart(*[GrowArrow(a) for a in inset_arrows], lag_ratio=0.2),
                                     Create(inset_x)),
                   self.rv(B3, B3b), pause=PAUSE_N, max_anim=3.0)

        ol_a = VGroup(self.outline(4, 4, ORANGE), self.outline(5, 5, ORANGE),
                      self.outline(2, 2, PURPLE), self.outline(1, 1, PURPLE))
        q2 = make_box(VGroup(
            RW(T("Biết"), M_(r"(4;4)\neq(5;5),", ORANGE), T("tính"), M_(r"P\big((2;2)=(1;1)\big)", PURPLE), size=27),
            RW(T("(làm tròn đến hàng phần trăm)", TEXT_SUB), size=24)).arrange(DOWN, buff=0.16), border_color=TEAL)
        q2.move_to([0, -3.3, 0])
        self.assert_layout_safe(q2, "vung3", "q2")
        self.speak("s09", *self.clr(), FadeOut(row1), FadeOut(row5), FadeOut(col1), FadeOut(col5),
                   FadeIn(ol_a, lag_ratio=0.2), FadeIn(q2, scale=0.95), pause=PAUSE_S, max_anim=2.0)
        self.shown.append(q2)
        self.mark_qa("hoi2b_dekien")

        # =============== HỒI 3 ===============
        self.speak("s10", *self.clr(), FadeOut(ol_a), FadeIn(strip), FadeIn(digits), self.rv(C0, C1),
                   pause=PAUSE_N)
        self.speak("s11", Succession(
            AnimationGroup(FadeOut(inset_x), FadeIn(lab_plus), FadeIn(lab_minus), FadeIn(pm_group),
                           FadeIn(loop_path), FadeIn(loop_dot)),
            MoveAlongPath(loop_dot, loop_path, rate_func=linear, run_time=2.0)),
            self.rv(C2), pause=PAUSE_N, max_anim=3.4)
        self.mark_qa("hoi3_vong_kin")
        self.speak("s12", FadeOut(loop_dot), FadeOut(loop_path), FadeIn(s_zero), *self.clr(), self.rv(C3, C3b), pause=PAUSE_N)
        m11 = self.num_mob(1, 1, "0")
        self.nums[(1, 1)] = m11
        self.speak("s13", Succession(AnimationGroup(sty(cells[(1, 1)], ST["amber"], 2.6), FadeIn(m11, scale=0.6)),
                                     pulse(cells[(1, 1)])),
                   self.rv(C4, C4b), pause=PAUSE_S, max_anim=1.6)
        self.assert_layout_safe(pageC2, "vung3", "trangC2_end")
        self.mark_qa("hoi3_chienluoc")

        # =============== HỒI 4 - BƯỚC 1 ===============
        border = ([(1, c) for c in range(2, 6)] + [(r, 1) for r in range(2, 6)] +
                  [(5, c) for c in range(2, 6)] + [(r, 5) for r in range(2, 5)])
        for (r, c) in border:
            m = self.num_mob(r, c, str(HA[r - 1][c - 1]))
            self.nums[(r, c)] = m
        fill_border = AnimationGroup(*[sty(cells[k], ST["num"], 2.2) for k in border],
                                     *[FadeIn(self.nums[k], scale=0.6) for k in border], lag_ratio=0.06)
        self.speak("s14", *self.clr(), FadeOut(s_zero), FadeOut(pm_group), FadeOut(inset_arrows),
                   FadeOut(inset1), fill_border, self.rv(D0, D1), pause=PAUSE_N, max_anim=3.2)
        p1 = poly([cc(1, 1), cc(1, 5), cc(5, 5)], TEAL)
        p2 = poly([cc(1, 1), cc(5, 1), cc(5, 5)], ORANGE)
        self.speak("s15", Succession(AnimationGroup(flash_edge(p1), flash_edge(p2)),
                                     pulse(cells[(5, 5)]), pulse(self.nums[(5, 5)])),
                   self.rv(D2), pause=PAUSE_N, max_anim=2.4)

        # s16: khối 2x2 với h, h+1, h+1, h+2
        inset2 = inset_cells()
        lets = VGroup(*[MathTex(t, font_size=20, color=INK).move_to(icc(i, j)).set_z_index(2) for (i, j), t in
                        [((0, 0), "h"), ((0, 1), "h+1"), ((1, 0), "h+1"), ((1, 1), "h+2")]])
        plus2 = MathTex(r"+2", font_size=30, color=RED_S).move_to(INSET_CENTER + [0.86, -0.7, 0])
        x2 = Line(plus2.get_center() + [-0.24, -0.17, 0], plus2.get_center() + [0.24, 0.17, 0], color=RED_S, stroke_width=4)
        self.speak("s16", Succession(AnimationGroup(FadeIn(inset2), FadeIn(lets)),
                                     AnimationGroup(sty(inset2[0], ("#FEE2E2", 1.0, RED_S), 2.6),
                                                    sty(inset2[3], ("#FEE2E2", 1.0, RED_S), 2.6), FadeIn(plus2)),
                                     Create(x2)),
                   *self.clr(), self.rv(D3, D3b), pause=PAUSE_N, max_anim=3.4)
        self.mark_qa("hoi4_khoi_2x2")
        diag_arrows = VGroup(*[Arrow(cc(r, c), cc(r + 1, c + 1), buff=0.3, color=TEAL, stroke_width=3.2,
                                     tip_length=0.12, max_tip_length_to_length_ratio=0.6)
                               for (r, c) in diag_pairs]).set_z_index(4)
        self.speak("s17", LaggedStart(*[GrowArrow(a) for a in diag_arrows], lag_ratio=0.06),
                   self.rv(D4, D4b), pause=PAUSE_S, max_anim=2.8)
        self.assert_layout_safe(pageD2, "vung3", "trangD2_end")
        self.mark_qa("hoi4_buoc1")

        # =============== HỒI 4 - BƯỚC 2 ===============
        amber_cells = [(1, 3), (2, 4), (3, 5), (3, 1), (4, 2), (5, 3)]
        m24 = self.put(2, 4, "-2", "#B45309")
        m42 = self.put(4, 2, "-2", "#B45309")
        self.speak("s18", *self.clr(), FadeOut(diag_arrows), FadeOut(inset2), FadeOut(lets),
                   FadeOut(plus2), FadeOut(x2),
                   Succession(AnimationGroup(*[sty(cells[k], ST["amber"], 2.6) for k in amber_cells], m24, m42),
                              AnimationGroup(pulse(cells[(2, 4)]), pulse(cells[(4, 2)]))),
                   self.rv(E0, E1), pause=PAUSE_N, max_anim=3.2)
        letters = {(2, 2): ("a", PURPLE), (3, 3): ("e", PURPLE), (4, 4): ("k", PURPLE),
                   (2, 3): ("b", BLUE), (3, 4): ("f", BLUE), (3, 2): ("d", BLUE), (4, 3): ("h", BLUE)}
        lanims = [self.put(r, c, t, col, 40, True) for (r, c), (t, col) in letters.items()]
        self.speak("s19", AnimationGroup(*[sty(cells[k], ST["num"], 2.2) for k in letters]),
                   LaggedStart(*lanims, lag_ratio=0.12), self.rv(E2), pause=PAUSE_N, max_anim=2.6)
        neighbors = VGroup(*[cells[k].copy() for k in [(1, 3), (2, 4), (3, 5), (3, 1), (4, 2), (5, 3)]])
        self.speak("s20", flash_edge(neighbors, AMBER), AnimationGroup(*[pulse(self.nums[k]) for k in
                                                                       [(2, 3), (3, 4), (3, 2), (4, 3)]]),
                   self.rv(E3), pause=PAUSE_N, max_anim=2.0)
        self.mark_qa("hoi4_nhay_sang")
        k_to = Transform(self.nums[(4, 4)], self.num_mob(4, 4, "-2", PURPLE))
        self.speak("s21", pulse(cells[(4, 4)]), pulse(cells[(5, 5)]), k_to, self.rv(E4), pause=PAUSE_N, max_anim=1.6)
        self.speak("s22", pulse(cells[(2, 2)]), pulse(cells[(1, 1)]), self.rv(E5), pause=PAUSE_S, max_anim=1.4)
        self.assert_layout_safe(pageE, "vung3", "trangE_end")
        self.mark_qa("hoi4_buoc2")

        # =============== HỒI 4 - BƯỚC 3a ===============
        ol_main = VGroup(*[self.outline(r, r, PURPLE, 6) for r in (2, 3, 4)])
        cnt_labels, cnt_vals = [], []
        for i, name in enumerate(("TH1", "TH2", "TH3")):
            y = INSET_CENTER[1] + 0.5 - i * 0.46
            lb = MathTex(r"\mathrm{%s}:" % name, font_size=30, color=TEAL).move_to([1.85, y, 0], aligned_edge=LEFT)
            vl = MathTex(r"?", font_size=30, color=TEXT_SUB).move_to([2.72, y, 0], aligned_edge=LEFT)
            cnt_labels.append(lb)
            cnt_vals.append(vl)
        counter = VGroup(*cnt_labels, *cnt_vals)

        def cv(i, tex, color=INK):
            return MathTex(tex, font_size=30, color=color).move_to([2.72, cnt_vals[i].get_center()[1], 0],
                                                                  aligned_edge=LEFT)

        self.speak("s23", *self.clr(), FadeIn(ol_main), FadeIn(counter), self.rv(F0, F1), pause=PAUSE_N, max_anim=1.6)
        # TH1: a=0,e=0,k=-2, b=d=f=h=-1
        th1 = [self.put(2, 2, "0", PURPLE), self.put(3, 3, "0", PURPLE)]
        forced = [(2, 3), (3, 4), (3, 2), (4, 3)]
        th1 += [self.put(r, c, "-1", BLUE) for (r, c) in forced]
        th1 += [sty(cells[k], ST["teal"], 2.6) for k in forced]
        th1.append(Transform(cnt_vals[0], cv(0, "1", TEAL)))
        self.speak("s24", AnimationGroup(*th1), self.rv(F2), pause=PAUSE_N, max_anim=2.2)
        # TH2: e=-2; b,d giữ -1; f,h trả về chữ
        th2 = [self.put(3, 3, "-2", PURPLE),
               self.put(3, 4, "f", BLUE, 40, True), self.put(4, 3, "h", BLUE, 40, True),
               sty(cells[(3, 4)], ST["num"], 2.2), sty(cells[(4, 3)], ST["num"], 2.2)]
        self.speak("s25", AnimationGroup(*th2), self.rv(F3), pause=PAUSE_N, max_anim=1.8)
        fh = [(-1, -1), (-1, -3), (-3, -1), (-3, -3)]
        seq = []
        for i, (fv, hv) in enumerate(fh):
            seq.append(AnimationGroup(self.put(3, 4, str(fv), BLUE), self.put(4, 3, str(hv), BLUE),
                                      Transform(cnt_vals[1], cv(1, str(i + 1), TEAL))))
        seq.append(Transform(cnt_vals[1], cv(1, r"2\times2=4", TEAL)))
        self.speak("s26", Succession(*seq), self.rv(F4), pause=PAUSE_S, max_anim=3.4)
        self.assert_layout_safe(pageF, "vung3", "trangF_end")
        self.mark_qa("hoi4_buoc3a")

        # =============== HỒI 4 - BƯỚC 3b ===============
        th3a = [sty(cells[(r, r)], ST["purple"], 2.6) for r in (2, 3, 4)]
        th3a += [self.put(2, 2, "-2", PURPLE), self.put(3, 3, "-2", PURPLE)]
        th3a += [sty(cells[k], ST["num"], 2.2) for k in forced]
        th3a += [self.put(2, 3, "b", BLUE, 40, True), self.put(3, 2, "d", BLUE, 40, True),
                 self.put(3, 4, "f", BLUE, 40, True), self.put(4, 3, "h", BLUE, 40, True)]
        self.speak("s27", *self.clr(), AnimationGroup(*th3a), FadeOut(ol_main), self.rv(G0, G1, G2),
                   pause=PAUSE_N, max_anim=2.0)
        pairs = [(-1, -1), (-1, -3), (-3, -3)]
        seq = []
        for i, (bv, fv) in enumerate(pairs):
            seq.append(AnimationGroup(self.put(2, 3, str(bv), BLUE), self.put(3, 4, str(fv), BLUE),
                                      self.put(3, 2, str(bv), BLUE), self.put(4, 3, str(fv), BLUE),
                                      Transform(cnt_vals[2], cv(2, str(i + 1), TEAL))))
        self.speak("s28", Succession(*seq), self.rv(G3), pause=PAUSE_N, max_anim=3.0)
        self.speak("s29", Transform(cnt_vals[2], cv(2, r"3\times3=9", TEAL)), pulse(cnt_labels[2]),
                   self.rv(G4), pause=PAUSE_S, max_anim=1.2)
        self.assert_layout_safe(pageG, "vung3", "trangG_end")
        self.mark_qa("hoi4_buoc3b")

        # =============== HỒI 4 - BƯỚC 4 ===============
        bw = 0.145
        x0 = INSET_CENTER[0] - 14 * bw / 2
        bar = VGroup(*[Rectangle(width=bw, height=0.34, stroke_color="#FFFFFF", stroke_width=1.2,
                                 fill_color=(TEAL if i < 5 else "#C4B5FD"), fill_opacity=0.95)
                       .move_to([x0 + bw * (i + 0.5), INSET_CENTER[1] + 0.45, 0]) for i in range(14)])
        bl1 = MathTex(r"a=0:\ 5", font_size=22, color=TEAL).move_to([x0, INSET_CENTER[1] + 0.02, 0], aligned_edge=LEFT)
        bl2 = MathTex(r"a=-2:\ 9", font_size=22, color="#7C3AED").move_to([x0 + 14 * bw, INSET_CENTER[1] - 0.30, 0],
                                                                         aligned_edge=RIGHT)
        bl_total = MathTex(r"\dfrac{5}{14}", font_size=30, color=INK).move_to([INSET_CENTER[0], INSET_CENTER[1] - 0.82, 0])
        bar_group = VGroup(bar, bl1, bl2, bl_total)
        self.assert_layout_safe(bar_group, "vung2", "thanh_ti_le")
        self.speak("s30", *self.clr(), FadeOut(counter),
                   Succession(LaggedStart(*[FadeIn(b, scale=0.5) for b in bar], lag_ratio=0.05),
                              AnimationGroup(FadeIn(bl1), FadeIn(bl2), FadeIn(bl_total))),
                   self.rv(H0, H1, H2), pause=PAUSE_N, max_anim=2.8)
        # s31: bảng màu hoàn chỉnh + số nhỏ ở góc ô
        corner = VGroup(*[MathTex(r"\mathbf{%d}" % HA[r - 1][c - 1], font_size=24, color=COL[HA[r - 1][c - 1] % 3][2])
                          .move_to(cc(r, c) + [0.2, -0.22, 0]).set_z_index(2) for r in range(1, 6) for c in range(1, 6)])
        to_color = [sty(cells[(r, c)], COL[HA[r - 1][c - 1] % 3], 2.6) for r in range(1, 6) for c in range(1, 6)]
        old_nums = [FadeOut(m) for m in self.nums.values()]
        self.nums = {}
        self.speak("s31", *to_color, *old_nums, FadeIn(corner), self.rv(H3), pause=PAUSE_N, max_anim=2.2)
        self.shown.append(eq)
        self.speak("s32", FadeIn(eq, shift=UP * 0.08), pause=PAUSE_S, max_anim=1.4)
        self.assert_layout_safe(pageH, "vung3", "trangH_end")
        self.mark_qa("hoi4_buoc4")

        # =============== HỒI 5 ===============
        self.speak("s33", *self.clr(), FadeOut(strip), self.rv(S1, S1b, S2, S2b), pause=PAUSE_N, max_anim=1.6)
        self.speak("s34", self.rv(S3, S3b), pause=PAUSE_S, max_anim=1.2)
        self.assert_layout_safe(pageS, "vung3", "trangTongKet_end")
        self.mark_qa("hoi5_tongket")

        # =============== HỒI 6 ===============
        ans = make_box(RW(T("Đáp án:", TEAL), M_(r"P=\frac{5}{14}\approx0{,}36"), size=32),
                       border_color=ANS_BORDER, fill_color=ANS_BG, fill_opacity=0.96, pad_x=0.5, pad_y=0.3)
        ans.move_to([0, -3.4, 0])
        self.assert_layout_safe(ans, "vung3", "dap_an")
        self.speak("s35", *self.clr(), FadeIn(ans, scale=0.92), pulse(cells[(1, 1)]), pulse(cells[(2, 2)]),
                   pause=PAUSE_S, max_anim=1.4)
        cta1 = RW(T("Theo dõi kênh", INK), T("Ga Toán Học", TEAL), size=27, weight=BOLD)
        cta2 = RW(T("để xem thêm các bài toán hay", TEXT_SUB), size=25)
        cta = VGroup(cta1, cta2).arrange(DOWN, buff=0.16).move_to([0, -7.05, 0])
        self.assert_layout_safe(cta, "vung4", "cta")
        self.speak("s36", FadeIn(cta, shift=UP * 0.1), pause=PAUSE_S, max_anim=1.2)
        self.mark_qa("hoi6_dapan")
