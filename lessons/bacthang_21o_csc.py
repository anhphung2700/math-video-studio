import math
import numpy as np
from manim import *
from studio_core import *

use_serif_text()

# --------------------------------------------------------------------------- #
# Kiểm chứng toán học bằng Python trước khi render
# --------------------------------------------------------------------------- #
TERMS = {
    d: (50 - 5 * d) * math.prod(math.comb(d - 1, k) for k in range(1, 6))
    for d in range(6, 10)
}
TOTAL_T = sum(TERMS.values())
LOG10_T = math.log10(TOTAL_T)
assert TOTAL_T == 286_158_150, f"Sai tổng T: {TOTAL_T}"
assert round(LOG10_T, 1) == 8.5, f"Sai log10(T): {LOG10_T}"

# Một cách điền hợp lệ dùng cho cảnh mở đầu (A = 1, công sai d = 6)
HOOK_GRID = [
    [1],
    [4, 7],
    [9, 11, 13],
    [14, 16, 17, 19],
    [20, 21, 22, 23, 25],
    [26, 27, 28, 29, 30, 31],
]
_flat = [x for r in HOOK_GRID for x in r]
assert len(_flat) == 21 and len(set(_flat)) == 21
assert all(1 <= x <= 50 for x in _flat)
assert _flat == sorted(_flat)
_diag = [r[-1] for r in HOOK_GRID]
assert all(_diag[i + 1] - _diag[i] == 6 for i in range(5))

DIAG_LABELS = ["A", "B", "C", "D", "E", "F"]
DIAG_IDX = [1, 3, 6, 10, 15, 21]

# Toàn văn đề ở dạng đọc thành lời (build.py kiểm từng câu xuất hiện nguyên văn trong Hồi 1)
DE_BAI = (
    "Từ tập A bằng một, hai, cho đến năm mươi gồm năm mươi số tự nhiên liên tiếp, "
    "cần chọn ra hai mươi mốt số phân biệt để gắn vào hai mươi mốt ô vuông đơn vị như hình vẽ. "
    "Gọi T là số cách chọn số sao cho mọi số ở hàng trên luôn nhỏ hơn mọi số ở hàng dưới, "
    "mọi số bên trái luôn nhỏ hơn mọi số bên phải cùng hàng, "
    "đồng thời các số thuộc các ô A, B, C, D, E, F theo thứ tự lập thành cấp số cộng. "
    "Giá trị log T bằng bao nhiêu? Kết quả làm tròn đến hàng phần chục."
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề
    ("s1_0", "Xếp hai mươi mốt số vào bậc thang, bẫy nằm ở công sai nhỏ nhất."),
    ("s1_1", "Đề ngắn thôi, mình cùng đọc kỹ nhé."),
    (
        "s1_2",
        "Câu hai mươi hai. Từ tập A bằng một, hai, cho đến năm mươi gồm năm mươi số tự nhiên liên tiếp, "
        "cần chọn ra hai mươi mốt số phân biệt để gắn vào hai mươi mốt ô vuông đơn vị như hình vẽ.",
    ),
    (
        "s1_3",
        "Gọi T là số cách chọn số sao cho mọi số ở hàng trên luôn nhỏ hơn mọi số ở hàng dưới, "
        "mọi số bên trái luôn nhỏ hơn mọi số bên phải cùng hàng, "
        "đồng thời các số thuộc các ô A, B, C, D, E, F theo thứ tự lập thành cấp số cộng.",
    ),
    (
        "s1_4",
        "Giá trị log T bằng bao nhiêu? Kết quả làm tròn đến hàng phần chục.",
    ),
    # Hồi 2 - Tóm tắt đề & dựng hình
    (
        "s2_1",
        "Tóm tắt lại. Bảng bậc thang gồm sáu hàng, hàng thứ i có i ô, tổng cộng hai mươi mốt ô vuông.",
    ),
    (
        "s2_2",
        "Ta chọn hai mươi mốt số phân biệt từ một đến năm mươi. Mọi số hàng trên nhỏ hơn hàng dưới, "
        "và cùng hàng thì tăng dần từ trái sang phải.",
    ),
    (
        "s2_3",
        "Riêng sáu ô đường chéo A, B, C, D, E, F theo thứ tự lập thành cấp số cộng. "
        "Cần tính logarit cơ số mười của số cách chọn, làm tròn đến hàng phần chục.",
    ),
    # Hồi 3 - Bước 1: Thứ tự duy nhất
    (
        "s3_1",
        "Bước một, xác định thứ tự. Đọc bảng từng hàng từ trên xuống dưới, từ trái sang phải, "
        "ta được một dãy hai mươi mốt số tăng nghiêm ngặt.",
    ),
    (
        "s3_2",
        "Sáu ô đường chéo lần lượt nằm ở vị trí một, ba, sáu, mười, mười lăm và hai mươi mốt. "
        "Mình gọi giá trị của chúng là a một đến a sáu.",
    ),
    (
        "s3_3",
        "Vì thứ tự đã bị khóa chặt, nên mỗi bộ hai mươi mốt số hợp lệ chỉ có duy nhất một cách gắn vào bảng.",
    ),
    # Hồi 3 - Bước 2: Tìm công sai d
    (
        "s3_4",
        "Bước hai, chặn công sai d. Giữa hai số hạng liên tiếp a i và a i cộng một "
        "có đúng d trừ một số tự nhiên nằm ở giữa.",
    ),
    (
        "s3_5",
        "Nhìn sang cột bên phải, khoảng rộng nhất nằm ở hàng sáu, cần chèn năm số giữa a năm và a sáu. "
        "Do đó d trừ một lớn hơn hoặc bằng năm, suy ra d lớn hơn hoặc bằng sáu.",
    ),
    (
        "s3_6",
        "Mặt khác, a một lớn hơn hoặc bằng một, và a sáu bằng a một cộng năm d không vượt quá năm mươi. "
        "Vậy năm d nhỏ hơn hoặc bằng bốn mươi chín, suy ra d nhỏ hơn hoặc bằng chín.",
    ),
    (
        "s3_7",
        "Kết hợp hai điều kiện, công sai d chỉ có bốn giá trị là sáu, bảy, tám và chín.",
    ),
    # Hồi 3 - Bước 3: Thiết lập công thức đếm
    (
        "s3_8",
        "Bước ba, lập công thức đếm. Cố định một giá trị d, "
        "a một chạy từ một đến năm mươi trừ năm d, nên có năm mươi trừ năm d cách chọn dãy sáu ô chéo.",
    ),
    (
        "s3_9",
        "Với mỗi dãy sáu ô chéo đã chọn, năm khoảng ở giữa là rời nhau. "
        "Ta lần lượt chọn một, hai, ba, bốn và năm số trong d trừ một số tự nhiên của từng khoảng.",
    ),
    (
        "s3_10",
        "Theo quy tắc nhân rồi cộng bốn trường hợp, ta thu được công thức tổng quát của T.",
    ),
    # Hồi 3 - Bước 4: Tính từng trường hợp & log(T)
    (
        "s3_11",
        "Bước bốn, tính từng trường hợp. Với d bằng sáu có năm mươi nghìn cách. "
        "Với d bằng bảy có hai triệu bốn trăm ba mươi nghìn cách.",
    ),
    (
        "s3_12",
        "Với d bằng tám có ba mươi bảy triệu tám trăm mười lăm nghìn bảy trăm năm mươi cách. "
        "Với d bằng chín tăng vọt lên hơn hai trăm bốn mươi lăm triệu cách.",
    ),
    (
        "s3_13",
        "Cộng cả bốn trường hợp, T bằng hai trăm tám mươi sáu triệu, một trăm năm mươi tám nghìn, một trăm năm mươi. "
        "Lấy logarit cơ số mười được xấp xỉ tám phẩy bốn năm sáu sáu, làm tròn thành tám phẩy năm.",
    ),
    # Hồi 4 - Tổng kết khung tư duy
    (
        "s4_1",
        "Nhìn biểu đồ tỉ trọng, riêng trường hợp công sai lớn nhất d bằng chín đã chiếm gần tám mươi sáu phần trăm tổng số cách.",
    ),
    (
        "s4_2",
        "Điểm mấu chốt để giải nhanh dạng này: khóa bảng thành một dãy tăng duy nhất, "
        "chặn công sai từ khoảng rộng nhất và biên tập số, rồi dùng tổ hợp cho từng khoảng rời nhau.",
    ),
    # Hồi 5 - Đáp số & CTA
    (
        "s5_1",
        "Đáp số cuối cùng là tám phẩy năm. Nhớ theo dõi Ga Toán Học để xem thêm nhiều bài toán hay nhé.",
    ),
]

INK = TEXT_MAIN
TEXT_SZ = 27


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


def serif(s, size, color=INK, weight=NORMAL):
    return Text(s, font=SERIF_FONT, font_size=size, color=color, weight=weight)


class BacThang21OCscScene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # Tiện ích dựng bảng bậc thang 6 hàng (21 ô)
    # ------------------------------------------------------------------ #
    @staticmethod
    def build_staircase(cell=0.68, top_left=(-3.30, 4.70), stroke_color=TEXT_MAIN,
                        stroke_width=1.8, labels=True, label_size=26):
        """Trả (group, dict[(r,c)->Square], dict[r->Text/MathTex], dict[(r,c)->center])."""
        x0, y0 = top_left
        squares, centers, diag_labs = {}, {}, {}
        grid_g = VGroup()
        labs_g = VGroup()
        for r in range(1, 7):
            for c in range(1, r + 1):
                cx = x0 + (c - 0.5) * cell
                cy = y0 - (r - 0.5) * cell
                pos = np.array([cx, cy, 0.0])
                sq = Square(
                    cell,
                    stroke_color=stroke_color,
                    stroke_width=stroke_width,
                    fill_color="#FFFFFF",
                    fill_opacity=0.88,
                ).move_to(pos)
                squares[(r, c)] = sq
                centers[(r, c)] = pos
                grid_g.add(sq)
                if labels and c == r:
                    lab = MathTex(DIAG_LABELS[r - 1], font_size=label_size, color=INK).move_to(pos)
                    diag_labs[r] = lab
                    labs_g.add(lab)
        grid_g.set_z_index(1)
        labs_g.set_z_index(10)
        return VGroup(grid_g, labs_g), squares, diag_labs, centers

    # ------------------------------------------------------------------ #
    # Cảnh mở đầu (Hook): bảng bậc thang điền số thật rồi bật sáng đường chéo
    # ------------------------------------------------------------------ #
    def cold_open(self):
        cell = 0.78
        w = 6 * cell
        top_left = (-w / 2, 4.78)
        stair, squares, _, centers = self.build_staircase(
            cell=cell, top_left=top_left, stroke_color=INK, stroke_width=2.0, labels=False
        )
        # Đặt sẵn các ô + tô nhẹ đường chéo ngay từ frame 1 (ảnh bìa TikTok rõ đẹp)
        num_mobs = {}
        init_nums = VGroup()
        for r in range(1, 7):
            for c in range(1, r + 1):
                if c == r:
                    squares[(r, c)].set_fill(BLUE_FILL, 0.45).set_stroke(BLUE, 2.4)
                val = HOOK_GRID[r - 1][c - 1]
                m = MathTex(str(val), font_size=28, color=INK).move_to(centers[(r, c)])
                num_mobs[(r, c)] = m
                init_nums.add(m)
        # Làm mờ nhẹ số lúc đầu để frame 1 vẫn thấy ngay cấu trúc bậc thang & đường chéo
        init_nums.set_z_index(10)
        init_nums.set_opacity(0.0)
        self.add(stair, init_nums)

        diag_letters = VGroup(*[
            MathTex(DIAG_LABELS[r - 1], font_size=30, color=BLUE).move_to(centers[(r, r)])
            for r in range(1, 7)
        ])
        diag_letters.set_z_index(10)
        self.add(diag_letters)

        # Các nhãn "+d" giữa các ô chéo liên tiếp
        plus_ds = VGroup()
        for r in range(1, 6):
            p1 = centers[(r, r)] + np.array([cell * 0.44, -cell * 0.08, 0.0])
            p2 = centers[(r + 1, r + 1)] + np.array([cell * 0.08, cell * 0.44, 0.0])
            mid = (p1 + p2) / 2 + np.array([0.28, 0.22, 0.0])
            arr = CurvedArrow(p1, p2, angle=-0.55, color=ORANGE, stroke_width=2.6, tip_length=0.11)
            lbl = MathTex(r"+d", font_size=24, color=ORANGE).move_to(mid)
            plus_ds.add(VGroup(arr, lbl))

        q_badge = VGroup(
            RoundedRectangle(corner_radius=0.14, width=1.65, height=0.68,
                             fill_color=ANS_BG, fill_opacity=0.96, stroke_color=ANS_BORDER, stroke_width=2.2),
            MathTex(r"d_{\min} = \text{?}", font_size=32, color=INK),
        )
        q_badge[1].move_to(q_badge[0])
        q_badge.move_to(np.array([2.15, 3.65, 0.0]))

        hook_q = make_inline_row(
            [T("Tính"), M_(r"\boldsymbol{\log(T)}"), T("bằng bao nhiêu?")],
            text_size=36, weight=BOLD, buff=0.16,
        ).move_to([0, -1.85, 0])
        hook_sub = make_inline_row(
            [T("Thử đoán công sai nhỏ nhất trước khi xem giải.", TEXT_SUB)], text_size=22
        ).next_to(hook_q, DOWN, buff=0.34)

        self.assert_layout_safe(VGroup(stair, plus_ds, q_badge), "vung2", "hook_stage")
        self.assert_layout_safe(VGroup(hook_q, hook_sub), "vung3", "hook_text")

        # Hoạt ảnh: số ví dụ (d = 6) chạy nhanh vào 21 ô -> bậc thang +d sáng lên -> câu hỏi ?
        fill_anims = []
        for r in range(1, 7):
            for c in range(1, r + 1):
                fill_anims.append(num_mobs[(r, c)].animate.set_opacity(1.0))

        self.speak(
            "s1_0",
            Succession(
                AnimationGroup(FadeOut(diag_letters, run_time=0.25),
                               LaggedStart(*fill_anims, lag_ratio=0.05, run_time=1.35)),
                LaggedStart(
                    *[AnimationGroup(
                        squares[(r, r)].animate.set_fill(ORANGE_FILL, 0.52).set_stroke(ORANGE, 2.8),
                        FadeIn(plus_ds[r - 1], scale=0.85),
                    ) for r in range(1, 6)],
                    lag_ratio=0.18, run_time=0.85
                ),
                AnimationGroup(
                    squares[(6, 6)].animate.set_fill(ORANGE_FILL, 0.52).set_stroke(ORANGE, 2.8),
                    FadeIn(q_badge, scale=1.18),
                    smooth_write(hook_q),
                    smooth_reveal(hook_sub),
                    run_time=0.65,
                ),
            ),
            pause=0.32,
            max_anim=3.2,
        )
        self.mark_qa("hoi1_hook")

        # Gom lại để thu nhỏ lên header trong lúc đọc đề
        mini = VGroup(stair, init_nums)
        extra = VGroup(plus_ds, q_badge, hook_q, hook_sub)
        return mini, extra

    def construct(self):
        mini, hook_extra = self.cold_open()

        title = make_title("Bảng bậc thang $21$ ô")
        step = make_step_label("Đề bài")
        mini_target = mini.copy().scale(0.76 / mini.height).move_to([3.32, 6.46, 0])
        for sq in mini_target[0][0]:
            sq.set_stroke(width=0.9)
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.25:
            raise ValueError("bảng thu nhỏ đè tiêu đề")
        if mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.08:
            raise ValueError("bảng thu nhỏ đè huy hiệu")

        self.speak(
            "s1_1",
            FadeOut(hook_extra, shift=DOWN * 0.16),
            Transform(mini, mini_target),
            smooth_write(title),
            smooth_reveal(step),
            pause=0.32,
            max_anim=1.8,
        )

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        # ================= HỒI 1: ĐỌC NGUYÊN VĂN ĐỀ BÀI =================
        sz, pt = 27, 0.54
        p1 = make_paragraph(
            [
                ("b", "Câu 22."),
                T("Từ tập"), M_(r"A = \{1; 2; \dots; 50\}"),
                T("gồm"), M_("50"), T("số tự nhiên liên tiếp, cần chọn ra"), M_("21"),
                T("số phân biệt để gắn vào"), M_("21"), T("ô vuông đơn vị như hình vẽ."),
            ],
            text_size=sz, pitch=pt,
        )
        p2 = make_paragraph(
            [
                T("Gọi"), M_("T"),
                T("là số cách chọn số sao cho mọi số ở hàng trên luôn nhỏ hơn mọi số ở hàng dưới,"
                  " mọi số bên trái luôn nhỏ hơn mọi số bên phải cùng hàng, đồng thời các số thuộc các ô"),
                M_("A, B, C, D, E, F"), T("theo thứ tự lập thành cấp số cộng."),
            ],
            text_size=sz, pitch=pt,
        )
        p3 = make_paragraph(
            [
                T("Giá trị"), M_(r"\log(T)"), T("bằng bao nhiêu?"),
                ("i", "(kết quả làm tròn đến hàng phần chục)."),
            ],
            text_size=sz, pitch=pt,
        )
        top_y = Z2_STAGE[1] - 0.18
        for para, gap in zip((p1, p2, p3), (0.30, 0.30, 0.0)):
            para.shift([0, top_y - para.get_top()[1], 0])
            top_y = para.get_bottom()[1] - gap

        fig_cell = 0.62
        fig_w = 6 * fig_cell
        stmt_fig, stmt_sq, stmt_labs, _ = self.build_staircase(
            cell=fig_cell, top_left=(-fig_w / 2, p3.get_bottom()[1] - 0.52),
            stroke_color=BLUE, stroke_width=1.8, labels=True, label_size=26,
        )
        for r in range(1, 7):
            stmt_sq[(r, r)].set_fill(BLUE_FILL, 0.25)

        stmt_all = VGroup(p1, p2, p3, stmt_fig)
        self.assert_layout_safe(stmt_all, "vung2_3", "de_bai")

        def focus_stmt(keep, fig_op=1.0):
            anims = [para.animate.set_opacity(1.0 if para in keep else 0.28) for para in (p1, p2, p3)]
            anims.append(stmt_fig.animate.set_opacity(fig_op))
            return AnimationGroup(*anims)

        self.speak(
            "s1_2",
            Succession(
                AnimationGroup(smooth_write(p1, lag_ratio=0.04), smooth_write(p2, lag_ratio=0.03),
                               smooth_write(p3, lag_ratio=0.04), Create(stmt_fig[0], lag_ratio=0.04),
                               FadeIn(stmt_fig[1]), run_time=2.2),
                focus_stmt([p1], fig_op=0.85).set_run_time(0.35),
            ),
            pause=0.32, max_anim=2.7,
        )
        self.speak("s1_3", focus_stmt([p2], fig_op=1.0), pause=0.32)
        self.speak("s1_4", focus_stmt([p3], fig_op=0.45), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT & DỰNG HÌNH =================
        CELL = 0.68
        GX0, GY0 = -3.35, 4.72
        main_grid, main_sq, main_labs, main_c = self.build_staircase(
            cell=CELL, top_left=(GX0, GY0), stroke_color=INK, stroke_width=1.8, labels=True, label_size=26
        )
        row_nums = VGroup()
        row_counts = VGroup()
        for r in range(1, 7):
            rn = MathTex(str(r), font_size=24, color=TEXT_SUB).move_to(
                [GX0 - 0.30, GY0 - (r - 0.5) * CELL, 0.0]
            )
            row_nums.add(rn)
            rc = make_inline_row([M_(str(r), TEXT_SUB), T("ô", TEXT_SUB)], text_size=21, buff=0.07)
            rc.shift([GX0 + r * CELL + 0.24 - rc.get_left()[0],
                      GY0 - (r - 0.5) * CELL - rc.get_center()[1], 0.0])
            row_counts.add(rc)

        # Mũi tên chỉ thứ tự đọc hàng trên -> dưới, trái -> phải
        order_arrows = VGroup()
        for r in range(1, 7):
            if r >= 2:
                y_r = GY0 - (r - 0.5) * CELL
                a_start = np.array([GX0 + 0.14, y_r, 0.0])
                a_end = np.array([GX0 + (r - 1) * CELL - 0.08, y_r, 0.0])
                if np.linalg.norm(a_end - a_start) > 0.22:
                    order_arrows.add(Arrow(a_start, a_end, buff=0, color=BLUE, stroke_width=2.6, tip_length=0.12))

        self.assert_layout_safe(VGroup(main_grid, row_nums, row_counts), "vung2", "main_stage")

        t1 = row(T("Bảng gồm"), M_("6"), T("hàng, tổng"), M_("21"), T("ô vuông đơn vị."))
        t2 = row(T("Chọn"), M_("21"), T("số phân biệt từ"), M_("1"), T("đến"), M_("50."))
        t3 = row(T("Hàng trên"), M_("<"), T("hàng dưới; cùng hàng: trái"), M_("<"), T("phải."))
        g2 = layout_left_column([t1, t2, t3], top_y=-1.18, buff=0.28)
        q_box = make_box(
            VGroup(
                row(M_("A, B, C, D, E, F"), T("lập thành cấp số cộng.")),
                row(T("Tính"), M_(r"\log(T)"), T("(làm tròn hàng phần chục).")),
            ).arrange(DOWN, buff=0.16),
            border_color=TEAL,
        )
        q_box.move_to([0, -4.55, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak(
            "s2_1",
            FadeOut(stmt_all, shift=UP * 0.3), FadeOut(mini),
            new_step("Tóm tắt đề"),
            LaggedStart(Create(main_grid[0], lag_ratio=0.03), FadeIn(main_grid[1]),
                        Write(row_nums), FadeIn(row_counts), lag_ratio=0.25),
            smooth_write(t1),
            max_anim=2.2,
        )
        self.speak(
            "s2_2",
            smooth_write(t2), smooth_write(t3),
            LaggedStart(*[GrowArrow(a) for a in order_arrows], lag_ratio=0.15),
            max_anim=2.0,
        )
        self.speak(
            "s2_3",
            FadeOut(order_arrows),
            *[AnimationGroup(
                main_sq[(r, r)].animate.set_fill(BLUE_FILL, 0.42).set_stroke(BLUE, 2.3),
                main_labs[r].animate.set_color(BLUE),
            ) for r in range(1, 7)],
            smooth_reveal(q_box),
            pause=0.72, max_anim=2.0,
        )
        self.mark_qa("hoi2_tom_tat")

        # ================= BƯỚC 1: THỨ TỰ DUY NHẤT =================
        pin = make_pin_note([T("Ô"), M_("A, B, C, D, E, F"), T("là cấp số cộng")])
        self.assert_layout_safe(pin, "vung2", "pin")

        idx_mobs = VGroup()
        idx_map = {}
        k = 1
        for r in range(1, 7):
            for c in range(1, r + 1):
                col = BLUE if c == r else TEXT_SUB
                sz_i = 23 if c == r else 20
                lbl_tex = f"x_{{{k}}}"
                m = MathTex(lbl_tex, font_size=sz_i, color=col).move_to(main_c[(r, c)])
                idx_map[(r, c)] = m
                idx_mobs.add(m)
                k += 1
        idx_mobs.set_z_index(10)

        # Nhãn a_1..a_6 ở bên phải từng ô đường chéo
        a_tags = VGroup()
        for r in range(1, 7):
            tag = MathTex(rf"a_{r} = x_{{{DIAG_IDX[r - 1]}}}", font_size=24, color=BLUE)
            tag.shift([GX0 + r * CELL + 0.24 - tag.get_left()[0],
                       GY0 - (r - 0.5) * CELL - tag.get_center()[1], 0.0])
            a_tags.add(tag)

        s31_1 = row(T("Đọc từng hàng từ trên xuống, trái sang phải:"))
        s31_2 = row(M_(r"x_1 < x_2 < x_3 < \dots < x_{21}."))
        s31_3 = row(T("Đường chéo:"), M_(r"a_1 = x_1,\; a_2 = x_3,\; a_3 = x_6,"), size=26)
        s31_4 = row(M_(r"a_4 = x_{10},\; a_5 = x_{15},\; a_6 = x_{21}.", BLUE), size=26)
        s31_5 = row(T("Mỗi bộ"), M_("21"), T("số hợp lệ chỉ có đúng"), M_("1"), T("cách gắn."))
        g31 = layout_left_column([s31_1, s31_2, s31_3, s31_4, s31_5], top_y=-1.16, buff=0.28)
        s31_4.shift(RIGHT * 0.45)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak(
            "s3_1",
            FadeOut(g2), FadeOut(q_box), FadeOut(row_counts),
            new_step("Bước 1 · Thứ tự duy nhất"),
            smooth_reveal(pin),
            FadeOut(main_grid[1]),
            LaggedStart(*[FadeIn(idx_map[(r, c)], scale=0.85) for r in range(1, 7) for c in range(1, r + 1)],
                        lag_ratio=0.04),
            smooth_write(s31_1), smooth_write(s31_2),
            max_anim=2.4,
        )
        self.speak(
            "s3_2",
            LaggedStart(*[smooth_reveal(tag) for tag in a_tags], lag_ratio=0.12),
            smooth_write(s31_3), smooth_write(s31_4),
            max_anim=2.2,
        )
        self.speak("s3_3", smooth_write(s31_5), pause=0.72)
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: CHẶN CÔNG SAI d =================
        gap_tags = VGroup()
        for r in range(2, 7):
            n_between = r - 1
            gt = make_inline_row([T("chèn", ORANGE), M_(str(n_between), ORANGE), T("số", ORANGE)],
                                 text_size=21, buff=0.07)
            gt.shift([GX0 + r * CELL + 0.24 - gt.get_left()[0],
                      GY0 - (r - 0.5) * CELL - gt.get_center()[1], 0.0])
            gap_tags.add(gt)

        s32_1 = row(T("Cấp số cộng công sai"), M_("d{:}"), M_(r"a_k = a_1 + (k-1)d."))
        s32_2 = row(T("Giữa"), M_("a_i"), T("và"), M_("a_{i+1}"), T("có"), M_("d - 1"), T("số tự nhiên."))
        s32_3 = row(T("Hàng"), M_("6"), T("cần chèn"), M_("5"), T("số"), M_(r"\Rightarrow d - 1 \ge 5 \Rightarrow d \ge 6."))
        s32_4 = row(M_(r"1 \le a_1 \le 50 - 5d \Rightarrow 5d \le 49 \Rightarrow d \le 9."))
        s32_5 = row(T("Vậy"), M_(r"d \in \{6; 7; 8; 9\}.", BLUE))
        g32 = layout_left_column([s32_1, s32_2, s32_3, s32_4, s32_5], top_y=-1.16, buff=0.28)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        self.speak(
            "s3_4",
            FadeOut(g31), FadeOut(a_tags),
            new_step("Bước 2 · Tìm công sai d"),
            smooth_write(s32_1), smooth_write(s32_2),
            max_anim=2.0,
        )
        self.speak(
            "s3_5",
            *[main_sq[(6, c)].animate.set_fill(ORANGE_FILL, 0.48).set_stroke(ORANGE, 2.2) for c in range(1, 6)],
            *[idx_map[(6, c)].animate.set_color(INK) for c in range(1, 6)],
            LaggedStart(*[smooth_reveal(gt) for gt in gap_tags], lag_ratio=0.1),
            smooth_write(s32_3),
            max_anim=2.2,
        )
        self.speak("s3_6", smooth_write(s32_4), max_anim=1.8)
        self.speak("s3_7", smooth_write(s32_5), pause=0.72)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: CÔNG THỨC ĐẾM T =================
        # Vẽ sơ đồ chuỗi 1D trực quan ngay trong Vùng 2 (phía trên là bảng bậc thang thu nhỏ nhẹ)
        stage_step2 = VGroup(main_grid[0], idx_mobs, row_nums, gap_tags)
        chain_y = 2.05
        xs = np.linspace(-3.35, 3.35, 6)
        chain_nodes = VGroup()
        chain_segs = VGroup()
        for i in range(6):
            p = np.array([xs[i], chain_y, 0.0])
            dot = Circle(0.32, stroke_color=BLUE, stroke_width=2.4, fill_color=BLUE_FILL, fill_opacity=0.45).move_to(p)
            lbl = MathTex(rf"a_{i + 1}", font_size=26, color=INK).move_to(p)
            chain_nodes.add(VGroup(dot, lbl))
            if i < 5:
                p_next = np.array([xs[i + 1], chain_y, 0.0])
                seg = Line(p + RIGHT * 0.34, p_next + LEFT * 0.34, color=TEXT_SUB, stroke_width=2.0)
                k_pick = i + 1
                top_lbl = MathTex(rf"C_{{d-1}}^{k_pick}", font_size=24, color=ORANGE).next_to(seg, UP, buff=0.18)
                bot_lbl = make_inline_row([M_(str(k_pick), TEXT_SUB), T("số", TEXT_SUB)], text_size=18, buff=0.05)
                bot_lbl.next_to(seg, DOWN, buff=0.18)
                chain_segs.add(VGroup(seg, top_lbl, bot_lbl))

        # Thanh trên cùng biểu diễn phạm vi 1..50
        span_note = make_inline_row(
            [T("Với mỗi"), M_("d{:}"), M_(r"1 \le a_1 \le 50 - 5d"), T("(gồm"), M_("50 - 5d"), T("cách chọn).")],
            text_size=24,
        ).move_to([0, 3.65, 0])
        brace_5 = Brace(chain_segs, DOWN, color=TEXT_SUB, buff=0.18)
        brace_lbl = make_inline_row([M_("5"), T("khoảng rời nhau, chọn độc lập", TEXT_SUB)], text_size=22, buff=0.08)
        brace_lbl.next_to(brace_5, DOWN, buff=0.14)

        self.assert_layout_safe(VGroup(span_note, chain_nodes, chain_segs, brace_5, brace_lbl), "vung2", "chain_stage")

        s33_1 = row(T("Cố định"), M_("d{:}"), T("số cách chọn"), M_("a_1"), T("là"), M_("50 - 5d."))
        s33_2 = row(T("Chọn"), M_("1, 2, 3, 4, 5"), T("số trong"), M_("d - 1"), T("số mỗi khoảng:"))
        s33_3 = row(M_(r"C_{d-1}^1 \cdot C_{d-1}^2 \cdot C_{d-1}^3 \cdot C_{d-1}^4 \cdot C_{d-1}^5.", ORANGE))
        s33_4 = row(T("Tổng quát:"), M_(r"T = \sum_{d=6}^{9} (50 - 5d) \prod_{k=1}^{5} C_{d-1}^k.", BLUE), size=26)
        g33 = layout_left_column([s33_1, s33_2, s33_3, s33_4], top_y=-1.20, buff=0.30)
        s33_3.shift(RIGHT * 0.45)
        self.assert_layout_safe(g33, "vung3", "buoc3")

        self.speak(
            "s3_8",
            FadeOut(g32), FadeOut(stage_step2, shift=UP * 0.2),
            new_step("Bước 3 · Công thức đếm T"),
            LaggedStart(*[FadeIn(n, scale=0.85) for n in chain_nodes], lag_ratio=0.08),
            smooth_write(span_note),
            smooth_write(s33_1),
            max_anim=2.2,
        )
        self.speak(
            "s3_9",
            LaggedStart(*[FadeIn(s, shift=UP * 0.08) for s in chain_segs], lag_ratio=0.14),
            smooth_reveal(brace_5), smooth_reveal(brace_lbl),
            smooth_write(s33_2), smooth_write(s33_3),
            max_anim=2.4,
        )
        self.speak("s3_10", smooth_write(s33_4), pause=0.72)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: TÍNH 4 TRƯỜNG HỢP & LOG(T) =================
        # Bảng sách in thoáng trong Vùng 2 (không card boxes)
        col_x = [-3.20, -2.05, -0.05, 2.50]
        header_y = 4.35
        h_d = MathTex("d", font_size=26, color=TEXT_SUB).move_to([col_x[0], header_y, 0])
        h_a = MathTex("50 - 5d", font_size=25, color=TEXT_SUB).move_to([col_x[1], header_y, 0])
        h_p = MathTex(r"\prod_{k=1}^{5} C_{d-1}^k", font_size=24, color=TEXT_SUB).move_to([col_x[2], header_y, 0])
        h_t = make_inline_row([T("Số cách", TEXT_SUB)], text_size=23).move_to([col_x[3], header_y, 0])
        tbl_header = VGroup(h_d, h_a, h_p, h_t)
        tbl_rule1 = Line([-3.65, header_y - 0.42, 0], [3.65, header_y - 0.42, 0], color=HAIRLINE, stroke_width=1.4)

        rows_data = [
            (6, 20, r"2\,500", r"50\,000"),
            (7, 15, r"162\,000", r"2\,430\,000"),
            (8, 10, r"3\,781\,575", r"37\,815\,750"),
            (9, 5, r"49\,172\,480", r"245\,862\,400"),
        ]
        tbl_rows = VGroup()
        row_ys = [3.35, 2.50, 1.65, 0.80]
        for (d, na, prod_s, term_s), ry in zip(rows_data, row_ys):
            c0 = MathTex(f"d = {d}", font_size=26, color=INK).move_to([col_x[0], ry, 0])
            c1 = MathTex(str(na), font_size=26, color=INK).move_to([col_x[1], ry, 0])
            c2 = MathTex(prod_s, font_size=26, color=INK).move_to([col_x[2], ry, 0])
            c3 = MathTex(term_s, font_size=27, color=INK).move_to([col_x[3], ry, 0])
            tbl_rows.add(VGroup(c0, c1, c2, c3))

        tbl_rule2 = Line([-3.65, 0.28, 0], [3.65, 0.28, 0], color=HAIRLINE, stroke_width=1.4)
        tot_lbl = make_inline_row([T("Tổng", TEXT_MAIN, ), M_("T", BLUE)], text_size=26, buff=0.10)
        tot_lbl.shift([-3.52 - tot_lbl.get_left()[0], -0.18 - tot_lbl.get_center()[1], 0])
        tot_val = MathTex(r"286\,158\,150", font_size=30, color=BLUE).move_to([col_x[3], -0.18, 0])
        tbl_total = VGroup(tbl_rule2, tot_lbl, tot_val)

        table_all = VGroup(tbl_header, tbl_rule1, tbl_rows, tbl_total)
        self.assert_layout_safe(table_all, "vung2", "table_stage")

        s34_1 = row(T("Với"), M_("d = 6{:}"), M_(r"20 \cdot (5 \cdot 10 \cdot 10 \cdot 5 \cdot 1) = 50\,000."), size=25)
        s34_2 = row(T("Với"), M_("d = 7{:}"), M_(r"15 \cdot (6 \cdot 15 \cdot 20 \cdot 15 \cdot 6) = 2\,430\,000."), size=25)
        s34_3 = row(T("Cộng bốn trường hợp:"), M_(r"T = 286\,158\,150."))
        s34_4 = row(T("Suy ra"), M_(r"\log(T) = \log_{10}(286\,158\,150) \approx 8{,}4566 \approx 8{,}5.", BLUE), size=26)
        g34 = layout_left_column([s34_1, s34_2, s34_3, s34_4], top_y=-1.24, buff=0.32)
        self.assert_layout_safe(g34, "vung3", "buoc4")

        self.speak(
            "s3_11",
            FadeOut(g33), FadeOut(VGroup(span_note, chain_nodes, chain_segs, brace_5, brace_lbl), shift=UP * 0.2),
            new_step("Bước 4 · Tính bốn trường hợp"),
            smooth_reveal(tbl_header), Create(tbl_rule1),
            LaggedStart(smooth_write(tbl_rows[0]), smooth_write(tbl_rows[1]), lag_ratio=0.35),
            smooth_write(s34_1), smooth_write(s34_2),
            max_anim=2.6,
        )
        self.speak(
            "s3_12",
            LaggedStart(smooth_write(tbl_rows[2]), smooth_write(tbl_rows[3]), lag_ratio=0.35),
            tbl_rows[3].animate.set_color(BLUE),
            max_anim=2.2,
        )
        self.speak(
            "s3_13",
            Create(tbl_rule2), smooth_reveal(tot_lbl), smooth_write(tot_val),
            smooth_write(s34_3), smooth_write(s34_4),
            pause=0.72, max_anim=2.4,
        )
        self.mark_qa("hoi3_buoc4")

        # ================= HỒI 4: TỔNG KẾT & BIỂU ĐỒ TỈ TRỌNG =================
        # Biểu đồ cột ngang sạch đẹp trong Vùng 2 cho 4 trường hợp d = 6..9
        bar_base_x = -2.05
        bar_max_w = 4.05
        bar_ys = [3.65, 2.65, 1.65, 0.65]
        bar_title = make_inline_row([T("Tỉ trọng số cách theo công sai", TEXT_SUB)], text_size=24)
        bar_title.shift([LEFT_COL_X - bar_title.get_left()[0], 4.55 - bar_title.get_center()[1], 0])
        bars = VGroup()
        for (d, val), by in zip(TERMS.items(), bar_ys):
            pct = 100.0 * val / TOTAL_T
            bw = max(0.08, bar_max_w * (val / TERMS[9]))
            col = BLUE if d == 9 else "#CBD5E1"
            dl = MathTex(f"d = {d}", font_size=26, color=BLUE if d == 9 else INK)
            dl.move_to([bar_base_x - 0.72, by, 0])
            rect = RoundedRectangle(
                corner_radius=0.06, width=bw, height=0.46,
                fill_color=col, fill_opacity=0.92, stroke_width=0,
            )
            rect.shift([bar_base_x - rect.get_left()[0], by - rect.get_center()[1], 0])
            pct_s = f"{pct:.2f}".replace(".", "{,}") + r"\%"
            pl = MathTex(pct_s, font_size=24, color=BLUE if d == 9 else TEXT_SUB)
            pl.shift([rect.get_right()[0] + 0.16 - pl.get_left()[0], by - pl.get_center()[1], 0])
            bars.add(VGroup(dl, rect, pl))

        chart_axis = Line([bar_base_x, 0.15, 0], [bar_base_x, 4.10, 0], color=HAIRLINE, stroke_width=1.4)
        chart_all = VGroup(bar_title, chart_axis, bars)
        self.assert_layout_safe(chart_all, "vung2", "chart_stage")

        r_sum1 = row(T("1. Thứ tự hàng và cột khóa bảng thành một dãy tăng duy nhất."), size=25)
        r_sum2 = row(T("2. Chặn công sai từ khoảng rộng nhất và biên"), M_(r"[1; 50]."), size=25)
        r_sum3 = row(T("3. Chọn độc lập từng khoảng bằng tổ hợp rồi cộng lại."), size=25)
        g4 = layout_left_column([r_sum1, r_sum2, r_sum3], top_y=-1.26, buff=0.36)
        self.assert_layout_safe(g4, "vung3", "tong_ket")

        self.speak(
            "s4_1",
            FadeOut(g34), FadeOut(table_all, shift=UP * 0.2), FadeOut(pin),
            new_step("Tổng kết cách nghĩ"),
            smooth_reveal(bar_title), Create(chart_axis),
            LaggedStart(*[FadeIn(b, shift=RIGHT * 0.12) for b in bars], lag_ratio=0.15),
            max_anim=2.4,
        )
        self.speak(
            "s4_2",
            LaggedStart(smooth_write(r_sum1), smooth_write(r_sum2), smooth_write(r_sum3), lag_ratio=0.35),
            pause=0.72, max_anim=2.6,
        )
        self.mark_qa("hoi4_tong_ket")

        # ================= HỒI 5: ĐÁP SỐ & CTA =================
        ans_box = make_box(
            VGroup(
                row(T("Đáp số:", AMBER), M_(r"\log(T) \approx 8{,}5"), size=34),
                row(M_(r"(T = 286\,158\,150)", TEXT_SUB), size=23),
            ).arrange(DOWN, buff=0.14),
            fill_color=ANS_BG,
            border_color=ANS_BORDER,
            pad_x=0.45, pad_y=0.28,
        ).move_to([0, -3.15, 0])
        cta = row(T("Theo dõi Ga Toán Học để xem thêm bài hay mỗi ngày.", TEXT_SUB), size=21).move_to([0, -6.75, 0])
        self.assert_layout_safe(ans_box, "vung3", "ans_box")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak(
            "s5_1",
            FadeOut(g4), new_step("Đáp số"),
            smooth_reveal(ans_box), smooth_reveal(cta),
            pause=0.85,
        )
        self.mark_qa("hoi5_dap_so")
