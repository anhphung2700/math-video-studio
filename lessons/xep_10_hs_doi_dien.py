import itertools
import math
from fractions import Fraction
import numpy as np
from manim import *
from studio_core import *

use_serif_text()

# --------------------------------------------------------------------------- #
# Kiểm chứng toán học bằng Python trước khi render
# --------------------------------------------------------------------------- #
_U = {i: 1 + 2 * (i - 1) for i in range(1, 11)}  # ví dụ u_1 = 1, d = 2 (mọi d > 0 đều như nhau)
_TOTAL = math.factorial(10)
_PAIRS = [(1, 10), (2, 9), (3, 8), (4, 7), (5, 6)]
_N_A = _N_EA = _N_ADJ_SAME = _N_EB = _N_TIE = 0
for _perm in itertools.permutations(_PAIRS):
    for _flips in itertools.product((0, 1), repeat=5):
        _N_A += 1
        _r1 = [_perm[k][_flips[k]] for k in range(5)]
        _r2 = [_perm[k][1 - _flips[k]] for k in range(5)]
        assert len({_U[_r1[k]] + _U[_r2[k]] for k in range(5)}) == 1
        _ends = {_r1[0], _r2[0], _r1[4], _r2[4]}
        if 1 in _ends and 10 in _ends:
            _N_EA += 1
        _adj = any(
            {_row[k], _row[k + 1]} == {1, 2}
            for _row in (_r1, _r2)
            for k in range(4)
        )
        if _adj:
            _N_ADJ_SAME += 1
        _s1 = sum(_U[x] for x in _r1)
        _s2 = sum(_U[x] for x in _r2)
        if _s1 == _s2:
            _N_TIE += 1
        if (not _adj) and (_s1 > _s2):
            _N_EB += 1

assert _TOTAL == 3_628_800
assert _N_A == 3840 and Fraction(_N_A, _TOTAL) == Fraction(1, 945)
assert _N_EA == 1536 and Fraction(_N_EA, _TOTAL) == Fraction(2, 4725)
assert _N_ADJ_SAME == 768
assert _N_TIE == 0
assert _N_EB == 1536 and Fraction(_N_EB, _TOTAL) == Fraction(2, 4725)

# Cách xếp hợp lệ mẫu cho cảnh mở đầu (thỏa A, đầu bàn, không kề nhau, S_1 > S_2)
HOOK_ROW1 = [10, 2, 8, 4, 5]
HOOK_ROW2 = [1, 9, 3, 7, 6]
assert all(HOOK_ROW1[k] + HOOK_ROW2[k] == 11 for k in range(5))
assert sum(HOOK_ROW1) > sum(HOOK_ROW2)
assert not any({r[k], r[k + 1]} == {1, 2} for r in (HOOK_ROW1, HOOK_ROW2) for k in range(4))

# Cách xếp ban đầu (ngẫu nhiên) trước khi khớp cặp trong cảnh mở đầu
HOOK_INIT_R1 = [3, 10, 1, 7, 4]
HOOK_INIT_R2 = [8, 5, 9, 2, 6]

# Toàn văn đề ở dạng đọc thành lời (build.py kiểm từng câu xuất hiện nguyên văn trong Hồi 1)
DE_BAI = (
    "Trước kỳ thi học sinh giỏi, nhà trường tổ chức buổi gặp mặt mười em học sinh trong đội tuyển. "
    "Biết các em có số thứ tự trong danh sách được đánh số tăng dần và lập thành một cấp số cộng u một, u hai, cho đến u mười, với công sai d lớn hơn không. "
    "Ban tổ chức xếp ngẫu nhiên mười em ngồi vào hai dãy bàn đối diện nhau, dãy một và dãy hai, mỗi dãy có năm ghế được đánh số từ một đến năm theo thứ tự từ trái sang phải, ghế số k của dãy một đối diện với ghế số k của dãy hai, mỗi ghế chỉ được ngồi một học sinh. "
    "Gọi A là biến cố: Tổng các số thứ tự của mỗi cặp học sinh ngồi đối diện nhau đều bằng nhau. "
    "Xác suất để biến cố A xảy ra đồng thời học sinh có số thứ tự nhỏ nhất u một và học sinh có số thứ tự lớn nhất u mười đều ngồi ở các ghế đầu bàn, gồm các ghế số một hoặc số năm của hai dãy, bằng hai phần chín trăm bốn mươi lăm. "
    "Xác suất để biến cố A xảy ra, đồng thời hai học sinh u một, u hai không ngồi ở hai ghế kề nhau trên cùng một dãy bàn và tổng các số thứ tự của năm học sinh ngồi ở dãy một lớn hơn tổng các số thứ tự của năm học sinh ngồi ở dãy hai bằng hai phần bốn nghìn bảy trăm hai mươi lăm. "
    "Để biến cố A xảy ra, học sinh có số thứ tự u hai bắt buộc phải ngồi đối diện với học sinh có số thứ tự u chín. "
    "Xác suất của biến cố A bằng một phần chín trăm bốn mươi lăm."
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề
    ("s1_0", "Xếp mười học sinh ngồi đối diện nhau, ý nào sai và bẫy ở đâu?"),
    ("s1_1", "Đề hơi dài, mình cùng đọc kỹ nhé."),
    (
        "s1_2",
        "Câu bốn. Trước kỳ thi học sinh giỏi, nhà trường tổ chức buổi gặp mặt mười em học sinh trong đội tuyển. "
        "Biết các em có số thứ tự trong danh sách được đánh số tăng dần và lập thành một cấp số cộng u một, u hai, cho đến u mười, với công sai d lớn hơn không.",
    ),
    (
        "s1_3",
        "Ban tổ chức xếp ngẫu nhiên mười em ngồi vào hai dãy bàn đối diện nhau, dãy một và dãy hai, "
        "mỗi dãy có năm ghế được đánh số từ một đến năm theo thứ tự từ trái sang phải, "
        "ghế số k của dãy một đối diện với ghế số k của dãy hai, mỗi ghế chỉ được ngồi một học sinh.",
    ),
    (
        "s1_4",
        "Gọi A là biến cố: Tổng các số thứ tự của mỗi cặp học sinh ngồi đối diện nhau đều bằng nhau.",
    ),
    (
        "s1_5",
        "Ý a. Xác suất để biến cố A xảy ra đồng thời học sinh có số thứ tự nhỏ nhất u một và học sinh có số thứ tự lớn nhất u mười "
        "đều ngồi ở các ghế đầu bàn, gồm các ghế số một hoặc số năm của hai dãy, bằng hai phần chín trăm bốn mươi lăm.",
    ),
    (
        "s1_6",
        "Ý b. Xác suất để biến cố A xảy ra, đồng thời hai học sinh u một, u hai không ngồi ở hai ghế kề nhau trên cùng một dãy bàn "
        "và tổng các số thứ tự của năm học sinh ngồi ở dãy một lớn hơn tổng các số thứ tự của năm học sinh ngồi ở dãy hai "
        "bằng hai phần bốn nghìn bảy trăm hai mươi lăm.",
    ),
    (
        "s1_7",
        "Ý c. Để biến cố A xảy ra, học sinh có số thứ tự u hai bắt buộc phải ngồi đối diện với học sinh có số thứ tự u chín.",
    ),
    (
        "s1_8",
        "Ý d. Xác suất của biến cố A bằng một phần chín trăm bốn mươi lăm.",
    ),
    # Hồi 2 - Tóm tắt đề & dựng hình
    (
        "s2_1",
        "Tóm tắt lại, ta có mười học sinh với số thứ tự lập cấp số cộng tăng dần từ u một đến u mười, công sai d dương.",
    ),
    (
        "s2_2",
        "Xếp ngẫu nhiên mười bạn vào hai dãy đối diện, mỗi dãy năm ghế, nên số phần tử không gian mẫu là mười giai thừa.",
    ),
    (
        "s2_3",
        "Biến cố A đòi hỏi tổng hai bạn ngồi đối diện ở cả năm cột đều bằng nhau. Ta lần lượt kiểm tra bốn ý a, b, c, d.",
    ),
    # Hồi 3 - Bước 1: Điều kiện biến cố A -> Ý c
    (
        "s3_1",
        "Bước một, ta xét ý c trước để tìm quy luật ghép cặp. Gọi S là tổng chung của mỗi cặp ngồi đối diện.",
    ),
    (
        "s3_2",
        "Tổng năm cặp chính là tổng mười số hạng của cấp số cộng, bằng năm lần u một cộng u mười, nên S bằng u một cộng u mười.",
    ),
    (
        "s3_3",
        "Vì dãy tăng ngặt với công sai d dương, mỗi bạn u i chỉ có duy nhất một bạn ghép cặp để tổng bằng S là u mười một trừ i.",
    ),
    (
        "s3_4",
        "Do đó năm cặp đối diện bị khóa chặt: u một với u mười, u hai với u chín, cho tới u năm với u sáu. Vậy ý c đúng.",
    ),
    # Hồi 3 - Bước 2: Tính P(A) -> Ý d
    (
        "s3_5",
        "Bước hai, xét ý d để tính xác suất biến cố A. Ta xếp năm cặp cố định vào năm vị trí cột, có năm giai thừa cách.",
    ),
    (
        "s3_6",
        "Trong mỗi cột, hai bạn ngồi đối diện có thể đổi chỗ giữa dãy một và dãy hai, nên năm cặp cho thêm hai mũ năm cách.",
    ),
    (
        "s3_7",
        "Theo quy tắc nhân, số kết quả thuận lợi của A là năm giai thừa nhân hai mũ năm, bằng ba nghìn tám trăm bốn mươi.",
    ),
    (
        "s3_8",
        "Chia cho không gian mẫu mười giai thừa, rút gọn được một phần chín trăm bốn mươi lăm. Vậy ý d đúng.",
    ),
    # Hồi 3 - Bước 3: Xét ý a
    (
        "s3_9",
        "Bước ba, xét ý a. Khi biến cố A xảy ra, u một và u mười buộc phải ngồi đối diện nhau trên cùng một cột.",
    ),
    (
        "s3_10",
        "Để cả hai đều ở ghế đầu bàn, cặp u một và u mười chỉ có thể ngồi ở cột một hoặc cột năm, có hai cách chọn cột.",
    ),
    (
        "s3_11",
        "Tiếp theo có hai cách đổi chỗ u một với u mười, và bốn giai thừa nhân hai mũ bốn cách xếp bốn cặp còn lại.",
    ),
    (
        "s3_12",
        "Tổng cộng có một nghìn năm trăm ba mươi sáu cách. Chia cho mười giai thừa được hai phần bốn nghìn bảy trăm hai mươi lăm, "
        "khác hai phần chín trăm bốn mươi lăm. Vậy ý a sai.",
    ),
    # Hồi 4 - Bước 4: Ý b phần 1 (không kề nhau)
    (
        "s4_1",
        "Bước bốn, xét ý b. Trước hết ta đếm số cách trong A mà u một, u hai không ngồi kề nhau cùng dãy bằng phần bù.",
    ),
    (
        "s4_2",
        "Muốn u một, u hai kề nhau cùng dãy, hai cặp chứa chúng phải đặt ở hai cột kề nhau. Có bốn cặp cột kề và hai thứ tự, là tám cách.",
    ),
    (
        "s4_3",
        "Hai bạn u một, u hai cùng ngồi dãy một hoặc cùng dãy hai có hai cách; ba cặp còn lại có ba giai thừa nhân hai mũ ba cách.",
    ),
    (
        "s4_4",
        "Nhân lại có bảy trăm sáu mươi tám cách bị loại. Lấy ba nghìn tám trăm bốn mươi trừ đi, còn ba nghìn không trăm bảy mươi hai cách.",
    ),
    # Hồi 4 - Bước 5: Ý b phần 2 (S1 > S2)
    (
        "s4_5",
        "Bước năm, xử lý điều kiện tổng dãy một lớn hơn tổng dãy hai. Trong năm cặp đối diện, hiệu mỗi cặp lần lượt là chín d, bảy d, năm d, ba d và một d.",
    ),
    (
        "s4_6",
        "Do đó S một trừ S hai là tổng đại số của năm số lẻ nhân với d. Tổng năm số lẻ luôn lẻ nên không bao giờ bằng không, suy ra S một luôn khác S hai.",
    ),
    (
        "s4_7",
        "Phép đổi toàn bộ dãy một với dãy hai giữ nguyên biến cố A và điều kiện không kề nhau, nhưng đảo chiều lớn bé giữa S một và S hai.",
    ),
    (
        "s4_8",
        "Vì đối xứng hoàn toàn, đúng một nửa số cách thỏa S một lớn hơn S hai, bằng một nghìn năm trăm ba mươi sáu cách. "
        "Xác suất bằng hai phần bốn nghìn bảy trăm hai mươi lăm, nên ý b đúng.",
    ),
    # Hồi 5 - Tổng kết khung tư duy
    (
        "s5_1",
        "Tóm lại khung tư duy cho dạng bài này: tính chất cấp số cộng giúp khóa chặt năm cặp đối diện ngay từ đầu.",
    ),
    (
        "s5_2",
        "Khi gặp điều kiện không kề nhau thì tính phần bù, còn so sánh tổng hai dãy hãy kiểm tra tính chẵn lẻ để chia đôi theo đối xứng.",
    ),
    # Hồi 6 - Chốt đáp án & CTA
    (
        "s6_1",
        "Chốt đáp án: ý a sai, các ý b, c, d đều đúng. Nhớ theo dõi Ga Toán Học để xem thêm nhiều bài toán hay nhé.",
    ),
]

INK = TEXT_MAIN
TEXT_SZ = 26
TABLE_FILL = "#F1EDE4"
SEAT_FILL = "#FFFFFF"

# Tọa độ bàn & ghế trong Vùng 2 (cho Hồi 2–4)
COL_XS = [-1.72, -0.60, 0.52, 1.64, 2.76]
ROW1_Y = 3.74
TABLE_Y = 2.72
ROW2_Y = 1.70
SEAT_W, SEAT_H = 0.90, 0.72


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, size=TEXT_SZ):
    return make_inline_row(list(parts), text_size=size)


def serif(s, size, color=INK, weight=NORMAL):
    return Text(s, font=SERIF_FONT, font_size=size, color=color, weight=weight)


class Xep10HsDoiDienScene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # Tiện ích dựng bàn họp 2 dãy x 5 ghế
    # ------------------------------------------------------------------ #
    @staticmethod
    def build_seating(col_xs, r1_y, tbl_y, r2_y, seat_w=SEAT_W, seat_h=SEAT_H, show_row_labels=True):
        """Trả (group, dict[(r, c)->RoundedRectangle], table_rect, col_nums, row_labels)."""
        seats = {}
        seat_g = VGroup()
        for r_idx, ry in ((1, r1_y), (2, r2_y)):
            for c_idx, cx in enumerate(col_xs, 1):
                sq = RoundedRectangle(
                    corner_radius=0.12,
                    width=seat_w,
                    height=seat_h,
                    fill_color=SEAT_FILL,
                    fill_opacity=0.95,
                    stroke_color=TEXT_SUB,
                    stroke_width=1.8,
                ).move_to([cx, ry, 0])
                seats[(r_idx, c_idx)] = sq
                seat_g.add(sq)

        tbl_left = col_xs[0] - seat_w / 2 - 0.14
        tbl_right = col_xs[-1] + seat_w / 2 + 0.14
        table = RoundedRectangle(
            corner_radius=0.14,
            width=tbl_right - tbl_left,
            height=0.72,
            fill_color=TABLE_FILL,
            fill_opacity=0.98,
            stroke_color=HAIRLINE,
            stroke_width=1.8,
        ).move_to([(tbl_left + tbl_right) / 2, tbl_y, 0])

        col_nums = VGroup()
        for c_idx, cx in enumerate(col_xs, 1):
            col_nums.add(MathTex(str(c_idx), font_size=26, color=TEXT_SUB).move_to([cx, tbl_y, 0]))

        row_labs = VGroup()
        if show_row_labels:
            l1 = serif("Dãy 1", 22, TEXT_SUB)
            l2 = serif("Dãy 2", 22, TEXT_SUB)
            l1.shift([LEFT_COL_X - l1.get_left()[0], r1_y - l1.get_center()[1], 0])
            l2.shift([LEFT_COL_X - l2.get_left()[0], r2_y - l2.get_center()[1], 0])
            row_labs.add(l1, l2)

        seat_g.set_z_index(2)
        table.set_z_index(1)
        col_nums.set_z_index(3)
        row_labs.set_z_index(3)
        return VGroup(table, col_nums, seat_g, row_labs), seats, table, col_nums, row_labs

    @staticmethod
    def seat_label(idx, pos, color=INK, font_size=28):
        lbl = MathTex(f"u_{{{idx}}}", font_size=font_size, color=color).move_to(pos)
        lbl.set_z_index(6)
        return lbl

    # ------------------------------------------------------------------ #
    # Cảnh mở đầu (Hook): 10 bạn khớp thành 5 cặp đối diện cùng tổng
    # ------------------------------------------------------------------ #
    def cold_open(self):
        h_xs = [-2.40, -1.20, 0.0, 1.20, 2.40]
        h_r1, h_tbl, h_r2 = 4.05, 2.95, 1.85
        stage, h_seats, _, _, _ = self.build_seating(
            h_xs, h_r1, h_tbl, h_r2, seat_w=0.96, seat_h=0.78, show_row_labels=False
        )
        r1_tag = serif("Dãy 1", 21, TEXT_SUB).move_to([0, h_r1 + 0.68, 0])
        r2_tag = serif("Dãy 2", 21, TEXT_SUB).move_to([0, h_r2 - 0.68, 0])

        # Đặt sẵn 10 nhãn học sinh ngay khung hình đầu (ảnh bìa TikTok rõ đẹp)
        tokens = {}
        init_pos = {}
        for c_idx, val in enumerate(HOOK_INIT_R1, 1):
            p = np.array([h_xs[c_idx - 1], h_r1, 0.0])
            tokens[val] = self.seat_label(val, p, INK, font_size=30)
            init_pos[val] = p
        for c_idx, val in enumerate(HOOK_INIT_R2, 1):
            p = np.array([h_xs[c_idx - 1], h_r2, 0.0])
            tokens[val] = self.seat_label(val, p, INK, font_size=30)
            init_pos[val] = p
        token_g = VGroup(*tokens.values())

        # Vị trí đích khớp biến cố A
        target_pos = {}
        for c_idx, val in enumerate(HOOK_ROW1, 1):
            target_pos[val] = np.array([h_xs[c_idx - 1], h_r1, 0.0])
        for c_idx, val in enumerate(HOOK_ROW2, 1):
            target_pos[val] = np.array([h_xs[c_idx - 1], h_r2, 0.0])

        # Dấu nối cặp đối diện đặt sau mặt bàn (z=0) để không cắt qua số 1..5
        sum_marks = VGroup()
        for cx in h_xs:
            arr = DoubleArrow(
                [cx, h_r2 + 0.42, 0], [cx, h_r1 - 0.42, 0],
                buff=0, color=BLUE, stroke_width=2.2, tip_length=0.11,
            )
            arr.set_opacity(0.65)
            sum_marks.add(arr)
        sum_marks.set_z_index(0)

        # Thẻ 4 ý hỏi chấm ở cuối Vùng 2
        tf_chips = VGroup()
        for letter in ("a", "b", "c", "d"):
            bg_c = RoundedRectangle(
                corner_radius=0.12, width=1.42, height=0.58,
                fill_color=ANS_BG, fill_opacity=0.95, stroke_color=ANS_BORDER, stroke_width=1.8,
            )
            tx = row(M_(f"{letter})"), T("?", AMBER), size=24).move_to(bg_c)
            tf_chips.add(VGroup(bg_c, tx))
        tf_chips.arrange(RIGHT, buff=0.22).move_to([0, 0.30, 0])

        hook_q = make_inline_row(
            [T("Đúng hay Sai cho"), M_(r"\boldsymbol{a, b, c, d?}")],
            text_size=36, weight=BOLD, buff=0.16,
        ).move_to([0, -1.85, 0])
        hook_sub = make_inline_row(
            [T("Thử đoán nhanh ý sai trước khi xem lời giải.", TEXT_SUB)], text_size=23
        ).next_to(hook_q, DOWN, buff=0.32)

        self.assert_layout_safe(VGroup(stage, r1_tag, r2_tag, token_g, tf_chips), "vung2", "hook_stage")
        self.assert_layout_safe(VGroup(hook_q, hook_sub), "vung3", "hook_text")

        self.add(stage, r1_tag, r2_tag, token_g)

        move_anims = [tokens[v].animate.move_to(target_pos[v]) for v in range(1, 11)]
        col_hi = [
            h_seats[(1, 1)].animate.set_fill(BLUE_FILL, 0.40).set_stroke(BLUE, 2.4),
            h_seats[(2, 1)].animate.set_fill(BLUE_FILL, 0.40).set_stroke(BLUE, 2.4),
            h_seats[(1, 2)].animate.set_fill(ORANGE_FILL, 0.35).set_stroke(ORANGE, 2.2),
            h_seats[(2, 2)].animate.set_fill(ORANGE_FILL, 0.35).set_stroke(ORANGE, 2.2),
        ]

        self.speak(
            "s1_0",
            Succession(
                AnimationGroup(*move_anims, run_time=1.35, rate_func=smooth),
                AnimationGroup(FadeIn(sum_marks), *col_hi, run_time=0.55),
                AnimationGroup(
                    LaggedStart(*[FadeIn(ch, scale=0.88) for ch in tf_chips], lag_ratio=0.14),
                    smooth_write(hook_q),
                    smooth_reveal(hook_sub),
                    run_time=0.85,
                ),
            ),
            pause=0.32,
            max_anim=2.9,
        )
        self.mark_qa("hoi1_hook")

        mini = VGroup(stage, token_g)
        extra = VGroup(r1_tag, r2_tag, sum_marks, tf_chips, hook_q, hook_sub)
        return mini, extra

    # ------------------------------------------------------------------ #
    @staticmethod
    def layout_page(paragraphs, gaps, top_y=None):
        top = (Z2_STAGE[1] - 0.14) if top_y is None else top_y
        for para, gap in zip(paragraphs, gaps):
            para.shift([0, top - para.get_top()[1], 0])
            top = para.get_bottom()[1] - gap
        return VGroup(*paragraphs)

    @staticmethod
    def focus_page(page, keep):
        return AnimationGroup(*[
            para.animate.set_opacity(1.0 if any(para is k for k in keep) else 0.28)
            for para in page
        ])

    # ------------------------------------------------------------------ #
    def construct(self):
        mini, hook_extra = self.cold_open()

        title = make_title(r"Xếp $10$ học sinh")
        step = make_step_label("Đề bài · trang 1/2")
        mini_target = mini.copy().scale(0.68 / mini.height).move_to([3.05, 6.48, 0])
        for mob in mini_target[0][2]:
            mob.set_stroke(width=0.9)
        mini_target[0][0].set_stroke(width=0.9)
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.25:
            raise ValueError("hình thu nhỏ đè tiêu đề")
        if mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.08:
            raise ValueError("hình thu nhỏ đè huy hiệu")
        if mini_target.get_right()[0] > SAFE_X:
            raise ValueError("hình thu nhỏ tràn lề phải")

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
        sz, pt = 27, 0.56
        p1 = make_paragraph(
            [
                ("b", "Câu 4."),
                T("Trước kỳ thi học sinh giỏi, nhà trường tổ chức buổi gặp mặt"),
                M_("10"),
                T("em học sinh trong đội tuyển. Biết các em có số thứ tự trong danh sách được đánh số tăng dần và lập thành một cấp số cộng"),
                M_(r"u_1, u_2, \dots, u_{10}"),
                T("(với công sai"),
                M_("d > 0"),
                T(")."),
            ],
            text_size=sz, pitch=pt,
        )
        p2 = make_paragraph(
            [
                T("Ban tổ chức xếp ngẫu nhiên"),
                M_("10"),
                T("em ngồi vào hai dãy bàn đối diện nhau (dãy"),
                M_("1"),
                T("và dãy"),
                M_("2"),
                T("), mỗi dãy có"),
                M_("5"),
                T("ghế được đánh số từ"),
                M_("1"),
                T("đến"),
                M_("5"),
                T("theo thứ tự từ trái sang phải (ghế số"),
                M_("k"),
                T("của dãy"),
                M_("1"),
                T("đối diện với ghế số"),
                M_("k"),
                T("của dãy"),
                M_("2"),
                T(", mỗi ghế chỉ được ngồi một học sinh)."),
            ],
            text_size=sz, pitch=pt,
        )
        p3 = make_paragraph(
            [
                T("Gọi"),
                M_("A"),
                T("là biến cố:"),
                ("i", '"Tổng các số thứ tự của mỗi cặp học sinh ngồi đối diện nhau đều bằng nhau".'),
            ],
            text_size=sz, pitch=pt,
        )
        page1 = self.layout_page([p1, p2, p3], [0.36, 0.36, 0.0])
        self.assert_layout_safe(page1, "vung2_3", "de_trang1")

        self.speak(
            "s1_2",
            Succession(
                smooth_write(page1, lag_ratio=0.04, run_time=2.3),
                self.focus_page(page1, [p1]).set_run_time(0.35),
            ),
            pause=0.32, max_anim=2.8,
        )
        self.speak("s1_3", self.focus_page(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus_page(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_trang1")

        # Trang 2/2: 4 mệnh đề a, b, c, d
        sz2, pt2 = 26, 0.58
        p4 = make_paragraph(
            [
                ("b", "a)"),
                T("Xác suất để biến cố"),
                M_("A"),
                T("xảy ra đồng thời học sinh có số thứ tự nhỏ nhất"),
                M_("(u_1)"),
                T("và học sinh có số thứ tự lớn nhất"),
                M_("(u_{10})"),
                T("đều ngồi ở các ghế đầu bàn (tức là các ghế số"),
                M_("1"),
                T("hoặc số"),
                M_("5"),
                T("của hai dãy) bằng"),
                M_(r"\frac{2}{945}."),
            ],
            text_size=sz2, pitch=pt2,
        )
        p5 = make_paragraph(
            [
                ("b", "b)"),
                T("Xác suất để biến cố"),
                M_("A"),
                T("xảy ra, đồng thời hai học sinh"),
                M_("u_1, u_2"),
                T("không ngồi ở hai ghế kề nhau trên cùng một dãy bàn và tổng các số thứ tự của"),
                M_("5"),
                T("học sinh ngồi ở dãy"),
                M_("1"),
                T("lớn hơn tổng các số thứ tự của"),
                M_("5"),
                T("học sinh ngồi ở dãy"),
                M_("2"),
                T("bằng"),
                M_(r"\frac{2}{4725}."),
            ],
            text_size=sz2, pitch=pt2,
        )
        p6 = make_paragraph(
            [
                ("b", "c)"),
                T("Để biến cố"),
                M_("A"),
                T("xảy ra, học sinh có số thứ tự"),
                M_("u_2"),
                T("bắt buộc phải ngồi đối diện với học sinh có số thứ tự"),
                M_("u_9."),
            ],
            text_size=sz2, pitch=pt2,
        )
        p7 = make_paragraph(
            [
                ("b", "d)"),
                T("Xác suất của biến cố"),
                M_("A"),
                T("bằng"),
                M_(r"\frac{1}{945}."),
            ],
            text_size=sz2, pitch=pt2,
        )
        page2 = self.layout_page([p4, p5, p6, p7], [0.34, 0.34, 0.34, 0.0])
        self.assert_layout_safe(page2, "vung2_3", "de_trang2")

        self.speak(
            "s1_5",
            Succession(
                AnimationGroup(FadeOut(page1, shift=UP * 0.3), new_step("Đề bài · trang 2/2"), run_time=0.45),
                smooth_write(page2, lag_ratio=0.04, run_time=2.3),
                self.focus_page(page2, [p4]).set_run_time(0.35),
            ),
            pause=0.32, max_anim=3.2,
        )
        self.speak("s1_6", self.focus_page(page2, [p5]), pause=0.32)
        self.speak("s1_7", self.focus_page(page2, [p6]), pause=0.32)
        self.speak("s1_8", self.focus_page(page2, [p7]), pause=0.72)
        self.mark_qa("hoi1_de_trang2")

        # ================= HỒI 2: TÓM TẮT ĐỀ & DỰNG HÌNH =================
        seating, seats, table_rect, col_nums, row_labs = self.build_seating(
            COL_XS, ROW1_Y, TABLE_Y, ROW2_Y, show_row_labels=True
        )
        # Dãy cấp số cộng 10 học sinh phía dưới bàn (trong Vùng 2)
        seq_xs = np.linspace(-3.30, 3.30, 10)
        seq_y = 0.45
        seq_mobs = VGroup(*[
            MathTex(f"u_{{{i}}}", font_size=26, color=INK).move_to([seq_xs[i - 1], seq_y, 0])
            for i in range(1, 11)
        ])
        seq_note = row(T("Cấp số cộng tăng:"), M_("d > 0"), size=22)
        seq_note.shift([LEFT_COL_X - seq_note.get_left()[0], -0.18 - seq_note.get_center()[1], 0])

        self.assert_layout_safe(VGroup(seating, seq_mobs, seq_note), "vung2", "tom_tat_stage")

        r2_1 = row(M_("10"), T("học sinh lập cấp số cộng"), M_(r"u_1, \dots, u_{10}\;(d > 0)."))
        r2_2 = row(T("Xếp ngẫu nhiên vào"), M_("2"), T("dãy đối diện, mỗi dãy"), M_("5"), T("ghế."))
        r2_3 = row(T("Không gian mẫu:"), M_(r"n(\Omega) = 10! = 3\,628\,800.", BLUE))
        g2 = layout_left_column([r2_1, r2_2, r2_3], top_y=-1.14, buff=0.28)
        q_box = make_box(
            VGroup(
                row(T("Biến cố"), M_("A{:}"), M_("5"), T("cặp đối diện có cùng tổng."), size=25),
                row(T("Xét tính Đúng, Sai của bốn mệnh đề"), M_("a, b, c, d."), size=25),
            ).arrange(DOWN, buff=0.14),
            border_color=TEAL,
        ).move_to([0, -4.60, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat_text")
        self.assert_layout_safe(q_box, "vung3", "tom_tat_qbox")

        self.speak(
            "s2_1",
            FadeOut(page2, shift=UP * 0.3), FadeOut(mini),
            new_step("Tóm tắt đề"),
            LaggedStart(*[FadeIn(m, shift=UP * 0.08) for m in seq_mobs], lag_ratio=0.06),
            smooth_reveal(seq_note),
            smooth_write(r2_1),
            max_anim=2.2,
        )
        self.speak(
            "s2_2",
            Create(table_rect), FadeIn(col_nums),
            LaggedStart(*[Create(s) for s in seats.values()], lag_ratio=0.04),
            smooth_reveal(row_labs),
            smooth_write(r2_2), smooth_write(r2_3),
            max_anim=2.2,
        )
        self.speak("s2_3", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3 - BƯỚC 1: ĐIỀU KIỆN BIẾN CỐ A -> Ý C =================
        pin = make_pin_note([M_("A{:}"), M_("5"), T("cặp đối diện cùng tổng")])
        self.assert_layout_safe(pin, "vung2", "pin_note")

        # 5 cung nối đối xứng trên dãy u_1 .. u_10
        pair_arcs = VGroup()
        for k in range(5):
            i_l, i_r = k, 9 - k
            p_l = seq_mobs[i_l].get_bottom() + DOWN * 0.05
            p_r = seq_mobs[i_r].get_bottom() + DOWN * 0.05
            mid_y = -0.02 - 0.14 * (4 - k)
            arc = CubicBezier(
                p_l, [p_l[0], mid_y, 0], [p_r[0], mid_y, 0], p_r,
                color=BLUE if k == 1 else TEXT_SUB,
                stroke_width=2.4 if k == 1 else 1.5,
            )
            pair_arcs.add(arc)
        self.assert_layout_safe(VGroup(seq_mobs, pair_arcs), "vung2", "pair_arcs")

        # Nhãn 5 cặp cố định đặt vào 5 cột (u_1..u_5 ở Dãy 1, u_10..u_6 ở Dãy 2)
        pair_top = [1, 2, 3, 4, 5]
        pair_bot = [10, 9, 8, 7, 6]
        r1_labs = VGroup(*[
            self.seat_label(pair_top[k], seats[(1, k + 1)].get_center(), INK)
            for k in range(5)
        ])
        r2_labs = VGroup(*[
            self.seat_label(pair_bot[k], seats[(2, k + 1)].get_center(), INK)
            for k in range(5)
        ])

        s31_1 = row(T("Gọi"), M_("S"), T("là tổng chung của mỗi cặp đối diện."), size=25)
        s31_2 = row(T("Tổng"), M_("5"), T("cặp:"), M_(r"5S = \sum_{i=1}^{10} u_i = 5(u_1 + u_{10}) \Rightarrow S = u_1 + u_{10}."), size=25)
        s31_3 = row(T("Do dãy tăng ngặt,"), M_(r"u_i + u_j = u_1 + u_{10} \iff i + j = 11."), size=25)
        s31_4 = row(T("Năm cặp cố định:"), M_("(u_1,u_{10}), (u_2,u_9), (u_3,u_8), (u_4,u_7), (u_5,u_6)."), size=24)
        s31_5 = row(T("Vậy"), M_("u_2"), T("bắt buộc đối diện"), M_("u_9{:}"), T("Ý c) Đúng.", TEAL), size=26)
        g31 = layout_left_column([s31_1, s31_2, s31_3, s31_4, s31_5], top_y=-1.10, buff=0.25)
        self.assert_layout_safe(g31, "vung3", "buoc1_yc")

        self.speak(
            "s3_1",
            FadeOut(g2), FadeOut(q_box), FadeOut(seq_note),
            new_step("Bước 1 · Xét ý c"),
            smooth_reveal(pin),
            smooth_write(s31_1),
            max_anim=1.8,
        )
        self.speak("s3_2", smooth_write(s31_2), max_anim=1.8)
        self.speak(
            "s3_3",
            LaggedStart(*[Create(a) for a in pair_arcs], lag_ratio=0.14),
            smooth_write(s31_3),
            max_anim=2.0,
        )
        self.speak(
            "s3_4",
            LaggedStart(*[FadeIn(r1_labs[k], scale=0.85) for k in range(5)], lag_ratio=0.08),
            LaggedStart(*[FadeIn(r2_labs[k], scale=0.85) for k in range(5)], lag_ratio=0.08),
            seats[(1, 2)].animate.set_fill(BLUE_FILL, 0.42).set_stroke(BLUE, 2.6),
            seats[(2, 2)].animate.set_fill(BLUE_FILL, 0.42).set_stroke(BLUE, 2.6),
            r1_labs[1].animate.set_color(BLUE),
            r2_labs[1].animate.set_color(BLUE),
            smooth_write(s31_4), smooth_write(s31_5),
            pause=0.72, max_anim=2.4,
        )
        self.mark_qa("hoi3_buoc1_yc")

        # ================= HỒI 3 - BƯỚC 2: TÍNH P(A) -> Ý D =================
        # Ghi chú 5! ở phía trên Dãy 1 và mũi tên đổi chỗ 2^5 giữa hai dãy
        perm_brace = BraceBetweenPoints(
            [COL_XS[0] - SEAT_W / 2, ROW1_Y + SEAT_H / 2 + 0.08, 0],
            [COL_XS[-1] + SEAT_W / 2, ROW1_Y + SEAT_H / 2 + 0.08, 0],
            direction=UP, color=BLUE,
        )
        perm_lbl = row(M_("5!", BLUE), T("cách xếp"), M_("5"), T("cặp vào"), M_("5"), T("cột"), size=22)
        perm_lbl.next_to(perm_brace, UP, buff=0.08)

        flip_arrows = VGroup()
        for k in range(5):
            cx = COL_XS[k]
            arr = DoubleArrow(
                [cx, ROW2_Y + SEAT_H / 2 + 0.04, 0],
                [cx, ROW1_Y - SEAT_H / 2 - 0.04, 0],
                buff=0, color=BLUE, stroke_width=2.0, tip_length=0.10,
            )
            flip_arrows.add(arr)
        flip_arrows.set_z_index(0)
        flip_note = row(T("Mỗi cột có"), M_("2"), T("cách đổi chỗ hai dãy"), M_(r"\Rightarrow 2^5", BLUE), T("cách."), size=22)
        flip_note.move_to([0.52, 0.60, 0])
        self.assert_layout_safe(VGroup(perm_brace, perm_lbl, flip_arrows, flip_note), "vung2", "buoc2_stage")

        s32_1 = row(T("Xếp"), M_("5"), T("cặp cố định vào"), M_("5"), T("cột: có"), M_("5!", BLUE), T("cách."), size=26)
        s32_2 = row(T("Đổi chỗ hai bạn trong mỗi cột: có"), M_("2^5", BLUE), T("cách."), size=26)
        s32_3 = row(T("Số kết quả thuận lợi:"), M_(r"n(A) = 5! \cdot 2^5 = 120 \cdot 32 = 3840."), size=25)
        s32_4 = row(T("Xác suất:"), M_(r"P(A) = \dfrac{3840}{10!} = \dfrac{3840}{3\,628\,800} = \dfrac{1}{945}."), size=25)
        s32_5 = row(T("Đối chiếu đề bài:"), T("Ý d) Đúng.", TEAL), size=26)
        g32 = layout_left_column([s32_1, s32_2, s32_3, s32_4, s32_5], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g32, "vung3", "buoc2_yd")

        self.speak(
            "s3_5",
            FadeOut(g31), FadeOut(seq_mobs), FadeOut(pair_arcs),
            seats[(1, 2)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            seats[(2, 2)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            r1_labs[1].animate.set_color(INK),
            r2_labs[1].animate.set_color(INK),
            new_step("Bước 2 · Xét ý d"),
            Create(perm_brace), smooth_reveal(perm_lbl),
            smooth_write(s32_1),
            max_anim=2.0,
        )
        self.speak(
            "s3_6",
            LaggedStart(*[Create(a) for a in flip_arrows], lag_ratio=0.10),
            smooth_reveal(flip_note),
            smooth_write(s32_2),
            max_anim=1.8,
        )
        self.speak("s3_7", smooth_write(s32_3), max_anim=1.8)
        self.speak("s3_8", smooth_write(s32_4), smooth_write(s32_5), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi3_buoc2_yd")

        # ================= HỒI 3 - BƯỚC 3: XÉT Ý A =================
        # Đánh dấu cột 1 và cột 5 (hai ghế đầu bàn) màu cam
        end_tag1 = row(T("Đầu bàn", ORANGE), size=21).next_to(seats[(1, 1)], UP, buff=0.16)
        end_tag5 = row(T("Đầu bàn", ORANGE), size=21).next_to(seats[(1, 5)], UP, buff=0.16)
        end_note = row(T("Cặp"), M_("(u_1, u_{10})", ORANGE), T("chọn cột"), M_("1"), T("hoặc cột"), M_("5."), size=23)
        end_note.move_to([0.52, 0.60, 0])
        self.assert_layout_safe(VGroup(end_tag1, end_tag5, end_note), "vung2", "buoc3_stage")

        s33_1 = row(T("Khi"), M_("A"), T("xảy ra,"), M_("u_1"), T("và"), M_("u_{10}"), T("bắt buộc ngồi đối diện."), size=25)
        s33_2 = row(T("Chọn cột"), M_("1"), T("hoặc"), M_("5"), T("cho cặp"), M_("(u_1, u_{10}){:}"), M_("2", ORANGE), T("cách."), size=25)
        s33_3 = row(T("Đổi chỗ"), M_("u_1, u_{10}{:}"), M_("2"), T("cách; xếp"), M_("4"), T("cặp còn lại:"), M_(r"4! \cdot 2^4."), size=25)
        s33_4 = row(M_(r"n(E_a) = 2 \cdot 2 \cdot 4! \cdot 2^4 = 1536 \Rightarrow P(E_a) = \dfrac{1536}{10!} = \dfrac{2}{4725}."), size=25)
        s33_5 = row(T("Vì"), M_(r"\dfrac{2}{4725} \ne \dfrac{2}{945}{:}"), T("Ý a) Sai.", ORANGE), size=26)
        g33 = layout_left_column([s33_1, s33_2, s33_3, s33_4, s33_5], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g33, "vung3", "buoc3_ya")

        self.speak(
            "s3_9",
            FadeOut(g32), FadeOut(perm_brace), FadeOut(perm_lbl), FadeOut(flip_arrows), FadeOut(flip_note),
            new_step("Bước 3 · Xét ý a"),
            seats[(1, 1)].animate.set_fill(ORANGE_FILL, 0.42).set_stroke(ORANGE, 2.6),
            seats[(2, 1)].animate.set_fill(ORANGE_FILL, 0.42).set_stroke(ORANGE, 2.6),
            r1_labs[0].animate.set_color(ORANGE),
            r2_labs[0].animate.set_color(ORANGE),
            smooth_write(s33_1),
            max_anim=1.8,
        )
        self.speak(
            "s3_10",
            seats[(1, 5)].animate.set_fill(ORANGE_FILL, 0.20).set_stroke(ORANGE, 2.2),
            seats[(2, 5)].animate.set_fill(ORANGE_FILL, 0.20).set_stroke(ORANGE, 2.2),
            smooth_reveal(end_tag1), smooth_reveal(end_tag5), smooth_reveal(end_note),
            smooth_write(s33_2),
            max_anim=1.8,
        )
        self.speak("s3_11", smooth_write(s33_3), max_anim=1.8)
        self.speak("s3_12", smooth_write(s33_4), smooth_write(s33_5), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi3_buoc3_ya")

        # ================= HỒI 4 - BƯỚC 4: Ý B (KHÔNG KỀ NHAU) =================
        # Minh họa trạng thái bị loại: u_1, u_2 kề nhau trên Dãy 1 (cột 1 & cột 2)
        adj_brace = BraceBetweenPoints(
            [COL_XS[0] - SEAT_W / 2, ROW1_Y + SEAT_H / 2 + 0.08, 0],
            [COL_XS[1] + SEAT_W / 2, ROW1_Y + SEAT_H / 2 + 0.08, 0],
            direction=UP, color=ORANGE,
        )
        adj_lbl = row(M_("u_1, u_2", ORANGE), T("kề nhau cùng dãy (loại)", ORANGE), size=22)
        adj_lbl.next_to(adj_brace, UP, buff=0.08)
        if adj_lbl.get_left()[0] < LEFT_COL_X:
            adj_lbl.shift([LEFT_COL_X - adj_lbl.get_left()[0], 0, 0])

        adj_note = row(T("Có"), M_("4"), T("cặp cột kề:"), M_("(1,2), (2,3), (3,4), (4,5)."), size=22)
        adj_note.move_to([0.52, 0.60, 0])
        self.assert_layout_safe(VGroup(adj_brace, adj_lbl, adj_note), "vung2", "buoc4_stage")

        s41_1 = row(T("Tính phần bù trong"), M_("A{:}"), M_("u_1, u_2"), T("kề nhau cùng một dãy."), size=25)
        s41_2 = row(T("Đặt"), M_("(u_1, u_{10}), (u_2, u_9)"), T("ở"), M_("2"), T("cột kề nhau:"), M_(r"4 \cdot 2 = 8"), T("cách."), size=25)
        s41_3 = row(T("Chọn chung dãy cho"), M_("u_1, u_2{:}"), M_("2"), T("cách; xếp"), M_("3"), T("cặp kia:"), M_(r"3! \cdot 2^3."), size=25)
        s41_4 = row(T("Số cách bị loại:"), M_(r"8 \cdot 2 \cdot 3! \cdot 2^3 = 768."), size=25)
        s41_5 = row(T("Còn lại:"), M_(r"n(A \cap B) = 3840 - 768 = 3072", BLUE), T("cách."), size=26)
        g41 = layout_left_column([s41_1, s41_2, s41_3, s41_4, s41_5], top_y=-1.08, buff=0.25)
        self.assert_layout_safe(g41, "vung3", "buoc4_yb1")

        self.speak(
            "s4_1",
            FadeOut(g33), FadeOut(end_tag1), FadeOut(end_tag5), FadeOut(end_note),
            seats[(1, 5)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            seats[(2, 5)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            seats[(2, 1)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            r2_labs[0].animate.set_color(INK),
            new_step("Bước 4 · Ý b (không kề)"),
            seats[(1, 2)].animate.set_fill(ORANGE_FILL, 0.42).set_stroke(ORANGE, 2.6),
            r1_labs[1].animate.set_color(ORANGE),
            Create(adj_brace), smooth_reveal(adj_lbl),
            smooth_write(s41_1),
            max_anim=2.0,
        )
        self.speak("s4_2", smooth_reveal(adj_note), smooth_write(s41_2), max_anim=1.8)
        self.speak("s4_3", smooth_write(s41_3), max_anim=1.8)
        self.speak("s4_4", smooth_write(s41_4), smooth_write(s41_5), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi4_buoc4_yb1")

        # ================= HỒI 4 - BƯỚC 5: Ý B (S1 > S2) =================
        # Đưa u_2 xuống Dãy 2 (và u_9 lên Dãy 1) để minh họa 1 cấu hình hợp lệ không kề nhau
        s1_tag = MathTex("S_1", font_size=28, color=PURPLE).move_to([3.52, ROW1_Y, 0])
        s2_tag = MathTex("S_2", font_size=28, color=PURPLE).move_to([3.52, ROW2_Y, 0])
        swap_s12 = DoubleArrow(
            [3.52, ROW2_Y + 0.28, 0], [3.52, ROW1_Y - 0.28, 0],
            buff=0, color=PURPLE, stroke_width=2.2, tip_length=0.11,
        )
        diff_vals = [r"\pm 9d", r"\pm 7d", r"\pm 5d", r"\pm 3d", r"\pm 1d"]
        diff_mobs = VGroup(*[
            MathTex(dv, font_size=24, color=PURPLE).move_to([COL_XS[k], 0.88, 0])
            for k, dv in enumerate(diff_vals)
        ])
        diff_caption = row(T("Hiệu từng cặp đối diện đều là bội lẻ của"), M_("d.", PURPLE), size=21)
        diff_caption.move_to([0.52, 0.26, 0])
        self.assert_layout_safe(VGroup(s1_tag, s2_tag, swap_s12, diff_mobs, diff_caption), "vung2", "buoc5_stage")

        s42_1 = row(T("Hiệu hai dãy:"), M_(r"S_1 - S_2 = (\pm 9 \pm 7 \pm 5 \pm 3 \pm 1)d.", PURPLE), size=25)
        s42_2 = row(T("Tổng"), M_("5"), T("số lẻ luôn lẻ, khác"), M_("0,"), T("và"), M_(r"d > 0 \Rightarrow S_1 \ne S_2."), size=25)
        s42_3 = row(T("Đổi dãy"), M_(r"1 \leftrightarrow 2"), T("giữ nguyên"), M_(r"A \cap B,"), T("đảo chiều"), M_("S_1, S_2."), size=25)
        s42_4 = row(T("Nên đúng một nửa thỏa"), M_(r"S_1 > S_2{:}\; n(E_b) = \dfrac{3072}{2} = 1536."), size=25)
        s42_5 = row(M_(r"P(E_b) = \dfrac{1536}{10!} = \dfrac{2}{4725}{:}"), T("Ý b) Đúng.", TEAL), size=26)
        g42 = layout_left_column([s42_1, s42_2, s42_3, s42_4, s42_5], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g42, "vung3", "buoc5_yb2")

        # Hoán đổi vị trí hiển thị của u_2 và u_9 sang dạng hợp lệ không kề nhau
        p_r1_c2 = seats[(1, 2)].get_center()
        p_r2_c2 = seats[(2, 2)].get_center()
        self.speak(
            "s4_5",
            FadeOut(g41), FadeOut(adj_brace), FadeOut(adj_lbl), FadeOut(adj_note),
            seats[(1, 1)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            seats[(1, 2)].animate.set_fill(SEAT_FILL, 0.95).set_stroke(TEXT_SUB, 1.8),
            r1_labs[0].animate.set_color(INK),
            r1_labs[1].animate.set_color(INK).move_to(p_r2_c2),
            r2_labs[1].animate.move_to(p_r1_c2),
            new_step("Bước 5 · Ý b (tổng hai dãy)"),
            LaggedStart(*[FadeIn(dm, shift=UP * 0.08) for dm in diff_mobs], lag_ratio=0.10),
            smooth_reveal(diff_caption),
            smooth_write(s42_1),
            max_anim=2.2,
        )
        self.speak("s4_6", smooth_write(s42_2), max_anim=1.8)
        self.speak(
            "s4_7",
            smooth_reveal(s1_tag), smooth_reveal(s2_tag), Create(swap_s12),
            smooth_write(s42_3),
            max_anim=1.8,
        )
        self.speak("s4_8", smooth_write(s42_4), smooth_write(s42_5), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi4_buoc5_yb2")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        # Bảng tổng hợp 4 mệnh đề gọn như bảng sách in trong Vùng 2
        card_title = row(T("Tổng hợp bốn mệnh đề", TEXT_SUB), size=24)
        card_title.shift([LEFT_COL_X - card_title.get_left()[0], 4.88 - card_title.get_center()[1], 0])
        hdr_rule = Line([LEFT_COL_X, 4.54, 0], [LEFT_COL_X + MAX_ROW_W, 4.54, 0], color=HAIRLINE, stroke_width=1.4)

        summary_spec = [
            ("a)", [T("Cặp"), M_("(u_1, u_{10})"), T("ở đầu bàn:"), M_(r"P = \frac{2}{4725} \ne \frac{2}{945}")], "Sai", ORANGE),
            ("b)", [T("Không kề,"), M_(r"S_1 > S_2{:}\; P = \frac{2}{4725}")], "Đúng", TEAL),
            ("c)", [M_("u_2"), T("bắt buộc đối diện"), M_("u_9")], "Đúng", TEAL),
            ("d)", [T("Xác suất biến cố"), M_(r"A{:}\; P(A) = \frac{1}{945}")], "Đúng", TEAL),
        ]
        card_rows = VGroup()
        row_ys = [4.02, 2.94, 1.90, 0.90]
        row_rules = VGroup()
        for (lbl_id, desc_parts, verdict, vcol), ry in zip(summary_spec, row_ys):
            left_m = row(T(lbl_id, INK), *desc_parts, size=24)
            if left_m.width > 5.75:
                left_m.scale_to_fit_width(5.75)
            left_m.shift([LEFT_COL_X - left_m.get_left()[0], ry - left_m.get_center()[1], 0])
            right_m = serif(verdict, 25, vcol, weight=BOLD)
            right_m.shift([LEFT_COL_X + MAX_ROW_W - right_m.get_right()[0], ry - right_m.get_center()[1], 0])
            card_rows.add(VGroup(left_m, right_m))
            row_rules.add(Line(
                [LEFT_COL_X, ry - 0.54, 0], [LEFT_COL_X + MAX_ROW_W, ry - 0.54, 0],
                color=HAIRLINE, stroke_width=0.9,
            ))
        scorecard = VGroup(card_title, hdr_rule, card_rows, row_rules)
        self.assert_layout_safe(scorecard, "vung2", "scorecard")

        t5_1 = row(M_("1."), T("Cấp số cộng cùng tổng khóa chặt cặp"), M_("(u_i, u_{11-i})."), size=25)
        t5_2 = row(M_("2."), T('Điều kiện "không kề nhau" giải nhanh bằng phần bù.'), size=25)
        t5_3 = row(M_("3."), T("So sánh hai dãy: kiểm tính lẻ rồi chia đôi đối xứng."), size=25)
        g5 = layout_left_column([t5_1, t5_2, t5_3], top_y=-1.20, buff=0.36)
        self.assert_layout_safe(g5, "vung3", "tong_ket")

        stage_old = VGroup(seating, r1_labs, r2_labs, s1_tag, s2_tag, swap_s12, diff_mobs, diff_caption)
        self.speak(
            "s5_1",
            FadeOut(g42), FadeOut(stage_old, shift=UP * 0.2), FadeOut(pin),
            new_step("Tổng kết cách nghĩ"),
            smooth_reveal(card_title), Create(hdr_rule),
            LaggedStart(*[FadeIn(cr, shift=RIGHT * 0.12) for cr in card_rows], lag_ratio=0.14),
            FadeIn(row_rules),
            smooth_write(t5_1),
            max_anim=2.4,
        )
        self.speak(
            "s5_2",
            LaggedStart(smooth_write(t5_2), smooth_write(t5_3), lag_ratio=0.35),
            pause=0.72, max_anim=2.4,
        )
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: CHỐT ĐÁP ÁN & CTA =================
        ans_box = make_box(
            VGroup(
                row(T("Đáp án Câu 4", AMBER), size=30),
                row(T("a)"), T("Sai", ORANGE), size=30),
                row(T("b), c), d)"), T("Đúng", TEAL), size=30),
            ).arrange(DOWN, buff=0.18),
            fill_color=ANS_BG,
            border_color=ANS_BORDER,
            pad_x=0.55,
            pad_y=0.28,
        ).move_to([0, -3.20, 0])
        cta = row(T("Theo dõi Ga Toán Học để xem thêm bài hay mỗi ngày.", TEXT_SUB), size=21).move_to([0, -6.75, 0])
        self.assert_layout_safe(ans_box, "vung3", "ans_box")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak(
            "s6_1",
            FadeOut(g5),
            new_step("Đáp án"),
            smooth_reveal(ans_box),
            smooth_reveal(cta),
            pause=0.85,
        )
        self.mark_qa("hoi6_dap_an")
