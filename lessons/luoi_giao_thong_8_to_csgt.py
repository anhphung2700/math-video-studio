from manim import *
from studio_core import *
import numpy as np

# Toàn văn đề ở dạng đọc thành lời (build.py kiểm từng câu xuất hiện nguyên văn trong thoại Hồi 1)
DE_BAI = (
    "Sơ đồ một khu đô thị là lưới giao thông gồm bảy tuyến phố ngang và năm tuyến phố dọc. "
    "Cần bố trí tám tổ cảnh sát giao thông giống nhau vào các ngã tư, mỗi ngã tư tối đa một tổ. "
    "Với yêu cầu: "
    "Mỗi tuyến phố ngang và dọc đều có ít nhất một tổ trực. "
    "Mỗi tổ phải trực cùng tuyến ngang với đúng một tổ khác, hoặc trực cùng tuyến dọc với đúng một tổ khác. "
    "Gọi N là tổng số cách phân bổ. Giá trị của N chia mười là bao nhiêu?"
)

SEGMENTS = [
    # Hồi 1 - Hook & đọc nguyên văn toàn bộ đề bài
    ("s1_0", "Tám tổ cảnh sát trên lưới bảy nhân năm, có bao nhiêu cách đặt?"),
    ("s1_1", "Mình cùng đọc kỹ đề bài nhé."),
    ("s1_2", "Câu mười. Sơ đồ một khu đô thị là lưới giao thông gồm bảy tuyến phố ngang và năm tuyến phố dọc. "
             "Cần bố trí tám tổ cảnh sát giao thông giống nhau vào các ngã tư, mỗi ngã tư tối đa một tổ."),
    ("s1_3", "Với yêu cầu: Mỗi tuyến phố ngang và dọc đều có ít nhất một tổ trực. "
             "Mỗi tổ phải trực cùng tuyến ngang với đúng một tổ khác, hoặc trực cùng tuyến dọc với đúng một tổ khác."),
    ("s1_4", "Gọi N là tổng số cách phân bổ. Giá trị của N chia mười là bao nhiêu?"),

    # Hồi 2 - Tóm tắt & dựng mô hình
    ("s2_1", "Tóm tắt lại, ta có lưới gồm bảy hàng ngang và năm cột dọc, "
             "cần đặt tám tổ cảnh sát giống nhau vào các ngã tư."),
    ("s2_2", "Điều kiện thứ nhất là mỗi hàng và mỗi cột đều phải có ít nhất một tổ trực."),
    ("s2_3", "Điều kiện thứ hai: mỗi tổ phải trực cùng hàng với đúng một tổ khác, "
             "hoặc trực cùng cột với đúng một tổ khác."),
    ("s2_4", "Đặt N là tổng số cách phân bổ thỏa mãn. Đề yêu cầu tìm giá trị của N chia mười."),

    # Hồi 3 - Bước 1: Phân tích 7 hàng ngang
    ("s3_1", "Bước một, xét bảy hàng ngang. Gọi số tổ trên bảy hàng lần lượt là r một đến r bảy, "
             "mỗi số đều lớn hơn hoặc bằng một."),
    ("s3_2", "Tổng số tổ bằng tám, trong khi ta có tới bảy hàng."),
    ("s3_3", "Vì mỗi hàng đã có ít nhất một tổ, nên chỉ còn dư đúng một tổ để thêm vào một hàng. "
             "Suy ra bắt buộc có đúng một hàng chứa hai tổ, còn sáu hàng kia mỗi hàng chỉ chứa đúng một tổ."),

    # Hồi 3 - Bước 2: Phân tích 5 cột dọc
    ("s3_4", "Bước hai, xét sáu tổ nằm trên sáu hàng chỉ có một tổ. "
             "Các tổ này không trực cùng hàng với bất kỳ tổ nào khác."),
    ("s3_5", "Theo yêu cầu đề bài, cả sáu tổ này bắt buộc phải cùng cột với đúng một tổ khác, "
             "tức là cả sáu tổ đều phải nằm trên các cột có đúng hai tổ."),
    ("s3_6", "Bây giờ xét năm cột dọc có tổng bằng tám và mỗi cột ít nhất một tổ. "
             "Chỉ có ba bộ phân hoạch là bốn một một một một, ba hai một một một, và hai hai hai một một."),
    ("s3_7", "Bộ đầu không có cột nào chứa hai tổ, bộ thứ hai chỉ có một cột chứa hai tổ, đều không đủ chỗ cho sáu tổ. "
             "Vậy bộ số tổ trên năm cột bắt buộc phải là hai, hai, hai, một, một."),
    ("s3_8", "Hơn nữa, ba cột hai tổ chứa tổng cộng đúng sáu tổ, vừa khít với sáu hàng đơn. "
             "Suy ra hai tổ của hàng đôi bắt buộc phải nằm vào hai cột đơn."),

    # Hồi 4 - Bước 3: Đếm số cách phân bổ
    ("s4_1", "Bước ba, cấu trúc đã khóa chặt, ta đếm theo ba công đoạn độc lập."),
    ("s4_2", "Công đoạn một: chọn một trong bảy hàng làm hàng đôi, có C một của bảy bằng bảy cách."),
    ("s4_3", "Công đoạn hai: chọn hai trong năm cột làm hai cột đơn, có C hai của năm bằng mười cách. "
             "Khi đó vị trí của hai tổ trên hàng đôi được xác định duy nhất."),
    ("s4_4", "Công đoạn ba: chia sáu hàng đơn còn lại vào ba cột đôi còn lại, mỗi cột nhận hai hàng. "
             "Số cách là C hai của sáu nhân C hai của bốn nhân C hai của hai, bằng mười lăm nhân sáu nhân một, bằng chín mươi cách."),
    ("s4_5", "Theo quy tắc nhân, tổng số cách phân bổ là N bằng bảy nhân mười nhân chín mươi, bằng sáu nghìn ba trăm."),
    ("s4_6", "Từ đó suy ra giá trị cần tìm N chia mười bằng sáu trăm ba mươi."),

    # Hồi 5 - Tổng kết khung tư duy
    ("s5_1", "Tóm gọn khung tư duy cho bài toán phân bổ trên lưới này."),
    ("s5_2", "Đầu tiên, dùng tổng số phần tử theo hàng và theo cột để liệt kê các bộ phân hoạch có thể."),
    ("s5_3", "Tiếp theo, bám vào nhóm bị ràng buộc chặt nhất là sáu hàng đơn để khóa duy nhất cấu trúc, rồi đếm bằng quy tắc nhân."),

    # Hồi 6 - Đáp số & CTA
    ("s6_1", "Đáp số là sáu trăm ba mươi. Theo dõi kênh Ga Toán Học để xem thêm nhiều bài toán hay nhé."),
]

INK = TEXT_MAIN
TEXT_SZ = 27

# Tọa độ lưới chính trong Vùng 2: 7 hàng (1..7) x 5 cột (1..5)
N_ROWS, N_COLS = 7, 5
DX, DY = 1.05, 0.66
GRID_X0 = -2.15          # cột 1
GRID_Y0 = 4.50           # hàng 1

# Một cấu hình hợp lệ chuẩn dùng cho cảnh mở đầu & minh họa
# Hàng 1 chứa 2 tổ tại (1, 1) và (1, 2); 6 hàng còn lại chia đều vào cột 3, 4, 5
VALID_MAIN = [(1, 1), (1, 2), (2, 3), (3, 3), (4, 4), (5, 4), (6, 5), (7, 5)]
HOOK_VALID = [(4, 1), (4, 4), (1, 2), (2, 2), (3, 3), (5, 3), (6, 5), (7, 5)]


def _check_config(pts):
    assert len(pts) == 8 and len(set(pts)) == 8
    rows = [0] * (N_ROWS + 1)
    cols = [0] * (N_COLS + 1)
    for r, c in pts:
        assert 1 <= r <= N_ROWS and 1 <= c <= N_COLS
        rows[r] += 1
        cols[c] += 1
    assert all(rows[r] >= 1 for r in range(1, N_ROWS + 1))
    assert all(cols[c] >= 1 for c in range(1, N_COLS + 1))
    for r, c in pts:
        assert rows[r] == 2 or cols[c] == 2


_check_config(VALID_MAIN)
_check_config(HOOK_VALID)


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts):
    return make_inline_row(list(parts), text_size=TEXT_SZ)


def gpos(r, c):
    """Tọa độ ngã tư (hàng r, cột c) trên lưới chính (1-indexed)."""
    return np.array([GRID_X0 + (c - 1) * DX, GRID_Y0 - (r - 1) * DY, 0.0])


# ---- Cấu hình cảnh mở đầu (lưới bản đồ tối tương phản cao) ----
HOOK_C = np.array([0.0, 2.55, 0.0])
HDX, HDY = 1.05, 0.72
PANEL_BG = "#1E293B"
ROAD_COL = "#475569"


def hpos(r, c):
    return HOOK_C + np.array([(c - 3) * HDX, (4 - r) * HDY, 0.0])


def make_team_dot(pos, color=BLUE, radius=0.18, stroke_color="#FFFFFF"):
    outer = Circle(radius=radius, fill_color=color, fill_opacity=1.0,
                   stroke_color=stroke_color, stroke_width=2.6)
    inner = Dot(radius=0.05, color="#FFFFFF")
    g = VGroup(outer, inner).move_to(pos)
    g.set_z_index(12)
    return g


class LuoiGiaoThong8ToCsgtScene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # Cảnh mở đầu: bản đồ lưới 7x5, 8 tổ di chuyển rồi khóa vào vị trí
    # ------------------------------------------------------------------ #
    def build_hook_map(self):
        pw = (N_COLS - 1) * HDX + 1.35
        ph = (N_ROWS - 1) * HDY + 1.25
        panel = RoundedRectangle(corner_radius=0.24, width=pw, height=ph,
                                 fill_color=PANEL_BG, fill_opacity=1.0,
                                 stroke_color="#0F172A", stroke_width=2.2).move_to(HOOK_C)
        roads = VGroup()
        pad_x, pad_y = 0.34, 0.30
        for r in range(1, N_ROWS + 1):
            p1 = hpos(r, 1) + LEFT * pad_x
            p2 = hpos(r, N_COLS) + RIGHT * pad_x
            roads.add(Line(p1, p2, color=ROAD_COL, stroke_width=3.2))
        for c in range(1, N_COLS + 1):
            p1 = hpos(1, c) + UP * pad_y
            p2 = hpos(N_ROWS, c) + DOWN * pad_y
            roads.add(Line(p1, p2, color=ROAD_COL, stroke_width=3.2))
        nodes = VGroup(*[Dot(hpos(r, c), radius=0.045, color="#94A3B8")
                         for r in range(1, N_ROWS + 1) for c in range(1, N_COLS + 1)])
        return VGroup(panel, roads, nodes)

    def cold_open(self):
        hmap = self.build_hook_map()
        start_pts = [(1, 1), (2, 4), (3, 2), (4, 5), (5, 1), (6, 3), (7, 2), (2, 5)]
        mid_pts = [(2, 1), (1, 3), (4, 2), (3, 5), (6, 2), (5, 4), (7, 3), (4, 3)]
        teams = VGroup(*[
            make_team_dot(hpos(r, c), color=(BLUE if idx < 2 else ORANGE), radius=0.17)
            for idx, (r, c) in enumerate(start_pts)
        ])
        # Khung đầu tiên đã có lưới và 8 tổ (ảnh bìa TikTok)
        self.add(hmap, teams)

        # Đường nhấn 1 hàng đôi và 3 cột đôi khi khóa lại
        row_band = RoundedRectangle(
            corner_radius=0.16, width=(N_COLS - 1) * HDX + 0.56, height=0.42,
            fill_color=BLUE, fill_opacity=0.22, stroke_color=BLUE, stroke_width=2.4
        ).move_to(hpos(4, 3))
        col_bands = VGroup(*[
            RoundedRectangle(
                corner_radius=0.16, width=0.42, height=(N_ROWS - 1) * HDY + 0.50,
                fill_color=ORANGE, fill_opacity=0.20, stroke_color=ORANGE, stroke_width=2.2
            ).move_to(hpos(4, c))
            for c in (2, 3, 5)
        ])
        q_badge = VGroup(
            RoundedRectangle(corner_radius=0.16, width=1.45, height=0.72,
                             fill_color="#0F172A", fill_opacity=0.92,
                             stroke_color=ANS_BORDER, stroke_width=2.6),
            MathTex(r"N = ?", font_size=40, color=ANS_BG),
        )
        q_badge[1].move_to(q_badge[0])
        q_badge.move_to(HOOK_C + np.array([1.72, 2.05, 0.0]))
        q_badge.set_z_index(20)

        hook_q = make_inline_row(
            [T("Đặt"), M_(r"\boldsymbol{8}"), T("tổ: bao nhiêu cách?")],
            text_size=40, weight=BOLD, buff=0.14,
        ).move_to([0, -1.75, 0])
        sub = make_inline_row([T("Đoán trước khi xem lời giải.", TEXT_SUB)], text_size=26)
        sub.next_to(hook_q, DOWN, buff=0.34)
        self.assert_layout_safe(hmap, "vung2", "hook_map")
        self.assert_layout_safe(VGroup(hook_q, sub), "vung3", "hook_text")

        move1 = AnimationGroup(*[teams[i].animate.move_to(hpos(*mid_pts[i])) for i in range(8)], run_time=0.65)
        move2 = AnimationGroup(*[teams[i].animate.move_to(hpos(*HOOK_VALID[i])) for i in range(8)], run_time=0.75)

        self.speak("s1_0", Succession(
            move1,
            move2,
            AnimationGroup(FadeIn(row_band), FadeIn(col_bands), FadeIn(q_badge, scale=1.25), run_time=0.5),
            AnimationGroup(smooth_write(hook_q), run_time=0.6),
            smooth_reveal(sub, run_time=0.35),
        ), pause=0.32, max_anim=2.9)
        self.mark_qa("hoi1_hook")

        mini = VGroup(hmap, row_band, col_bands, teams, q_badge)
        return mini, VGroup(hook_q, sub)

    # ------------------------------------------------------------------ #
    # Lưới chính Vùng 2: 7 tuyến ngang x 5 tuyến dọc
    # ------------------------------------------------------------------ #
    def build_main_grid(self):
        pad_x, pad_y = 0.28, 0.24
        h_lines = VGroup()
        for r in range(1, N_ROWS + 1):
            ln = Line(gpos(r, 1) + LEFT * pad_x, gpos(r, N_COLS) + RIGHT * pad_x,
                      color="#94A3B8", stroke_width=2.2)
            h_lines.add(ln)
        v_lines = VGroup()
        for c in range(1, N_COLS + 1):
            ln = Line(gpos(1, c) + UP * pad_y, gpos(N_ROWS, c) + DOWN * pad_y,
                      color="#94A3B8", stroke_width=2.2)
            v_lines.add(ln)
        dots = VGroup(*[
            Dot(gpos(r, c), radius=0.045, color=TEXT_SUB)
            for r in range(1, N_ROWS + 1) for c in range(1, N_COLS + 1)
        ])
        row_labs = VGroup(*[
            MathTex(f"H_{r}", font_size=26, color=TEXT_SUB).move_to(gpos(r, 1) + LEFT * 0.72)
            for r in range(1, N_ROWS + 1)
        ])
        col_labs = VGroup(*[
            MathTex(f"C_{c}", font_size=26, color=TEXT_SUB).move_to(gpos(1, c) + UP * 0.56)
            for c in range(1, N_COLS + 1)
        ])
        return VGroup(h_lines, v_lines, dots), row_labs, col_labs

    @staticmethod
    def row_highlight(r, color=BLUE, opacity=0.18):
        rect = RoundedRectangle(
            corner_radius=0.14, width=(N_COLS - 1) * DX + 0.68, height=0.44,
            fill_color=color, fill_opacity=opacity, stroke_color=color, stroke_width=2.0,
        ).move_to(gpos(r, 3))
        rect.set_z_index(2)
        return rect

    @staticmethod
    def col_highlight(c, color=ORANGE, opacity=0.18):
        rect = RoundedRectangle(
            corner_radius=0.14, width=0.48, height=(N_ROWS - 1) * DY + 0.58,
            fill_color=color, fill_opacity=opacity, stroke_color=color, stroke_width=2.0,
        ).move_to(gpos(4, c))
        rect.set_z_index(2)
        return rect

    @staticmethod
    def count_badge(val, pos, color=TEXT_SUB, fill="#FFFFFF"):
        bg = RoundedRectangle(
            corner_radius=0.10, width=0.44, height=0.38,
            fill_color=fill, fill_opacity=0.95, stroke_color=color, stroke_width=1.8,
        ).move_to(pos)
        tx = MathTex(str(val), font_size=26, color=color).move_to(pos)
        g = VGroup(bg, tx)
        g.set_z_index(10)
        return g

    # ------------------------------------------------------------------ #
    # Trang đề bài Hồi 1
    # ------------------------------------------------------------------ #
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.16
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
    def construct(self):
        mini, hook_text = self.cold_open()
        title = make_title(r"Lưới giao thông $7 \times 5$")
        step = make_step_label("Đề bài")
        mini_target = mini.copy().scale(0.84 / mini.height).move_to([3.32, 6.52, 0])
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.25:
            raise ValueError("hình thu nhỏ đè tiêu đề")
        if mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.06:
            raise ValueError("hình thu nhỏ đè huy hiệu")
        self.speak("s1_1", FadeOut(hook_text, shift=DOWN * 0.2),
                   Transform(mini, mini_target), smooth_write(title), smooth_reveal(step),
                   pause=0.32, max_anim=1.7)

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), FadeIn(step, shift=UP * 0.08))

        # ================= HỒI 1: ĐỌC NGUYÊN VĂN ĐỀ BÀI =================
        sz, pt = 28, 0.58
        p1 = make_paragraph([
            ("b", "Câu 10."),
            T("Sơ đồ một khu đô thị là lưới giao thông gồm"), M_("7"),
            T("tuyến phố ngang và"), M_("5"),
            T("tuyến phố dọc. Cần bố trí"), M_("8"),
            T("tổ cảnh sát giao thông giống nhau vào các ngã tư (mỗi ngã tư tối đa"),
            M_("1"), T("tổ)."),
        ], text_size=sz, pitch=pt)
        p2 = make_paragraph([
            T("Với yêu cầu:"), ("br",),
            T("Mỗi tuyến phố ngang và dọc đều có ít nhất"), M_("1"),
            T("tổ trực. Mỗi tổ phải trực cùng tuyến ngang với đúng"), M_("1"),
            T("tổ khác, hoặc trực cùng tuyến dọc với đúng"), M_("1"), T("tổ khác."),
        ], text_size=sz, pitch=pt)
        p3 = make_paragraph([
            T("Gọi"), M_("N"), T("là tổng số cách phân bổ."), ("br",),
            T("Giá trị của"), M_(r"\frac{N}{10}"), T("là bao nhiêu?"),
        ], text_size=sz, pitch=pt)

        page1 = self.page([p1, p2, p3], [0.42, 0.42, 0])
        self.assert_layout_safe(page1, "vung2_3", "de_bai")

        self.speak("s1_2", Succession(
            Write(page1, lag_ratio=0.04, run_time=2.2),
            self.focus(page1, [p1]).set_run_time(0.35),
        ), pause=0.32, max_anim=2.6)
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT & DỰNG LƯỚI =================
        grid, row_labs, col_labs = self.build_main_grid()
        self.assert_layout_safe(VGroup(grid, row_labs, col_labs), "vung2", "luoi_chinh")

        s2_r1 = row(T("Lưới"), M_("7"), T("hàng ngang,"), M_("5"), T("cột dọc; đặt"), M_("8"), T("tổ giống nhau."))
        s2_r2 = row(T("Mỗi hàng và mỗi cột đều có ít nhất"), M_("1"), T("tổ trực."))
        s2_r3 = row(T("Mỗi tổ nằm trên hàng"), M_("2"), T("tổ hoặc cột"), M_("2"), T("tổ."))
        g2 = layout_left_column([s2_r1, s2_r2, s2_r3], top_y=-1.15, buff=0.32)
        q_box = make_box(
            row(T("Tính tổng số cách"), M_("N,"), T("suy ra"), M_(r"\dfrac{N}{10}", TEAL)),
            border_color=TEAL,
        ).move_to([0, -4.60, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        # Minh họa nhanh 1 cặp ngang và 1 cặp dọc trên lưới
        demo_h = VGroup(make_team_dot(gpos(2, 1), BLUE), make_team_dot(gpos(2, 2), BLUE))
        demo_v = VGroup(make_team_dot(gpos(4, 4), ORANGE), make_team_dot(gpos(6, 4), ORANGE))

        self.speak("s2_1", FadeOut(page1, shift=UP * 0.3), FadeOut(mini), new_step("Tóm tắt đề"),
                   LaggedStart(Create(grid, lag_ratio=0.05), Write(row_labs), Write(col_labs), lag_ratio=0.3),
                   smooth_write(s2_r1), max_anim=2.2)
        self.speak("s2_2", smooth_write(s2_r2), max_anim=1.4)
        self.speak("s2_3", smooth_write(s2_r3), FadeIn(demo_h, scale=0.8), FadeIn(demo_v, scale=0.8), max_anim=1.6)
        self.speak("s2_4", FadeIn(q_box, shift=UP * 0.1), FadeOut(demo_h), FadeOut(demo_v), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= HỒI 3 · BƯỚC 1: PHÂN TÍCH 7 HÀNG NGANG =================
        pin = make_pin_note([T("Mỗi hàng, cột"), M_(r"\ge 1"), T("tổ")])
        self.assert_layout_safe(pin, "vung2", "pin")

        b1_1 = row(T("Gọi số tổ trên"), M_("7"), T("hàng là"), M_(r"r_1, r_2, \dots, r_7 \ge 1."))
        b1_2 = row(T("Tổng số tổ là"), M_(r"r_1 + r_2 + \dots + r_7 = 8."))
        b1_3 = row(T("Chỉ dư"), M_("1"), T("tổ nên bộ số tổ là"), M_(r"(2,1,1,1,1,1,1).", BLUE))
        b1_4 = row(T("Có đúng"), M_("1", BLUE), T("hàng đôi và"), M_("6"), T("hàng đơn."))
        g31 = layout_left_column([b1_1, b1_2, b1_3, b1_4], top_y=-1.15, buff=0.34)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        # Nhãn số tổ từng hàng ở lề phải lưới
        row_badges = VGroup()
        for r in range(1, N_ROWS + 1):
            val = 2 if r == 1 else 1
            col = BLUE if r == 1 else TEXT_SUB
            fill = "#EFF6FF" if r == 1 else "#FFFFFF"
            row_badges.add(self.count_badge(val, gpos(r, N_COLS) + RIGHT * 0.72, color=col, fill=fill))
        self.assert_layout_safe(row_badges, "vung2", "row_badges")
        hl_row1 = self.row_highlight(1, color=BLUE, opacity=0.18)

        self.speak("s3_1", FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08),
                   new_step("Bước 1 · Xét 7 hàng"), smooth_reveal(pin),
                   smooth_write(b1_1), max_anim=1.7)
        self.speak("s3_2", smooth_write(b1_2), max_anim=1.4)
        self.speak("s3_3", Succession(
            AnimationGroup(smooth_write(b1_3), FadeIn(hl_row1),
                           LaggedStart(*[FadeIn(b, scale=0.85) for b in row_badges], lag_ratio=0.1),
                           run_time=1.3),
            smooth_write(b1_4, run_time=0.8),
        ), pause=0.72, max_anim=2.4)
        self.mark_qa("hoi3_buoc1_hang")

        # ================= HỒI 3 · BƯỚC 2: PHÂN TÍCH 5 CỘT DỌC =================
        b2_1 = row(M_("6", ORANGE), T("tổ ở"), M_("6"), T("hàng đơn không cùng hàng với tổ nào."))
        b2_2 = row(T("Nên cả"), M_("6", ORANGE), T("tổ buộc nằm trên các cột có đúng"), M_("2", ORANGE), T("tổ."))
        b2_3 = row(T("Chia"), M_("8"), T("vào"), M_("5"), T("cột:"), M_(r"(4,1,1,1,1), (3,2,1,1,1), (2,2,2,1,1)."))
        b2_4 = row(T("Chỉ bộ"), M_(r"(2,2,2,1,1)", ORANGE), T("đủ chứa"), M_("6", ORANGE), T("tổ trên cột đôi."))
        b2_5 = row(T("Suy ra"), M_("2", BLUE), T("tổ của hàng đôi nằm vào"), M_("2", BLUE), T("cột đơn."))
        g32 = layout_left_column([b2_1, b2_2, b2_3, b2_4, b2_5], top_y=-1.10, buff=0.28)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        # Nhấn 6 hàng đơn tạm thời bằng màu cam nhạt ở nhãn badge
        single_row_badges = VGroup(*[row_badges[i] for i in range(1, N_ROWS)])
        col_badges = VGroup()
        col_vals = [1, 1, 2, 2, 2]
        for c, val in enumerate(col_vals, 1):
            col = ORANGE if val == 2 else BLUE
            fill = "#FFF7ED" if val == 2 else "#EFF6FF"
            col_badges.add(self.count_badge(val, gpos(N_ROWS, c) + DOWN * 0.56, color=col, fill=fill))
        self.assert_layout_safe(col_badges, "vung2", "col_badges")

        hl_cols_2 = VGroup(*[self.col_highlight(c, color=ORANGE, opacity=0.16) for c in (3, 4, 5)])
        hl_cols_1 = VGroup(*[self.col_highlight(c, color=BLUE, opacity=0.11) for c in (1, 2)])

        blue_teams = VGroup(make_team_dot(gpos(1, 1), BLUE), make_team_dot(gpos(1, 2), BLUE))
        orange_teams = VGroup(*[
            make_team_dot(gpos(r, c), ORANGE)
            for (r, c) in [(2, 3), (3, 3), (4, 4), (5, 4), (6, 5), (7, 5)]
        ])

        self.speak("s3_4", FadeOut(g31, shift=UP * 0.08), new_step("Bước 2 · Xét 5 cột"),
                   smooth_write(b2_1),
                   AnimationGroup(*[b[0].animate.set_stroke(ORANGE) for b in single_row_badges],
                                  *[b[1].animate.set_color(ORANGE) for b in single_row_badges]),
                   max_anim=1.6)
        self.speak("s3_5", smooth_write(b2_2), max_anim=1.5)
        self.speak("s3_6", smooth_write(b2_3), max_anim=1.6)
        self.speak("s3_7", smooth_write(b2_4),
                   LaggedStart(*[FadeIn(b, scale=0.85) for b in col_badges], lag_ratio=0.12),
                   FadeIn(hl_cols_2), max_anim=2.0)
        self.speak("s3_8", smooth_write(b2_5), FadeIn(hl_cols_1),
                   LaggedStart(*[FadeIn(d, scale=0.7) for d in orange_teams], lag_ratio=0.1),
                   LaggedStart(*[FadeIn(d, scale=0.7) for d in blue_teams], lag_ratio=0.2),
                   pause=0.72, max_anim=2.2)
        self.mark_qa("hoi3_buoc2_cot")

        # ================= HỒI 4 · BƯỚC 3: ĐẾM SỐ CÁCH =================
        c1 = row(T("Chọn"), M_("1", BLUE), T("hàng đôi:"), M_(r"C_7^1 = 7", BLUE), T("cách."))
        c2 = row(T("Chọn"), M_("2", BLUE), T("cột đơn:"), M_(r"C_5^2 = 10", BLUE), T("cách (cố định"), M_("2"), T("tổ)."))
        c3 = row(T("Chia"), M_("6", ORANGE), T("hàng đơn vào"), M_("3", ORANGE), T("cột đôi:"),
                 M_(r"C_6^2 C_4^2 C_2^2 = 90", ORANGE), T("cách."))
        c4 = row(T("Tổng số cách:"), M_(r"N = 7 \cdot 10 \cdot 90 = 6300."))
        c5 = row(T("Giá trị cần tìm:"), M_(r"\dfrac{N}{10} = \dfrac{6300}{10} = 630.", TEAL))
        g4 = layout_left_column([c1, c2, c3, c4, c5], top_y=-1.10, buff=0.28)
        self.assert_layout_safe(g4, "vung3", "buoc3_dem")

        self.speak("s4_1", FadeOut(g32, shift=UP * 0.08), new_step("Bước 3 · Đếm số cách"),
                   max_anim=1.0)
        self.speak("s4_2", smooth_write(c1), pulse(hl_row1), max_anim=1.6)
        self.speak("s4_3", smooth_write(c2), pulse(hl_cols_1), pulse(blue_teams), max_anim=1.8)
        self.speak("s4_4", smooth_write(c3),
                   LaggedStart(pulse(hl_cols_2[0]), pulse(hl_cols_2[1]), pulse(hl_cols_2[2]), lag_ratio=0.35),
                   max_anim=2.2)
        self.speak("s4_5", smooth_write(c4), max_anim=1.5)
        self.speak("s4_6", smooth_write(c5), pause=0.72, max_anim=1.5)
        self.mark_qa("hoi4_buoc3_dem")

        # ================= HỒI 5: TỔNG KẾT KHUNG TƯ DUY =================
        k1 = row(T("Cách nghĩ chung cho bài toán phân bổ trên lưới:"))
        k2 = row(M_("1."), T("Lập tổng theo hàng, cột để tìm bộ phân hoạch."))
        k3 = row(M_("2."), T("Bám nhóm bị ép chặt nhất"), M_("(6"), T("hàng đơn) để khóa cấu trúc."))
        k4 = row(M_("3."), T("Chia công đoạn độc lập và dùng quy tắc nhân."))
        g5 = layout_left_column([k1, k2, k3, k4], top_y=-1.18, buff=0.34)
        self.assert_layout_safe(g5, "vung3", "tong_ket")

        self.speak("s5_1", FadeOut(g4, shift=UP * 0.08), new_step("Tổng kết tư duy"),
                   smooth_write(k1), max_anim=1.2)
        self.speak("s5_2", smooth_write(k2), max_anim=1.4)
        self.speak("s5_3", smooth_write(k3), smooth_write(k4), pause=0.72, max_anim=2.0)
        self.mark_qa("hoi5_tong_ket")

        # ================= HỒI 6: ĐÁP SỐ & CTA =================
        ans = make_box(
            row(T("Đáp số:", ANS_BORDER), M_(r"\dfrac{N}{10} = 630")),
            fill_color=ANS_BG, border_color=ANS_BORDER,
        ).move_to([0, -3.10, 0])
        cta = row(T("Theo dõi Ga Toán Học để ôn thi mỗi ngày.", TEXT_SUB)).move_to([0, -6.80, 0])
        self.assert_layout_safe(ans, "vung3", "ans")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak("s6_1", FadeOut(g5, shift=UP * 0.08), new_step("Đáp số"),
                   FadeIn(ans, shift=UP * 0.12), smooth_reveal(cta), pause=0.85)
        self.mark_qa("hoi6_dap_so")
