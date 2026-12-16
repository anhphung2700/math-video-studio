from manim import *
from studio_core import *
import numpy as np

SEGMENTS = [
    ("s01", "Một bài toán tổ hợp cực hay về việc xếp mười lăm quả bóng vào ba chiếc hộp mất nhãn."),
    ("s02", "Làm sao đếm thật chuẩn mà không bị trùng hộp giống nhau? Ta cùng phân tích ngay."),
    ("s03", "Đề cho mười lăm quả bóng phân biệt, được đánh số từ một đến mười lăm."),
    ("s04", "Ta bỏ hết bóng vào ba chiếc hộp mất nhãn, nghĩa là ba hộp giống hệt nhau."),
    ("s05", "Mỗi hộp có sáu ngăn đánh số từ một đến sáu từ trên xuống, mỗi ngăn chứa tối đa một bóng."),
    ("s06", "Tổng cộng có mười tám ngăn, nên sau khi xếp hết bóng sẽ còn ba ngăn trống bất kỳ."),
    ("s07", "Đề yêu cầu có đúng một hộp thỏa mãn đồng thời hai điều kiện sau."),
    ("s08", "Hộp đó chứa đủ sáu quả bóng, và số trên bóng tăng dần từ trên xuống dưới."),
    ("s09", "Ta tạm gọi chiếc hộp đặc biệt này là hộp chuẩn."),
    ("s10", "Gọi en-nờ là tổng số cách xếp thỏa mãn, hãy tính en-nờ chia hai mươi triệu một trăm bảy mươi lăm nghìn không trăm sáu mươi tư."),
    ("s11", "Ý tưởng chìa khóa là ta tạo xong hộp chuẩn chứa sáu quả trước tiên."),
    ("s12", "Chín quả còn lại chia vào hai hộp giống nhau, mỗi hộp tối đa sáu quả."),
    ("s13", "Vì vậy chỉ có đúng hai kịch bản số lượng là sáu ba hoặc năm bốn."),
    ("s14", "Điểm cực hay là cả hai cặp đều lệch số bóng, nên hai hộp tự phân biệt mà không bị đếm trùng."),
    ("s15", "Bước một, ta chọn sáu quả bóng trong mười lăm quả để đưa vào hộp chuẩn."),
    ("s16", "Số cách chọn là tổ hợp chập sáu của mười lăm, bằng năm nghìn không trăm linh năm."),
    ("s17", "Với sáu quả bất kỳ đã chọn, chỉ có duy nhất một cách xếp tăng dần từ ngăn một đến ngăn sáu."),
    ("s18", "Xong hộp chuẩn, ta còn lại chín quả bóng cho hai hộp mất nhãn còn lại."),
    ("s19", "Bước hai, xét trường hợp hai hộp còn lại chứa sáu quả và ba quả."),
    ("s20", "Chọn sáu quả trong chín quả cho hộp đầy có tổ hợp chập sáu của chín, bằng tám mươi tư cách."),
    ("s21", "Chú ý bẫy rất dễ sai: hộp sáu quả này tuyệt đối không được xếp tăng dần."),
    ("s22", "Nếu nó tăng dần, ta sẽ có tới hai hộp chuẩn, vi phạm điều kiện đúng một hộp."),
    ("s23", "Vậy số cách xếp hộp sáu quả là sáu giai thừa trừ một, bằng bảy trăm mười chín cách."),
    ("s24", "Còn lại ba quả bóng cho hộp cuối cùng, hộp này chỉ có ba quả nên không thể là hộp chuẩn."),
    ("s25", "Ta xếp tự do ba quả vào sáu ngăn, có chỉnh hợp chập ba của sáu, bằng một trăm hai mươi cách."),
    ("s26", "Nhân lại, trường hợp một có en-nờ một bằng bảy triệu hai trăm bốn mươi bảy nghìn năm trăm hai mươi cách."),
    ("s27", "Bước ba, xét trường hợp hai hộp còn lại chứa năm quả và bốn quả."),
    ("s28", "Chọn năm quả trong chín quả cho hộp năm quả có tổ hợp chập năm của chín, bằng một trăm hai mươi sáu cách."),
    ("s29", "Do cả hai hộp đều ít hơn sáu quả, chắc chắn không thể sinh thêm hộp chuẩn thứ hai."),
    ("s30", "Ta xếp tự do năm quả vào sáu ngăn có bảy trăm hai mươi cách, bốn quả vào sáu ngăn có ba trăm sáu mươi cách."),
    ("s31", "Suy ra trường hợp hai có en-nờ hai bằng ba mươi hai triệu sáu trăm năm mươi chín nghìn hai trăm cách."),
    ("s32", "Bước bốn, cộng hai trường hợp lại, ta có ba mươi chín triệu chín trăm linh sáu nghìn bảy trăm hai mươi cách xếp chín quả còn lại."),
    ("s33", "Nhân với năm nghìn không trăm linh năm cách tạo hộp chuẩn, ra tổng số cách en-nờ."),
    ("s34", "Cuối cùng, lấy en-nờ chia cho hai mươi triệu một trăm bảy mươi lăm nghìn không trăm sáu mươi tư, ta thu được kết quả tròn đẹp bằng chín nghìn chín trăm."),
    ("s35", "Tóm lại ba bước giải gọn: một là chốt hộp chuẩn tăng dần trước."),
    ("s36", "Hai là chia chín quả theo hai cặp lệch số lượng để tránh trùng hộp mất nhãn."),
    ("s37", "Và ba là nhớ trừ đúng một trường hợp tăng dần ở hộp sáu quả thứ hai."),
    ("s38", "Vậy giá trị cần tìm bằng chín nghìn chín trăm. Chúc các bạn học thật tốt và hẹn gặp ở bài toán tiếp theo!"),
]

INK = TEXT_MAIN
BOX_X = [-2.55, 0.0, 2.55]
BOX_Y = 3.15
SLOT_Y = [4.40, 3.90, 3.40, 2.90, 2.40, 1.90]
BALL_Y = 1.05
BALL_X = [np.linspace(-3.85, 3.85, 15)[i] for i in range(15)]
LABEL_Y = 4.95
TINT = {PURPLE: PURPLE_FILL, BLUE: BLUE_FILL, ORANGE: ORANGE_FILL, PINK: PINK_FILL}


def slot_center(box_idx, slot_idx):
    return np.array([BOX_X[box_idx] + 0.14, SLOT_Y[slot_idx], 0.0])


def home(i):
    return np.array([BALL_X[i - 1], BALL_Y, 0.0])


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def R(*parts):
    return make_inline_row(list(parts), text_size=28)


def make_ball(i):
    c = Circle(radius=0.215, stroke_width=2.0, stroke_color=TEXT_MAIN, fill_color=WHITE, fill_opacity=1.0)
    t = Text(str(i), font=BRAND_FONT, font_size=15, weight=BOLD, color=TEXT_MAIN)
    t.move_to(c.get_center())
    g = VGroup(c, t)
    g.move_to(home(i))
    return g


class XepBongVao3HopScene(StudioMathScene):
    def construct(self):
        # ---------------- Dựng Vùng 2 ----------------
        frames, boxgrp, labels = [], [], []
        slot_frames = [[], [], []]
        for b in range(3):
            bx = BOX_X[b]
            fr = RoundedRectangle(width=2.05, height=3.15, corner_radius=0.14, stroke_width=2.6,
                                  stroke_color=TEXT_MAIN, fill_color=WHITE, fill_opacity=0.65)
            fr.move_to(np.array([bx, BOX_Y, 0.0]))
            parts = [fr]
            nums = []
            for k in range(6):
                sf = RoundedRectangle(width=1.42, height=0.38, corner_radius=0.06, stroke_width=1.5,
                                      stroke_color="#CBD5E1", fill_color="#F8FAFC", fill_opacity=0.9)
                sf.move_to(slot_center(b, k))
                slot_frames[b].append(sf)
                nm = Text(str(k + 1), font=BRAND_FONT, font_size=16, color=TEXT_SUB)
                nm.move_to(np.array([bx - 0.78, SLOT_Y[k], 0.0]))
                parts.append(sf)
                nums.append(nm)
            frames.append(fr)
            boxgrp.append(VGroup(*parts, *nums))

        def lab(b, text, color=TEXT_SUB, size=18, maxw=3.2):
            m = Text(text, font=BRAND_FONT, font_size=size, color=color)
            if m.width > maxw:
                m.scale_to_fit_width(maxw)
            m.move_to(np.array([BOX_X[b], LABEL_Y, 0.0]))
            return m

        for b in range(3):
            labels.append(lab(b, "Hộp mất nhãn"))

        def relabel(b, text, color=TEXT_SUB, size=18):
            new = lab(b, text, color, size)
            old = labels[b]
            labels[b] = new
            return FadeTransform(old, new)

        def style_box(b, color, fill=None, op=0.65):
            return frames[b].animate.set_stroke(color, width=3.2).set_fill(fill or WHITE, opacity=op)

        def plain_box(b):
            return frames[b].animate.set_stroke(TEXT_MAIN, width=2.6).set_fill(WHITE, opacity=0.65)

        balls = {i: make_ball(i) for i in range(1, 16)}
        cur = {i: 1.0 for i in balls}
        for bl in balls.values():
            bl.set_z_index(3)
        loc = {i: None for i in balls}

        def mv(i, pos=None, s=None, col=None):
            bl = balls[i]
            bl.generate_target()
            t = bl.target
            if s is not None:
                t.scale(s / cur[i])
                cur[i] = s
            if pos is not None:
                t.move_to(pos)
            if col is not None:
                if col == "w":
                    t[0].set_stroke(TEXT_MAIN, width=2.0).set_fill(WHITE, opacity=1.0)
                else:
                    t[0].set_stroke(col, width=2.6).set_fill(TINT[col], opacity=0.9)
            return MoveToTarget(bl)

        def place(i, b, k, col=None):
            loc[i] = (b, k)
            return mv(i, slot_center(b, k - 1), 0.84, col)

        def back(i, col="w"):
            loc[i] = None
            return mv(i, home(i), 1.0, col)

        def pbox(b):
            return pulse(VGroup(boxgrp[b], *[balls[i] for i in balls if loc[i] and loc[i][0] == b]))

        emp = {}

        def E(b, k):
            if (b, k) not in emp:
                rr = RoundedRectangle(width=1.42, height=0.38, corner_radius=0.06, stroke_width=2.0,
                                      stroke_color=TEXT_SUB)
                d = DashedVMobject(rr, num_dashes=14)
                t = Text("Trống", font=BRAND_FONT, font_size=13, color=TEXT_SUB)
                g = VGroup(d, t)
                g.move_to(slot_center(b, k - 1))
                g.set_z_index(2)
                emp[(b, k)] = g
            return emp[(b, k)]

        def E_group(lst):
            return VGroup(*[E(b, k) for b, k in lst])

        def E_in(lst):
            return [FadeIn(E(b, k)) for b, k in lst]

        def E_out(lst):
            return [FadeOut(E(b, k)) for b, k in lst]

        arrow = Arrow(np.array([-3.82, 4.45, 0.0]), np.array([-3.82, 1.85, 0.0]), buff=0, color=PURPLE,
                      stroke_width=2.2, tip_length=0.2, max_tip_length_to_length_ratio=0.2)
        arrow_lab = Text("Tăng", font=BRAND_FONT, font_size=15, color=PURPLE).rotate(-PI / 2)
        arrow_lab.move_to(np.array([-4.12, 3.15, 0.0]))
        arrow_grp = VGroup(arrow, arrow_lab)

        title = make_title("TỔ HỢP: XẾP BÓNG VÀO HỘP", "15 quả bóng — 3 hộp mất nhãn")
        strip = make_strip_summary([T("15 bóng (1..15)"), T("|"), T("3 hộp giống nhau"), T("|"),
                                    T("6 ngăn/hộp"), T("|"), T("Đúng 1 hộp chuẩn")])

        ball_row = VGroup(*[balls[i] for i in balls])

        def left(rows, top=-1.18, buff=0.28):
            return layout_left_column(rows, top_y=top, buff=buff)

        def fit_box(row, border=TEAL, fill="#FFFFFF", maxw=6.9):
            if row.width > maxw:
                row.scale_to_fit_width(maxw)
            return make_box(row, border_color=border, fill_color=fill)

        # ================= HỒI 1 =================
        self.add(title)
        all_boxes = [VGroup(boxgrp[b], labels[b]) for b in range(3)]
        self.speak("s01",
                   FadeIn(title),
                   LaggedStart(*[FadeIn(g) for g in all_boxes], lag_ratio=0.3),
                   LaggedStart(*[FadeIn(balls[i]) for i in balls], lag_ratio=0.06),
                   pause=0.32, max_anim=2.4)
        q_row = R(T("Tính giá trị"), M_(r"\dfrac{N}{20\,175\,064}", TEAL))
        q_box = fit_box(q_row)
        q_box.move_to([0, -2.6, 0])
        cta1 = R(T("Theo dõi từng bước tư duy nhé", TEAL)).move_to([0, -6.8, 0])
        self.assert_layout_safe(q_box, "vung3", "q_box")
        self.speak("s02", FadeIn(q_box), FadeIn(cta1), pause=0.72)
        self.mark_qa("hoi1_mo_dau")

        # ================= HỒI 2a =================
        a1 = R(T("15 quả bóng phân biệt:"), M_(r"1, 2, \dots, 15"))
        a2 = R(T("3 chiếc hộp mất nhãn (giống hệt nhau)"))
        a3 = R(T("Mỗi hộp có 6 ngăn (1 đến 6), tối đa 1 bóng/ngăn"))
        a4 = R(T("Tổng 18 ngăn"), M_(r"\Rightarrow"), T("còn đúng 3 ngăn trống bất kỳ"))
        g2a = left([a1, a2, a3, a4])
        self.assert_layout_safe(g2a, "vung3", "hoi2a")
        self.speak("s03", FadeOut(q_box), FadeOut(cta1), pulse(ball_row), FadeIn(a1), pause=0.32)
        self.speak("s04", pulse(VGroup(*labels)), FadeIn(a2), pause=0.32)
        scan = [pulse(VGroup(*[slot_frames[b][k] for b in range(3)])) for k in range(6)]
        self.speak("s05", LaggedStart(*scan, lag_ratio=0.35), FadeIn(a3), pause=0.32, max_anim=2.4)
        demo = [(0, [1, 2, 3, 5, 6], [1, 2, 3, 4, 5]),
                (1, [1, 2, 3, 4, 5, 6], [6, 7, 8, 9, 10, 11]),
                (2, [1, 3, 4, 6], [12, 13, 14, 15])]
        moves = []
        for b, slots, bl in demo:
            for k, i in zip(slots, bl):
                moves.append(place(i, b, k))
        empties_demo = [(0, 4), (2, 2), (2, 5)]
        self.speak("s06", LaggedStart(*moves, lag_ratio=0.05), *E_in(empties_demo), FadeIn(a4),
                   pause=0.72, max_anim=2.6)
        self.mark_qa("hoi2a_du_kien_hop_bong")

        # ================= HỒI 2b =================
        c0 = R(T("Điều kiện: Có ĐÚNG 1 hộp thỏa mãn đồng thời:", PURPLE))
        c1 = R(T("• Chứa đủ 6 quả bóng"))
        c2 = R(T("• Số bóng tăng dần từ ngăn 1 xuống ngăn 6"))
        g2b = left([c0, c1, c2])
        self.assert_layout_safe(g2b, "vung3", "hoi2b")
        moves = [back(i) for i in balls]
        self.speak("s07", FadeOut(g2a), *E_out(empties_demo), *moves, FadeIn(c0),
                   pause=0.32, max_anim=1.8)
        std = [2, 5, 7, 10, 12, 15]
        moves = [place(i, 0, k + 1, PURPLE) for k, i in enumerate(std)]
        self.speak("s08", LaggedStart(*moves, lag_ratio=0.12), style_box(0, PURPLE, PURPLE_FILL, PURPLE_FILL_OPACITY),
                   FadeIn(arrow_grp), FadeIn(c1), FadeIn(c2), pause=0.32, max_anim=2.2)
        self.speak("s09", relabel(0, "Hộp chuẩn (6)", PURPLE), pbox(0), pause=0.32)
        n_row = R(T("Gọi"), M_("N"), T("là số cách xếp. Tính"), M_(r"\dfrac{N}{20\,175\,064}", TEAL))
        n_box = fit_box(n_row)
        n_box.move_to([0, -4.5, 0])
        self.assert_layout_safe(n_box, "vung3", "n_box")
        self.speak("s10", FadeIn(n_box), pause=0.72)
        self.mark_qa("hoi2b_dieu_kien_cau_hoi")

        # ================= HỒI 3 =================
        h3 = R(T("Định hướng chiến lược", TEAL))
        d1 = R(T("• Chốt Hộp chuẩn (đủ 6 quả, tăng dần) trước"))
        d2 = R(T("• Chia 9 quả còn lại vào 2 hộp (tối đa 6/hộp)"))
        d3 = R(T("• Chỉ có 2 kịch bản:"), M_(r"(6;\, 3)"), T("hoặc"), M_(r"(5;\, 4)"))
        d4 = R(T("Vì"), M_(r"6 \neq 3", TEAL), T("và"), M_(r"5 \neq 4", TEAL), T("nên 2 hộp tự phân biệt!"))
        g3 = left([h3, d1, d2, d3, d4], buff=0.24)
        self.assert_layout_safe(g3, "vung3", "hoi3")
        self.speak("s11", FadeOut(g2b), FadeOut(n_box), FadeIn(strip), FadeIn(h3), FadeIn(d1), pbox(0),
                   pause=0.32)
        rest = [1, 3, 4, 6, 8, 9, 11, 13, 14]
        self.speak("s12", pulse(VGroup(*[balls[i] for i in rest])), style_box(1, BLUE, BLUE_FILL, BLUE_FILL_OPACITY),
                   style_box(2, ORANGE, ORANGE_FILL, ORANGE_FILL_OPACITY), FadeIn(d2), pause=0.32)

        def badge(n, color, y):
            cc = Circle(radius=0.15, stroke_color=color, stroke_width=2.2, fill_color=WHITE, fill_opacity=1)
            tx = Text(str(n), font=BRAND_FONT, font_size=16, weight=BOLD, color=color)
            tx.move_to(cc.get_center())
            g = VGroup(cc, tx)
            g.move_to([1.275, y, 0])
            return g

        neq = MathTex(r"\neq", color=TEAL).scale(0.6).move_to([1.275, 3.15, 0])
        b_a1, b_a2 = badge(6, BLUE, 3.9), badge(3, ORANGE, 2.4)
        b_b1, b_b2 = badge(5, BLUE, 3.9), badge(4, ORANGE, 2.4)
        # Trạng thái A (6;3)
        mA = []
        for k, i in enumerate(rest[:6]):
            mA.append(place(i, 1, k + 1, BLUE))
        for k, i in enumerate(rest[6:]):
            mA.append(place(i, 2, k + 1, ORANGE))
        stepA = AnimationGroup(LaggedStart(*mA, lag_ratio=0.1), FadeIn(b_a1), FadeIn(b_a2), FadeIn(neq))
        # Trạng thái B (5;4): bóng 9 trượt sang Hộp 2 bằng ValueTracker
        tr = ValueTracker(0.0)
        p1, p2 = slot_center(1, 5), slot_center(2, 3)
        ball9 = balls[9]

        def arc_pos(a):
            return p1 + (p2 - p1) * a + UP * 0.55 * np.sin(np.pi * a)

        def slide_fn(m, a):
            tr.set_value(a)
            m.move_to(arc_pos(a))
            if a > 0.5:
                m[0].set_stroke(ORANGE, width=2.6).set_fill(ORANGE_FILL, opacity=0.9)

        slide_anim = UpdateFromAlphaFunc(ball9, slide_fn, rate_func=smooth)
        loc[9] = (2, 4)
        stepB = AnimationGroup(Transform(b_a1, b_b1), Transform(b_a2, b_b2))
        self.speak("s13", Succession(stepA, slide_anim, stepB), pause=0.32, max_anim=3.4)
        self.speak("s14", pulse(neq), pulse(VGroup(b_a1, b_a2)), FadeIn(d3), FadeIn(d4), pause=0.72)
        self.mark_qa("hoi3_chien_luoc")

        # ================= HỒI 4 - BƯỚC 1 =================
        s1h = R(T("Bước 1: Tạo Hộp chuẩn (đủ 6 quả, tăng dần)", TEAL))
        s1a = R(T("Chọn 6 quả từ 15 quả:"), M_(r"C_{15}^{6} = 5005"), T("cách"))
        s1b = R(T("Xếp tăng dần vào 6 ngăn: duy nhất 1 cách"))
        s1c = R(M_(r"\Rightarrow"), T("Có"), M_(r"C_{15}^{6} = 5005"), T("cách. Còn 9 quả cho 2 hộp kia."))
        g41 = left([s1h, s1a, s1b, s1c])
        self.assert_layout_safe(g41, "vung3", "buoc1")
        moves = []
        for i in balls:
            moves.append(back(i, PURPLE if i in std else "w"))
        self.speak("s15", FadeOut(g3), FadeOut(b_a1), FadeOut(b_a2), FadeOut(neq), *moves, plain_box(1), plain_box(2),
                   relabel(1, "Hộp mất nhãn"), relabel(2, "Hộp mất nhãn"), FadeIn(s1h),
                   pause=0.32, max_anim=2.2)
        self.speak("s16", FadeIn(s1a), pause=0.32)
        moves = [place(i, 0, k + 1, PURPLE) for k, i in enumerate(std)]
        self.speak("s17", LaggedStart(*moves, lag_ratio=0.15), FadeIn(s1b), pause=0.32, max_anim=2.2)
        self.speak("s18", FadeIn(s1c), pbox(0), pause=0.72)
        self.mark_qa("hoi4_buoc1_hop_chuan")

        # ================= HỒI 4 - BƯỚC 2a =================
        s2h = R(T("Bước 2: Trường hợp 1 — Hai hộp (6 quả, 3 quả)", TEAL))
        s2a = R(T("Chọn 6 quả cho hộp đầy:"), M_(r"C_{9}^{6} = 84"), T("cách"))
        s2b = R(T("Chốt bẫy: Hộp 6 quả KHÔNG được xếp tăng dần", PINK))
        s2c = R(T("Vì khi đó có 2 hộp chuẩn (trái giả thiết)"))
        s2d = R(T("Xếp hộp 6 quả:"), M_(r"6! - 1 = 719"), T("cách"))
        g42 = left([s2h, s2a, s2b, s2c, s2d], buff=0.24)
        self.assert_layout_safe(g42, "vung3", "buoc2a")
        self.speak("s19", FadeOut(g41),
                   style_box(1, BLUE, BLUE_FILL, BLUE_FILL_OPACITY), style_box(2, ORANGE, ORANGE_FILL, ORANGE_FILL_OPACITY),
                   relabel(1, "Hộp 6 quả", BLUE), relabel(2, "Hộp 3 quả", ORANGE), FadeIn(s2h), pause=0.32)
        full6 = [1, 3, 4, 8, 11, 14]
        moves = [place(i, 1, k + 1, BLUE) for k, i in enumerate(full6)]
        self.speak("s20", LaggedStart(*moves, lag_ratio=0.12), FadeIn(s2a), pause=0.32, max_anim=2.2)
        self.speak("s21", flash_edge(frames[0], PINK), style_box(1, PINK, PINK_FILL, PINK_FILL_OPACITY),
                   relabel(1, "Tăng dần -> 2 hộp chuẩn (Loại!)", PINK, 16), FadeIn(s2b), pause=0.32)
        self.speak("s22", pbox(0), pbox(1), FadeIn(s2c), pause=0.32)
        pa, pb = slot_center(1, 0), slot_center(1, 1)
        swap = AnimationGroup(
            MoveAlongPath(balls[1], ArcBetweenPoints(pa, pb, angle=PI / 2)),
            MoveAlongPath(balls[3], ArcBetweenPoints(pb, pa, angle=PI / 2)),
            style_box(1, BLUE, BLUE_FILL, BLUE_FILL_OPACITY),
            relabel(1, "Không tăng dần (Hợp lệ)", TEAL, 16),
        )
        self.speak("s23", Succession(swap, pbox(1)), FadeIn(s2d), pause=0.72, max_anim=2.2)
        self.mark_qa("hoi4_buoc2a_th1_bay")

        # ================= HỒI 4 - BƯỚC 2b =================
        s3h = R(T("Bước 2 (tiếp): Hộp 3 quả và tổng TH1", TEAL))
        s3a = R(T("Hộp 3 quả không đủ 6 bóng -> xếp tự do"))
        s3b = R(T("Xếp 3 quả vào 6 ngăn:"), M_(r"A_{6}^{3} = 120"), T("cách"))
        g43a = left([s3h, s3a, s3b], buff=0.24)
        chain1 = align_equation_chain([r"N_1 = C_{9}^{6} \cdot (6! - 1) \cdot A_{6}^{3}",
                                       r"= 84 \cdot 719 \cdot 120 = 7\,247\,520"],
                                      top_y=s3b.get_bottom()[1] - 0.3, math_size=37, buff=0.2)
        chain1[0].set_color(INK)
        chain1[1].set_color(BLUE)
        g43 = VGroup(g43a, chain1)
        self.assert_layout_safe(g43, "vung3", "buoc2b")
        last3 = [6, 9, 13]
        moves = [place(i, 2, k, ORANGE) for i, k in zip(last3, (1, 4, 6))]
        e_th1 = [(2, 2), (2, 3), (2, 5)]
        self.speak("s24", FadeOut(g42), LaggedStart(*moves, lag_ratio=0.2), *E_in(e_th1),
                   FadeIn(s3h), FadeIn(s3a), pause=0.32, max_anim=2.0)
        self.speak("s25", pbox(2), FadeIn(s3b), pause=0.32)
        self.speak("s26", FadeIn(chain1), pause=0.72)
        self.mark_qa("hoi4_buoc2b_th1_chot")

        # ================= HỒI 4 - BƯỚC 3 =================
        s4h = R(T("Bước 3: Trường hợp 2 — Hai hộp (5 quả, 4 quả)", TEAL))
        s4a = R(T("Chọn 5 quả cho hộp 5 quả:"), M_(r"C_{9}^{5} = 126"), T("cách"))
        s4b = R(T("Cả 2 hộp < 6 quả: không có hộp chuẩn mới"))
        s4c = R(T("Xếp tự do:"), M_(r"A_{6}^{5} = 720"), T("và"), M_(r"A_{6}^{4} = 360"))
        s4d = R(M_(r"N_2 = 126 \cdot 720 \cdot 360 = 32\,659\,200", ORANGE))
        g44 = left([s4h, s4a, s4b, s4c, s4d], buff=0.24)
        self.assert_layout_safe(g44, "vung3", "buoc3")
        box1_new = {1: 1, 4: 2, 8: 3, 11: 5, 14: 6}
        box2_new = {3: 1, 6: 3, 9: 4, 13: 6}
        moves = []
        for i, k in box1_new.items():
            moves.append(place(i, 1, k, BLUE))
        for i, k in box2_new.items():
            moves.append(place(i, 2, k, ORANGE))
        e_th2 = [(1, 4), (2, 2), (2, 5)]
        self.speak("s27", FadeOut(g43), *E_out([(2, 3)]), LaggedStart(*moves, lag_ratio=0.1),
                   *E_in([(1, 4)]), relabel(1, "Hộp 5 quả", BLUE), relabel(2, "Hộp 4 quả", ORANGE),
                   FadeIn(s4h), pause=0.32, max_anim=2.6)
        self.speak("s28", pbox(1), FadeIn(s4a), pause=0.32)
        self.speak("s29", pulse(E_group(e_th2)), FadeIn(s4b), pause=0.32)
        self.speak("s30", FadeIn(s4c), pause=0.32)
        self.speak("s31", FadeIn(s4d), pause=0.72)
        self.mark_qa("hoi4_buoc3_th2")

        # ================= HỒI 4 - BƯỚC 4 =================
        s5h = R(T("Bước 4: Tính tổng N và giá trị cần tìm", TEAL))
        chain = align_equation_chain([r"N_1 + N_2 = 7\,247\,520 + 32\,659\,200", r"= 39\,906\,720"],
                                     top_y=-1.18 - 0.45 - 0.28, math_size=37, buff=0.2)
        s5b = R(M_(r"N = 5005 \cdot 39\,906\,720 = 199\,733\,133\,600", PURPLE))
        s5c = R(M_(r"\dfrac{N}{20\,175\,064} = \dfrac{199\,733\,133\,600}{20\,175\,064} = 9900", TEAL))
        left([s5h])
        left([s5b], top=chain.get_bottom()[1] - 0.28)
        left([s5c], top=s5b.get_bottom()[1] - 0.28)
        g45 = VGroup(s5h, chain, s5b, s5c)
        self.assert_layout_safe(g45, "vung3", "buoc4")
        self.speak("s32", FadeOut(g44), FadeIn(s5h), FadeIn(chain), pause=0.32)
        self.speak("s33", pulse(VGroup(*boxgrp)), FadeIn(s5b), pause=0.32)
        self.speak("s34", FadeIn(s5c), pause=0.72)
        self.mark_qa("hoi4_buoc4_tong_hop")

        # ================= HỒI 5 =================
        t5 = R(T("Khung tư duy ghi nhớ", TEAL))
        r1 = R(T("1. Chốt Hộp chuẩn (6 quả, tăng dần) trước:"), M_(r"C_{15}^{6}"))
        r2 = R(T("2. Chia theo"), M_(r"(6;3)"), T("và"), M_(r"(5;4)"), T("để tránh trùng hộp."))
        r3 = R(T("3. Ở nhóm"), M_(r"(6;3)"), T("trừ 1 cách tăng dần:"), M_(r"6! - 1."))
        g5 = left([t5, r1, r2, r3])
        self.assert_layout_safe(g5, "vung3", "hoi5")
        self.speak("s35", FadeOut(strip), FadeOut(g45), FadeIn(t5), FadeIn(r1), pause=0.32)
        self.speak("s36", FadeIn(r2), pause=0.32)
        self.speak("s37", FadeIn(r3), pause=0.72)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6 =================
        ans_row = R(T("Đáp án:", ANS_BORDER), M_(r"\dfrac{N}{20\,175\,064} = 9900", INK))
        ans = fit_box(ans_row, border=ANS_BORDER, fill=ANS_BG)
        ans.move_to([0, -3.2, 0])
        cta2 = R(T("Lưu lại để luyện thêm dạng Tổ hợp nhé!", TEAL)).move_to([0, -6.8, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.speak("s38", FadeOut(g5), FadeIn(ans), pulse(VGroup(*boxgrp)), FadeIn(cta2), pause=0.72)
        self.mark_qa("hoi6_dap_an")
