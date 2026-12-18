from manim import *
from studio_core import *
import math
import numpy as np

# Toàn văn đề ở dạng đọc thành lời (build.py kiểm từng câu xuất hiện nguyên văn trong thoại Hồi 1)
DE_BAI = (
    "Một tuyến tàu lượn siêu tốc nối ga A với ga B, cả hai ga đều nằm ở độ cao không, mặt đất. "
    "Tuyến đường gồm mười sáu nhịp ray liên tiếp; khi đi từ A đến B, mỗi nhịp đi lên hoặc đi xuống đúng một đơn vị độ cao, "
    "với bề rộng theo phương ngang là một đơn vị, và toàn bộ tuyến đường không bao giờ hạ thấp hơn mặt đất. "
    "Thiết kế của tuyến đường cần thỏa mãn: "
    "Có đúng bốn đỉnh dốc, vị trí chuyển từ đi lên sang đi xuống. "
    "Ngay sau mỗi đỉnh dốc là một đoạn đổ dốc gồm các nhịp đi xuống liên tiếp cho đến khi chuyển sang đi lên hoặc về tới ga B. "
    "Trên mỗi đoạn đổ dốc, người ta chọn đúng một nhịp để lắp cảm biến giảm tốc. "
    "Hỏi có bao nhiêu phương án thiết kế thỏa mãn? "
    "Hai phương án khác nhau về hình dạng đường ray hoặc vị trí lắp cảm biến được tính là khác nhau."
)

SEGMENTS = [
    # Hồi 1 - Hook 3s & đọc nguyên văn toàn bộ đề
    ("s1_0", "Mười sáu nhịp ray, bốn đỉnh dốc, bạn đoán có bao nhiêu cách thiết kế?"),
    ("s1_1", "Đề có hai điều kiện, mình cùng đọc kỹ nhé."),
    ("s1_2", "Câu một. Một tuyến tàu lượn siêu tốc nối ga A với ga B, cả hai ga đều nằm ở độ cao không, mặt đất. "
             "Tuyến đường gồm mười sáu nhịp ray liên tiếp; khi đi từ A đến B, mỗi nhịp đi lên hoặc đi xuống đúng một đơn vị độ cao, "
             "với bề rộng theo phương ngang là một đơn vị, và toàn bộ tuyến đường không bao giờ hạ thấp hơn mặt đất."),
    ("s1_3", "Thiết kế của tuyến đường cần thỏa mãn:"),
    ("s1_4", "Điều kiện thứ nhất. Có đúng bốn đỉnh dốc, vị trí chuyển từ đi lên sang đi xuống."),
    ("s1_5", "Điều kiện thứ hai. Ngay sau mỗi đỉnh dốc là một đoạn đổ dốc gồm các nhịp đi xuống liên tiếp cho đến khi chuyển sang đi lên hoặc về tới ga B. "
             "Trên mỗi đoạn đổ dốc, người ta chọn đúng một nhịp để lắp cảm biến giảm tốc."),
    ("s1_6", "Hỏi có bao nhiêu phương án thiết kế thỏa mãn? "
             "Hai phương án khác nhau về hình dạng đường ray hoặc vị trí lắp cảm biến được tính là khác nhau."),

    # Hồi 2 - Tóm tắt & dựng hình
    ("s2_1", "Tóm tắt lại. Tuyến đường nối hai ga cùng ở độ cao không bằng mười sáu nhịp ray, nên có đúng tám nhịp lên và tám nhịp xuống."),
    ("s2_2", "Toàn bộ tuyến đường luôn có độ cao lớn hơn hoặc bằng không, và có đúng bốn đỉnh dốc."),
    ("s2_3", "Trên mỗi đoạn đổ dốc ngay sau đỉnh, ta chọn đúng một nhịp để gắn cảm biến giảm tốc."),
    ("s2_4", "Bài toán hỏi có tất cả bao nhiêu phương án thiết kế thỏa mãn."),

    # Hồi 3 - Bước 1: Mã hóa 4 khối và vị trí cảm biến
    ("s3_1", "Bước một, chia tuyến đường thành bốn khối. Vì không đi xuống dưới mặt đất, nhịp đầu tiên phải đi lên và nhịp cuối cùng phải đi xuống."),
    ("s3_2", "Bốn đỉnh dốc chia tuyến đường thành bốn cặp lên xuống liên tiếp, có độ dài u i và đê i đều ít nhất bằng một, mỗi tổng bằng tám."),
    ("s3_3", "Điều kiện không thấp hơn mặt đất chỉ cần kiểm tra tại các chân dốc: mọi tổng riêng của u i trừ đê i đều lớn hơn hoặc bằng không."),
    ("s3_4", "Trên mỗi đoạn đổ dốc đê i, việc chọn một cảm biến tách đoạn đó thành a i nhịp trước và bê i nhịp sau. Vậy tổng tám số không âm này bằng tám trừ bốn, bằng bốn."),

    # Bước 2: Tăng 1 nhịp lên ở khối đầu
    ("s3_5", "Bước hai, ta dùng mẹo thêm đúng một nhịp đi lên vào đầu khối thứ nhất, đặt u phẩy một bằng u một cộng một."),
    ("s3_6", "Khi đó cả tuyến đường được nâng cao thêm một đơn vị: tổng bốn đoạn đi lên thành chín, còn mọi tổng riêng trở thành dương hẳn."),
    ("s3_7", "Ngược lại, từ tổng riêng đầu tiên dương, ta có u phẩy một lớn hơn đê một, nên lớn hơn hoặc bằng hai. Trừ đi một vẫn cho u một ít nhất bằng một, nên hai bài toán đếm hoàn toàn tương đương."),

    # Bước 3: Đếm không ràng buộc bằng chia kẹo Euler
    ("s3_8", "Bước ba, tạm bỏ điều kiện mặt đất và đếm toàn bộ tập T các bộ hợp lệ về tổng."),
    ("s3_9", "Chọn bốn số nguyên dương u phẩy có tổng bằng chín: đặt ba vách ngăn vào tám khe giữa chín chấm tròn, có tổ hợp chập ba của tám bằng năm mươi sáu cách."),
    ("s3_10", "Chọn tám số nguyên không âm a i, bê i có tổng bằng bốn: xếp bốn chấm tròn và bảy vách ngăn vào mười một vị trí, có tổ hợp chập bốn của mười một bằng ba trăm ba mươi cách."),
    ("s3_11", "Hai lựa chọn này độc lập nhau, nên tập T có năm mươi sáu nhân ba trăm ba mươi, bằng mười tám nghìn bốn trăm tám mươi bộ."),

    # Bước 4: Phép dịch vòng (Bổ đề Raney)
    ("s3_12", "Bước bốn, lọc lại các bộ có mọi tổng riêng đều dương bằng phép dịch vòng. Đặt y i bằng u phẩy i trừ đê i, ta có tổng bốn số y i bằng chín trừ tám, bằng một."),
    ("s3_13", "Với mỗi bộ trong T, xét bốn phép dịch vòng. Chúng luôn đôi một khác nhau, vì nếu tuần hoàn thì tổng bằng một phải chia hết cho hai hoặc bốn, vô lý."),
    ("s3_14", "Vẽ đường gấp khúc các tổng riêng và kéo dài tuần hoàn. Chọn chỉ số r lớn nhất đạt giá trị nhỏ nhất trong bốn điểm đầu."),
    ("s3_15", "Khi cắt và bắt đầu ngay sau vị trí r, toàn bộ bốn bước tiếp theo nằm hoàn toàn phía trên mức cực tiểu. Vì vậy trong bốn phép dịch vòng luôn có đúng một phép thỏa mãn."),

    # Hồi 4 - Tính kết quả cuối cùng
    ("s4_1", "Do đó, số phương án thiết kế bằng đúng một phần tư số phần tử của tập T."),
    ("s4_2", "Thay số: một phần tư nhân năm mươi sáu nhân ba trăm ba mươi, bằng mười bốn nhân ba trăm ba mươi, bằng bốn nghìn sáu trăm hai mươi phương án."),

    # Hồi 5 - Tổng kết khung tư duy
    ("s5_1", "Khung tư duy dùng lại cho dạng bài này gồm ba ý. Thứ nhất, tách tuyến đường thành các khối lên xuống và mã hóa điểm chọn bằng chia kẹo Euler."),
    ("s5_2", "Thứ hai, cộng thêm một vào khối đầu để tổng chênh lệch bằng một. Thứ ba, dùng phép dịch vòng của bổ đề Raney để chia đều cho số đỉnh."),

    # Hồi 6 - Chốt đáp án & CTA
    ("s6_1", "Đáp số là bốn nghìn sáu trăm hai mươi phương án. Hãy theo dõi kênh Ga Toán Học để xem thêm nhiều bài toán tư duy nhé."),
]

# ---- Tham số toán học & kiểm chứng ----
U_EX = [3, 1, 2, 2]
D_EX = [2, 2, 1, 3]
SENSOR_EX = [1, 1, 0, 1]  # chỉ số 0-based của nhịp lắp cảm biến trong mỗi đoạn đổ dốc

assert len(U_EX) == 4 and len(D_EX) == 4
assert sum(U_EX) == 8 and sum(D_EX) == 8
assert all(sum(U_EX[:m]) >= sum(D_EX[:m]) for m in range(1, 5))
assert all(0 <= s < d for s, d in zip(SENSOR_EX, D_EX))

U_SHIFT = [U_EX[0] + 1] + U_EX[1:]
Y_EX = [u - d for u, d in zip(U_SHIFT, D_EX)]  # [2, -1, 1, -1]
assert sum(Y_EX) == 1 and all(sum(Y_EX[:m]) > 0 for m in range(1, 5))

# Dãy minh họa dịch vòng: dịch trái 1 vị trí từ Y_EX -> [-1, 1, -1, 2]
Y_DEMO = [-1, 1, -1, 2]
S_DEMO = [0]
for idx in range(7):
    S_DEMO.append(S_DEMO[-1] + Y_DEMO[idx % 4])
assert S_DEMO == [0, -1, 0, -1, 1, 0, 1, 0]
assert min(S_DEMO[:4]) == -1 and S_DEMO[3] == -1
assert all(S_DEMO[3 + m] - S_DEMO[3] > 0 for m in range(1, 5))
assert math.comb(8, 3) * math.comb(11, 4) // 4 == 4620

INK = TEXT_MAIN
TEXT_SZ = 27
PANEL_DARK = "#1E293B"
RAIL_UP_HOOK = "#60A5FA"
RAIL_DN_HOOK = "#FB923C"
SENSOR_HOOK = "#FBBF24"
CAR_RED = "#EF4444"


def T(s, c=INK):
    return ("t", s, c)


def M_(s, c=INK):
    return ("m", s, c)


def row(*parts, sz=TEXT_SZ):
    return make_inline_row(list(parts), text_size=sz)


def serif(s, size, color=INK, weight=NORMAL):
    return Text(s, font=SERIF_FONT, font_size=size, color=color, weight=weight)


def track_heights(u_runs, d_runs):
    """Trả về danh sách độ cao h[0..N] và danh sách nhịp (x_start, h_start, x_end, h_end, kind, block_idx, sub_idx)."""
    h = [0]
    segs = []
    x = 0
    for bi, (u, d) in enumerate(zip(u_runs, d_runs)):
        for si in range(u):
            h_next = h[-1] + 1
            segs.append((x, h[-1], x + 1, h_next, "U", bi, si))
            h.append(h_next)
            x += 1
        for si in range(d):
            h_next = h[-1] - 1
            segs.append((x, h[-1], x + 1, h_next, "D", bi, si))
            h.append(h_next)
            x += 1
    return h, segs


class TauLuonSieuTocScene(StudioMathScene):
    # ------------------------------------------------------------------ #
    # Cảnh mở đầu (Cold open): Tàu lượn siêu tốc chạy trên 16 nhịp ray
    # ------------------------------------------------------------------ #
    def build_hook_coaster(self):
        panel_c = np.array([0.0, 2.55, 0.0])
        pw, ph = 7.42, 4.10
        panel = RoundedRectangle(
            corner_radius=0.26, width=pw, height=ph,
            fill_color=PANEL_DARK, fill_opacity=1.0,
            stroke_color="#0F172A", stroke_width=2.0,
        ).move_to(panel_c)

        x0 = -3.20
        dx = 6.40 / 16.0
        y0 = panel_c[1] - 1.18
        dy = 0.64

        def pt(x, h):
            return np.array([x0 + x * dx, y0 + h * dy, 0.0])

        # Đường lưới độ cao mờ bên trong khung
        grid = VGroup()
        for lv in range(1, 4):
            grid.add(DashedLine(
                pt(0, lv) + LEFT * 0.2, pt(16, lv) + RIGHT * 0.2,
                dash_length=0.10, color="#334155", stroke_width=1.0,
            ))

        # Thanh nền mặt đất
        ground = RoundedRectangle(
            corner_radius=0.06, width=6.88, height=0.18,
            fill_color="#475569", fill_opacity=1.0, stroke_width=0,
        ).move_to([0.0, y0 - 0.10, 0.0])

        heights, segs = track_heights(U_EX, D_EX)

        # Trụ đỡ dưới các đỉnh
        struts = VGroup()
        peaks = []
        for i in range(1, len(heights) - 1):
            if heights[i] > heights[i - 1] and heights[i] > heights[i + 1]:
                peaks.append((i, heights[i]))
                p_top = pt(i, heights[i])
                p_bot = pt(i, 0)
                struts.add(Line(p_bot, p_top, color="#64748B", stroke_width=2.2))

        # Các nhịp ray (lên: xanh dương sáng, xuống: cam sáng)
        rails = VGroup()
        sensor_dots = VGroup()
        sensor_pts = []
        for x1, h1, x2, h2, kind, bi, si in segs:
            p1, p2 = pt(x1, h1), pt(x2, h2)
            col = RAIL_UP_HOOK if kind == "U" else RAIL_DN_HOOK
            rails.add(Line(p1, p2, color=col, stroke_width=5.0))
            if kind == "D" and si == SENSOR_EX[bi]:
                mid = (p1 + p2) / 2.0
                sensor_pts.append(mid)
                glow = Circle(0.14, fill_color=SENSOR_HOOK, fill_opacity=0.28, stroke_width=0).move_to(mid)
                core = Dot(mid, radius=0.075, color=SENSOR_HOOK)
                sensor_dots.add(VGroup(glow, core))

        # 4 đỉnh dốc
        peak_dots = VGroup(*[
            Dot(pt(px, ph_val), radius=0.085, fill_color="#F8FAFC", stroke_color=PANEL_DARK, stroke_width=1.5)
            for px, ph_val in peaks
        ])

        # Nhãn Ga A, Ga B trên khung tối
        ga_a = MathTex("A", font_size=30, color="#E2E8F0").next_to(pt(0, 0), DOWN + LEFT, buff=0.14).shift(RIGHT * 0.14)
        ga_b = MathTex("B", font_size=30, color="#E2E8F0").next_to(pt(16, 0), DOWN + RIGHT, buff=0.14).shift(LEFT * 0.14)
        a_dot = Dot(pt(0, 0), radius=0.07, color="#38BDF8")
        b_dot = Dot(pt(16, 0), radius=0.07, color="#38BDF8")

        # Đường Polyline để xe trượt dọc theo
        track_pts = [pt(i, heights[i]) for i in range(len(heights))]

        # Xe tàu lượn nhỏ gọn
        car_body = RoundedRectangle(
            corner_radius=0.06, width=0.34, height=0.16,
            fill_color=CAR_RED, fill_opacity=1.0, stroke_color="#FCA5A5", stroke_width=1.2,
        )
        car = VGroup(car_body)
        # Đặt xe tại nhịp đầu tiên, nghiêng theo độ dốc
        d0 = track_pts[1] - track_pts[0]
        ang0 = np.arctan2(d0[1], d0[0])
        car.rotate(ang0).move_to((track_pts[0] + track_pts[1]) / 2.0 + np.array([-np.sin(ang0), np.cos(ang0), 0]) * 0.11)

        group = VGroup(panel, grid, struts, ground, rails, peak_dots, sensor_dots, a_dot, b_dot, ga_a, ga_b, car)
        return group, car, track_pts, peak_dots, sensor_dots

    def ride_coaster(self, car, track_pts):
        """Cho xe tàu lượn trượt mượt dọc theo 16 nhịp ray từ A đến B."""
        n_segs = len(track_pts) - 1
        # Tạo bản mẫu xe nằm ngang để xoay lại sạch theo góc từng nhịp
        base_car = car.copy()
        d0 = track_pts[1] - track_pts[0]
        base_car.rotate(-np.arctan2(d0[1], d0[0]))

        def upd(mob, alpha):
            t = alpha * n_segs
            idx = min(int(t), n_segs - 1)
            frac = t - idx
            p1, p2 = track_pts[idx], track_pts[idx + 1]
            pos = p1 + frac * (p2 - p1)
            v = p2 - p1
            ang = np.arctan2(v[1], v[0])
            normal = np.array([-np.sin(ang), np.cos(ang), 0.0])
            fresh = base_car.copy().rotate(ang).move_to(pos + normal * 0.11)
            mob.become(fresh)

        return UpdateFromAlphaFunc(car, upd, rate_func=smooth)

    def cold_open(self):
        board, car, track_pts, peak_dots, sensor_dots = self.build_hook_coaster()
        self.add(board)

        hook_q = make_inline_row(
            [M_(r"\boldsymbol{16}"), T("nhịp,"), M_(r"\boldsymbol{4}"), T("đỉnh:"),
             M_(r"\boldsymbol{?}", ORANGE), T("cách")],
            text_size=40, weight=BOLD, buff=0.16,
        )
        if hook_q.width > MAX_ROW_W:
            hook_q.scale_to_fit_width(MAX_ROW_W)
        hook_q.move_to([0, -1.70, 0])
        sub = make_inline_row([T("Đoán trước khi xem lời giải.", TEXT_SUB)], text_size=26)
        sub.next_to(hook_q, DOWN, buff=0.34)
        self.assert_layout_safe(board, "vung2", "hook_coaster")
        self.assert_layout_safe(VGroup(hook_q, sub), "vung3", "hook_text")

        self.speak(
            "s1_0",
            Succession(
                self.ride_coaster(car, track_pts).set_run_time(2.0),
                AnimationGroup(
                    *[Indicate(s, color=SENSOR_HOOK, scale_factor=1.35) for s in sensor_dots],
                    smooth_write(hook_q),
                    run_time=0.65,
                ),
                smooth_reveal(sub, run_time=0.35),
            ),
            pause=0.32,
            max_anim=3.0,
        )
        self.mark_qa("hoi1_hook")
        return board, VGroup(hook_q, sub)

    # ------------------------------------------------------------------ #
    # Sơ đồ toán học tuyến tàu lượn trong Vùng 2
    # ------------------------------------------------------------------ #
    def build_math_track(self, u_runs, d_runs, sensor_idx=None, lift_one=False):
        """Dựng hình tuyến tàu lượn chuẩn sách in trong Vùng 2.

        Nếu lift_one=True: độ cao xuất phát từ 0 nhưng nhịp đầu có thêm 1 bước lên (tổng 17 nhịp).
        """
        x0 = -3.08 if not lift_one else -3.12
        n_steps = sum(u_runs) + sum(d_runs)
        dx = 6.16 / n_steps if not lift_one else 5.95 / n_steps
        y0 = 1.05
        dy = 0.70

        def pt(x, h):
            return np.array([x0 + x * dx, y0 + h * dy, 0.0])

        heights, segs = track_heights(u_runs, d_runs)
        max_h = max(heights)

        # Trục mặt đất h = 0 và lưới độ cao mờ
        ground = Line(pt(-0.28, 0), pt(n_steps + 0.28, 0), color=TEXT_MAIN, stroke_width=2.0)
        h_grid = VGroup()
        h_labels = VGroup()
        for lv in range(0, max_h + 1):
            if lv > 0:
                h_grid.add(DashedLine(
                    pt(0, lv), pt(n_steps, lv), dash_length=0.10,
                    color=HAIRLINE, stroke_width=1.1,
                ))
            h_labels.add(MathTex(str(lv), font_size=24, color=TEXT_SUB).next_to(pt(-0.28, lv), LEFT, buff=0.08))

        # Các nhịp ray
        up_lines = VGroup()
        dn_lines = VGroup()
        sensor_marks = VGroup()
        sensor_mids = []
        for x1, h1, x2, h2, kind, bi, si in segs:
            p1, p2 = pt(x1, h1), pt(x2, h2)
            if kind == "U":
                up_lines.add(Line(p1, p2, color=BLUE, stroke_width=4.0))
            else:
                ln = Line(p1, p2, color=ORANGE, stroke_width=4.0)
                dn_lines.add(ln)
                if sensor_idx is not None and si == sensor_idx[bi]:
                    mid = (p1 + p2) / 2.0
                    sensor_mids.append(mid)
                    box = Square(0.18, fill_color=TEAL, fill_opacity=1.0,
                                 stroke_color="#FFFFFF", stroke_width=1.6).move_to(mid)
                    sensor_marks.add(box)

        # Đỉnh dốc (đánh số 1..4) và chân dốc
        peak_dots = VGroup()
        peak_labels = VGroup()
        valley_xs = []
        p_idx = 0
        for i in range(1, len(heights) - 1):
            if heights[i] > heights[i - 1] and heights[i] > heights[i + 1]:
                p_idx += 1
                p = pt(i, heights[i])
                peak_dots.add(Dot(p, radius=0.07, color=INK))
                peak_labels.add(MathTex(f"P_{p_idx}", font_size=25, color=INK).next_to(p, UP, buff=0.14))
            elif heights[i] < heights[i - 1] and heights[i] < heights[i + 1]:
                valley_xs.append((i, heights[i]))

        # Đầu mút A, B
        dot_a = Dot(pt(0, 0), radius=0.075, color=INK)
        dot_b = Dot(pt(n_steps, heights[-1]), radius=0.075, color=INK)
        lab_a = MathTex("A", font_size=28, color=INK).next_to(pt(0, 0), DOWN, buff=0.16)
        b_dir = UP if lift_one else DOWN
        lab_b = MathTex("B", font_size=28, color=INK).next_to(pt(n_steps, heights[-1]), b_dir, buff=0.16)

        return {
            "pt": pt,
            "heights": heights,
            "segs": segs,
            "valley_xs": valley_xs,
            "ground": ground,
            "h_grid": h_grid,
            "h_labels": h_labels,
            "up_lines": up_lines,
            "dn_lines": dn_lines,
            "sensor_marks": sensor_marks,
            "sensor_mids": sensor_mids,
            "peak_dots": peak_dots,
            "peak_labels": peak_labels,
            "endpoints": VGroup(dot_a, dot_b, lab_a, lab_b),
            "all": VGroup(h_grid, h_labels, ground, up_lines, dn_lines,
                          peak_dots, peak_labels, sensor_marks, dot_a, dot_b, lab_a, lab_b),
        }

    # ------------------------------------------------------------------ #
    # Sơ đồ chia kẹo Euler cho Bước 3
    # ------------------------------------------------------------------ #
    def build_stars_bars(self):
        def fit(mob):
            if mob.width > MAX_ROW_W - 0.16:
                mob.scale_to_fit_width(MAX_ROW_W - 0.16)
            return mob

        # Khối trên: u'_1 + u'_2 + u'_3 + u'_4 = 9 (u'_i >= 1) -> 9 chấm xanh, 3 vách ngăn
        top_title = fit(make_inline_row(
            [T("Chọn"), M_(r"u'_1 + u'_2 + u'_3 + u'_4 = 9", BLUE), T("(nguyên dương)")],
            text_size=24, buff=0.10,
        )).move_to([0, 4.46, 0])

        n_dots = 9
        sp = 0.60
        x_start = -(n_dots - 1) * sp / 2.0
        y_top = 3.64
        dots_top = VGroup(*[
            Circle(0.15, fill_color=BLUE_FILL, fill_opacity=0.95, stroke_color=BLUE, stroke_width=2.0)
            .move_to([x_start + i * sp, y_top, 0])
            for i in range(n_dots)
        ])
        # 3 vách ngăn tạo bộ (4, 1, 2, 2): sau chấm 4, 5, 7 (0-indexed: 3.5, 4.5, 6.5)
        bar_pos = [3.5, 4.5, 6.5]
        bars_top = VGroup(*[
            Line([x_start + bp * sp, y_top - 0.32, 0], [x_start + bp * sp, y_top + 0.32, 0],
                 color=INK, stroke_width=3.2)
            for bp in bar_pos
        ])
        # Nhãn giá trị 4, 1, 2, 2 dưới các nhóm
        spans_top = [(0, 3, "u'_1=4"), (4, 4, "1"), (5, 6, "2"), (7, 8, "2")]
        labs_top = VGroup(*[
            MathTex(lbl, font_size=25, color=BLUE).move_to([x_start + (a + b) / 2.0 * sp, y_top - 0.50, 0])
            for a, b, lbl in spans_top
        ])
        note_top = fit(make_inline_row(
            [M_("8"), T("khe giữa"), M_("9"), T("chấm, đặt"), M_("3"), T("vách"),
             M_(r"\Rightarrow \binom{8}{3} = 56", BLUE)],
            text_size=22, buff=0.09,
        )).move_to([0, 2.58, 0])

        sep = Line([-3.4, 2.02, 0], [3.4, 2.02, 0], color=HAIRLINE, stroke_width=1.2)

        # Khối dưới: a_1 + b_1 + ... + a_4 + b_4 = 4 (8 biến >= 0) -> 4 chấm cam + 7 vách = 11 vị trí
        bot_title = fit(make_inline_row(
            [T("Chọn"), M_(r"\sum (a_i + b_i) = 4", ORANGE), M_("(8"), T("số không âm)")],
            text_size=24, buff=0.10,
        )).move_to([0, 1.58, 0])

        # 11 ký hiệu cho bộ (a1=1, b1=0, a2=1, b2=0, a3=0, b3=0, a4=1, b4=1):
        # o | | o | | | | o | o  -> 4 'o', 7 '|'
        pattern = ["o", "|", "|", "o", "|", "|", "|", "|", "o", "|", "o"]
        assert pattern.count("o") == 4 and pattern.count("|") == 7
        sp2 = 0.54
        x_start2 = -(len(pattern) - 1) * sp2 / 2.0
        y_bot = 0.86
        items_bot = VGroup()
        for idx, ch in enumerate(pattern):
            cx = x_start2 + idx * sp2
            if ch == "o":
                items_bot.add(Circle(0.14, fill_color=ORANGE_FILL, fill_opacity=0.95,
                                     stroke_color=ORANGE, stroke_width=2.0).move_to([cx, y_bot, 0]))
            else:
                items_bot.add(Line([cx, y_bot - 0.28, 0], [cx, y_bot + 0.28, 0],
                                   color=INK, stroke_width=2.8))

        note_bot = fit(make_inline_row(
            [M_("11"), T("vị trí, chọn"), M_("4"), T("chấm"),
             M_(r"\Rightarrow \binom{11}{4} = 330", ORANGE)],
            text_size=22, buff=0.09,
        )).move_to([0, 0.04, 0])

        top_grp = VGroup(top_title, dots_top, bars_top, labs_top, note_top)
        bot_grp = VGroup(sep, bot_title, items_bot, note_bot)
        return top_grp, bot_grp

    # ------------------------------------------------------------------ #
    # Sơ đồ dịch vòng (Bổ đề Raney) cho Bước 4
    # ------------------------------------------------------------------ #
    def build_raney_graph(self):
        # Ví dụ y = (-1, +1, -1, +2), S = [0, -1, 0, -1, 1, 0, 1, 0]
        x0 = -2.65
        dx = 0.74
        y_zero = 1.98
        dy = 0.86

        def gp(j, val):
            return np.array([x0 + j * dx, y_zero + val * dy, 0.0])

        # Trục ngang S = 0 và lưới mức S = -1, +1
        axis_zero = Line(gp(-0.32, 0), gp(7.32, 0), color=HAIRLINE, stroke_width=1.4)
        min_line = DashedLine(gp(-0.32, -1), gp(7.32, -1), dash_length=0.12, color=ORANGE, stroke_width=2.0)
        y_ticks = VGroup(*[
            MathTex(str(v), font_size=24, color=TEXT_SUB).next_to(gp(-0.32, v), LEFT, buff=0.08)
            for v in (-1, 0, 1)
        ])

        # Đường gấp khúc 4 bước đầu (j=0..4) màu xanh dương
        pts = [gp(j, S_DEMO[j]) for j in range(len(S_DEMO))]
        first_cycle = VGroup(*[
            Line(pts[j], pts[j + 1], color=BLUE, stroke_width=3.6) for j in range(4)
        ])
        # Phần mở rộng tuần hoàn (j=4..7) nét đứt xám
        ext_cycle = VGroup(*[
            DashedLine(pts[j], pts[j + 1], dash_length=0.10, color=TEXT_SUB, stroke_width=2.6)
            for j in range(4, 7)
        ])

        # Điểm S_0..S_7 và chỉ số j dưới đáy
        dots = VGroup(*[Dot(pts[j], radius=0.065, color=BLUE if j <= 4 else TEXT_SUB) for j in range(8)])
        j_labs = VGroup(*[
            MathTex(f"S_{j}", font_size=24, color=INK if j <= 3 else TEXT_SUB)
            .move_to([pts[j][0], y_zero - 1.36, 0])
            for j in range(8)
        ])

        # Cực tiểu tại j=1 (vòng tròn rỗng) và cực tiểu cuối cùng tại r=3 (chấm cam nổi bật)
        min1 = Circle(0.13, stroke_color=ORANGE, stroke_width=2.2, fill_opacity=0).move_to(pts[1])
        min3_ring = Circle(0.15, stroke_color=ORANGE, stroke_width=2.8, fill_color=ORANGE_FILL, fill_opacity=0.8).move_to(pts[3])
        min3_dot = Dot(pts[3], radius=0.075, color=ORANGE)
        min3_lbl = make_inline_row([M_("r = 3", ORANGE), T("(cực tiểu cuối)", ORANGE)], text_size=22, buff=0.08)
        min3_lbl.move_to([pts[3][0] + 0.55, y_zero - 1.84, 0])

        # Khung cửa sổ dịch vòng hợp lệ từ j=3 đến j=7 (nằm hoàn toàn trên đường S = -1)
        valid_path = VGroup(*[
            Line(pts[j], pts[j + 1], color=TEAL, stroke_width=5.2) for j in range(3, 7)
        ])
        valid_dots = VGroup(*[Dot(pts[j], radius=0.08, color=TEAL) for j in range(4, 8)])
        # Mũi tên chỉ độ chênh +1 từ S_3 đến S_7
        gain_arrow = Arrow(
            [pts[7][0] + 0.22, pts[3][1], 0],
            [pts[7][0] + 0.22, pts[7][1], 0],
            buff=0.04, color=TEAL, stroke_width=2.6, tip_length=0.14,
        )
        gain_lbl = MathTex("+1", font_size=26, color=TEAL).next_to(gain_arrow, RIGHT, buff=0.06)

        # Nhãn ví dụ ở trên
        ex_lbl = make_inline_row(
            [T("Ví dụ:"), M_(r"y = (-1,\; +1,\; -1,\; +2)", INK), T("có tổng"), M_("1", TEAL)],
            text_size=23, buff=0.10,
        )
        if ex_lbl.width > MAX_ROW_W - 0.16:
            ex_lbl.scale_to_fit_width(MAX_ROW_W - 0.16)
        ex_lbl.move_to([0, 4.18, 0])

        base = VGroup(ex_lbl, axis_zero, y_ticks, first_cycle, ext_cycle, dots, j_labs)
        mins = VGroup(min_line, min1, min3_ring, min3_dot, min3_lbl)
        window = VGroup(valid_path, valid_dots, gain_arrow, gain_lbl)
        return base, mins, window

    # ------------------------------------------------------------------ #
    # Tiện ích trang đề bài
    # ------------------------------------------------------------------ #
    def page(self, paragraphs, gaps):
        top = Z2_STAGE[1] - 0.14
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
    # Luồng chính 6 hồi
    # ------------------------------------------------------------------ #
    def construct(self):
        # ================= HỒI 1: HOOK & ĐỌC ĐỀ =================
        mini, hook_text = self.cold_open()
        title = make_title("Tàu lượn siêu tốc")
        step = make_step_label("Đề bài")

        avail_left = title[0].get_right()[0] + 0.28
        avail_right = 3.78
        max_mini_w = max(0.7, avail_right - avail_left)
        max_mini_h = min(0.74, (self.watermark.get_bottom()[1] - 0.10 - 6.12))
        mini_target = mini.copy()
        sc = min(max_mini_h / mini_target.height, max_mini_w / mini_target.width)
        mini_target.scale(sc).move_to([(avail_left + avail_right) / 2.0, 6.48, 0])
        if mini_target.get_left()[0] < title[0].get_right()[0] + 0.20:
            raise ValueError("hình thu nhỏ đè tiêu đề")
        if mini_target.get_top()[1] > self.watermark.get_bottom()[1] - 0.06:
            raise ValueError("hình thu nhỏ đè huy hiệu")

        self.speak(
            "s1_1",
            FadeOut(hook_text, shift=DOWN * 0.2),
            Transform(mini, mini_target),
            smooth_write(title),
            smooth_reveal(step),
            pause=0.32,
            max_anim=1.8,
        )

        def new_step(text):
            nonlocal step
            old, step = step, make_step_label(text)
            if step.get_right()[0] > self.watermark.get_left()[0] - 0.20:
                raise ValueError(f"Nhãn bước '{text}' chạm huy hiệu góc phải")
            return AnimationGroup(FadeOut(old, shift=UP * 0.08), smooth_reveal(step))

        sz, pt = 26, 0.53
        bullet_ind = 0.56

        def bullet(parts):
            para = make_paragraph(parts, text_size=sz, pitch=pt, indent=bullet_ind)
            dot = MathTex(r"\bullet", font_size=sz * 1.1, color=INK)
            dot.move_to([LEFT_COL_X + bullet_ind - 0.24, para[0].get_center()[1], 0])
            return VGroup(dot, *para)

        p1 = make_paragraph(
            [("b", "Câu 1."), T("Một tuyến tàu lượn siêu tốc nối ga"), M_("A"), T("với ga"), M_("B"),
             T(", cả hai ga đều nằm ở độ cao"), M_("0"), T("(mặt đất). Tuyến đường gồm"), M_("16"),
             T("nhịp ray liên tiếp; khi đi từ"), M_("A"), T("đến"), M_("B"),
             T(", mỗi nhịp đi lên hoặc đi xuống đúng"), M_("1"),
             T("đơn vị độ cao (với bề rộng theo phương ngang là"), M_("1"),
             T("đơn vị) và toàn bộ tuyến đường không bao giờ hạ thấp hơn mặt đất.")],
            text_size=sz, pitch=pt,
        )
        p2 = make_paragraph([T("Thiết kế của tuyến đường cần thỏa mãn:")], text_size=sz, pitch=pt)
        p3 = bullet([T("Có đúng"), M_("4"), ("i", "đỉnh dốc"), T("(vị trí chuyển từ đi lên sang đi xuống).")])
        p4 = bullet(
            [T("Ngay sau mỗi đỉnh dốc là một"), ("i", "đoạn đổ dốc"),
             T("gồm các nhịp đi xuống liên tiếp cho đến khi chuyển sang đi lên hoặc về tới ga"),
             M_("B"), T(". Trên mỗi đoạn đổ dốc, người ta chọn đúng"), M_("1"),
             T("nhịp để lắp cảm biến giảm tốc.")]
        )
        p5 = make_paragraph(
            [T("Hỏi có bao nhiêu phương án thiết kế thỏa mãn? (Hai phương án khác nhau về hình dạng"
               " đường ray hoặc vị trí lắp cảm biến được tính là khác nhau.)")],
            text_size=sz, pitch=pt,
        )

        page1 = self.page([p1, p2, p3, p4, p5], [0.32, 0.24, 0.24, 0.34, 0.0])
        self.assert_layout_safe(page1, "vung2_3", "de_bai")

        self.speak(
            "s1_2",
            Succession(
                LaggedStart(*[smooth_reveal(p) for p in page1], lag_ratio=0.16, run_time=1.8),
                self.focus(page1, [p1]).set_run_time(0.4),
            ),
            pause=0.32, max_anim=2.4,
        )
        self.speak("s1_3", self.focus(page1, [p2]), pause=0.32)
        self.speak("s1_4", self.focus(page1, [p3]), pause=0.32)
        self.speak("s1_5", self.focus(page1, [p4]), pause=0.32)
        self.speak("s1_6", self.focus(page1, [p5]), pause=0.72)
        self.mark_qa("hoi1_de_bai")

        # ================= HỒI 2: TÓM TẮT & DỰNG HÌNH =================
        track = self.build_math_track(U_EX, D_EX, SENSOR_EX)
        # Chú thích ngắn cảm biến ở đỉnh 4
        s4_mid = track["sensor_mids"][3]
        sens_lbl = serif("cảm biến", 22, TEAL).move_to(s4_mid + np.array([0.45, 0.88, 0]))
        sens_ptr = Line(s4_mid + np.array([0.08, 0.14, 0]), sens_lbl.get_bottom() + DOWN * 0.04,
                        color=TEAL, stroke_width=1.8)
        sens_note = VGroup(sens_ptr, sens_lbl)
        self.assert_layout_safe(VGroup(track["all"], sens_note), "vung2", "hinh_tom_tat")

        r1 = row(M_("16"), T("nhịp từ"), M_("A"), T("đến"), M_("B"), T("(độ cao"), M_("0)"),
                 M_(r"\Rightarrow 8"), T("lên,"), M_("8"), T("xuống."))
        r2 = row(T("Độ cao luôn"), M_(r"h \ge 0"), T("và có đúng"), M_("4"), T("đỉnh dốc."))
        r3 = row(T("Mỗi đoạn đổ dốc chọn đúng"), M_("1"), T("nhịp lắp cảm biến."))
        g2 = layout_left_column([r1, r2, r3], top_y=-1.14, buff=0.30)
        q_box = make_box(
            VGroup(
                row(T("Hỏi có bao nhiêu phương án")),
                row(T("thiết kế thỏa mãn?")),
            ).arrange(DOWN, buff=0.14),
            border_color=TEAL,
        ).move_to([0, -4.52, 0])
        self.assert_layout_safe(g2, "vung3", "tom_tat")
        self.assert_layout_safe(q_box, "vung3", "q_box")

        self.speak(
            "s2_1",
            FadeOut(page1, shift=UP * 0.3), FadeOut(mini), new_step("Tóm tắt đề"),
            Create(track["h_grid"]), FadeIn(track["h_labels"]), Create(track["ground"]),
            FadeIn(track["endpoints"]),
            LaggedStart(Create(track["up_lines"]), Create(track["dn_lines"]), lag_ratio=0.35),
            smooth_write(r1),
            max_anim=2.4,
        )
        self.speak(
            "s2_2",
            LaggedStart(*[FadeIn(d, scale=1.3) for d in track["peak_dots"]], lag_ratio=0.18),
            Write(track["peak_labels"]),
            smooth_write(r2),
            max_anim=1.8,
        )
        self.speak(
            "s2_3",
            LaggedStart(*[FadeIn(s, scale=1.4) for s in track["sensor_marks"]], lag_ratio=0.18),
            Create(sens_ptr), smooth_reveal(sens_lbl),
            smooth_write(r3),
            max_anim=1.8,
        )
        self.speak("s2_4", smooth_reveal(q_box), pause=0.72)
        self.mark_qa("hoi2_tom_tat")

        # ================= BƯỚC 1: CHIA 4 KHỐI & MÃ HÓA CẢM BIẾN =================
        pin = make_pin_note([T("Ràng buộc:"), M_(r"h \ge 0"), T("tại mọi vị trí")])
        self.assert_layout_safe(pin, "vung2", "pin_note")

        # Đường chia 4 khối ở các chân dốc và nhãn u_i, d_i
        pt_fn = track["pt"]
        dividers = VGroup(*[
            DashedLine(pt_fn(vx, 0), pt_fn(vx, 3.45), dash_length=0.10, color=TEXT_SUB, stroke_width=1.4)
            for vx, _ in track["valley_xs"]
        ])
        # Tính vị trí nhãn u_i (giữa đoạn lên) và d_i (giữa đoạn xuống), tránh đường đứt và cảm biến
        u_offsets = {
            1: np.array([-0.24, 0.20, 0]),
            2: np.array([0.22, -0.24, 0]),
            3: np.array([0.28, -0.22, 0]),
            4: np.array([0.26, -0.22, 0]),
        }
        d_offsets = {
            1: np.array([-0.26, -0.24, 0]),
            2: np.array([-0.28, -0.22, 0]),
            3: np.array([-0.22, -0.24, 0]),
            4: np.array([0.24, 0.20, 0]),
        }
        u_labels = VGroup()
        d_labels = VGroup()
        x_cur = 0
        h_cur = 0
        for bi, (u, d) in enumerate(zip(U_EX, D_EX), 1):
            p_u_mid = (pt_fn(x_cur, h_cur) + pt_fn(x_cur + u, h_cur + u)) / 2.0
            u_labels.add(MathTex(f"u_{bi}", font_size=26, color=BLUE).move_to(p_u_mid + u_offsets[bi]))
            x_cur += u
            h_cur += u
            p_d_mid = (pt_fn(x_cur, h_cur) + pt_fn(x_cur + d, h_cur - d)) / 2.0
            d_labels.add(MathTex(f"d_{bi}", font_size=26, color=ORANGE).move_to(p_d_mid + d_offsets[bi]))
            x_cur += d
            h_cur -= d

        # Chú thích tách d_i = a_i + 1 + b_i phía trên đồ thị
        split_note = make_inline_row(
            [M_("d_i = a_i + 1 + b_i", ORANGE)], text_size=24
        ).move_to([0.0, 4.35, 0])
        self.assert_layout_safe(VGroup(dividers, u_labels, d_labels, split_note), "vung2", "buoc1_labels")

        b1_1 = row(T("Nhịp đầu lên, nhịp cuối xuống: có"), M_("4"), T("khối"), M_("(u_i, d_i)."))
        b1_2 = row(T("Ta có"), M_(r"u_i, d_i \ge 1"), T("và"), M_(r"\sum u_i = 8,\; \sum d_i = 8."))
        b1_3 = row(T("Không thấp hơn mặt đất"), M_(r"\Leftrightarrow \sum_{i=1}^{m}(u_i - d_i) \ge 0."))
        b1_4 = row(T("Chọn"), M_("1"), T("cảm biến trên"), M_("d_i", ORANGE), T("tách"), M_("d_i = a_i + 1 + b_i", ORANGE))
        b1_5 = row(T("với"), M_(r"a_i, b_i \ge 0"), T("nên"), M_(r"\sum_{i=1}^{4}(a_i + b_i) = 8 - 4 = 4.", TEAL))
        g31 = layout_left_column([b1_1, b1_2, b1_3, b1_4, b1_5], top_y=-1.10, buff=0.22)
        self.assert_layout_safe(g31, "vung3", "buoc1")

        self.speak(
            "s3_1",
            FadeOut(g2, shift=UP * 0.08), FadeOut(q_box, shift=UP * 0.08), FadeOut(sens_note),
            new_step("Bước 1 · Chia 4 khối"),
            smooth_reveal(pin), Create(dividers), smooth_write(b1_1),
            max_anim=1.8,
        )
        self.speak("s3_2", Write(u_labels), Write(d_labels), smooth_write(b1_2), max_anim=1.8)
        self.speak("s3_3", smooth_write(b1_3), max_anim=1.4)
        self.speak(
            "s3_4",
            smooth_reveal(split_note),
            *[Indicate(s, color=TEAL, scale_factor=1.35) for s in track["sensor_marks"]],
            smooth_write(b1_4), smooth_write(b1_5),
            pause=0.72, max_anim=2.0,
        )
        self.mark_qa("hoi3_buoc1")

        # ================= BƯỚC 2: TĂNG 1 NHỊP LÊN Ở ĐẦU =================
        pin2 = make_pin_note([T("Sau khi nâng:"), M_(r"h > 0"), T("tại chân dốc")])
        self.assert_layout_safe(pin2, "vung2", "pin_note2")
        track_lift = self.build_math_track(U_SHIFT, D_EX, SENSOR_EX, lift_one=True)
        pt_l = track_lift["pt"]
        # Đánh dấu rõ nhịp lên thêm vào ở đầu và độ cao cuối +1
        extra_seg = Line(pt_l(0, 0), pt_l(1, 1), color=TEAL, stroke_width=6.0)
        extra_lbl = MathTex("+1", font_size=26, color=TEAL).next_to(extra_seg.get_center(), DOWN + RIGHT, buff=0.08)
        end_brace = Arrow(pt_l(17, 0), pt_l(17, 1), buff=0.05, color=TEAL, stroke_width=2.6, tip_length=0.14).shift(RIGHT * 0.14)
        end_lbl = MathTex("h = 1", font_size=24, color=TEAL).next_to(end_brace, RIGHT, buff=0.06)
        lift_decor = VGroup(extra_seg, extra_lbl, end_brace, end_lbl)
        self.assert_layout_safe(VGroup(track_lift["all"], lift_decor), "vung2", "hinh_nang")

        b2_1 = row(T("Đặt"), M_("u'_1 = u_1 + 1", BLUE), T("và"), M_("u'_i = u_i"), T("với"), M_("i = 2, 3, 4."))
        b2_2 = row(T("Khi đó"), M_(r"u'_i \ge 1"), T("và"), M_(r"u'_1 + u'_2 + u'_3 + u'_4 = 9.", BLUE))
        b2_3 = row(T("Tuyến đường nâng thêm"), M_("1"), T("nên mọi tổng riêng dương:"))
        b2_4 = row(M_(r"\sum_{i=1}^{m}(u'_i - d_i) > 0 \quad (m = 1, 2, 3, 4).", TEAL))
        b2_5 = row(T("Do"), M_(r"u'_1 > d_1 \ge 1 \Rightarrow u'_1 \ge 2"), T("nên"), M_(r"u_1 = u'_1 - 1 \ge 1."))
        g32 = layout_left_column([b2_1, b2_2, b2_3, b2_4, b2_5], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g32, "vung3", "buoc2")

        old_b1_extras = VGroup(dividers, u_labels, d_labels, split_note)
        self.speak(
            "s3_5",
            FadeOut(g31, shift=UP * 0.08), FadeOut(old_b1_extras), FadeOut(pin),
            new_step("Bước 2 · Thêm 1 nhịp đầu"),
            smooth_reveal(pin2),
            Succession(
                FadeOut(track["all"], run_time=0.45),
                FadeIn(track_lift["all"], shift=UP * 0.22, run_time=0.8),
            ),
            Create(extra_seg), FadeIn(extra_lbl),
            smooth_write(b2_1),
            max_anim=2.0,
        )
        self.speak(
            "s3_6",
            Create(end_brace), FadeIn(end_lbl),
            smooth_write(b2_2), smooth_write(b2_3), smooth_write(b2_4),
            max_anim=2.0,
        )
        self.speak("s3_7", smooth_write(b2_5), pause=0.72, max_anim=1.6)
        self.mark_qa("hoi3_buoc2")

        # ================= BƯỚC 3: ĐẾM KHÔNG RÀNG BUỘC =================
        top_sb, bot_sb = self.build_stars_bars()
        self.assert_layout_safe(VGroup(top_sb, bot_sb), "vung2", "stars_bars")

        b3_1 = row(T("Bỏ điều kiện mặt đất, gọi tập tất cả bộ là"), M_("T."))
        b3_2 = row(T("Chọn"), M_(r"(u'_i):"), M_(r"\binom{9-1}{4-1} = \binom{8}{3} = 56", BLUE), T("cách."))
        b3_3 = row(T("Chọn"), M_(r"(a_i, b_i):"), M_(r"\binom{4+8-1}{8-1} = \binom{11}{4} = 330", ORANGE), T("cách."))
        b3_4 = row(T("Suy ra"), M_(r"|T| = 56 \cdot 330 = 18\,480", TEAL), T("bộ."))
        g33 = layout_left_column([b3_1, b3_2, b3_3, b3_4], top_y=-1.14, buff=0.30)
        self.assert_layout_safe(g33, "vung3", "buoc3")

        self.speak(
            "s3_8",
            FadeOut(g32, shift=UP * 0.08), FadeOut(track_lift["all"]), FadeOut(lift_decor), FadeOut(pin2),
            new_step("Bước 3 · Chia kẹo Euler"),
            smooth_write(b3_1),
            max_anim=1.6,
        )
        self.speak("s3_9", smooth_reveal(top_sb), smooth_write(b3_2), max_anim=1.8)
        self.speak("s3_10", smooth_reveal(bot_sb), smooth_write(b3_3), max_anim=1.8)
        self.speak("s3_11", smooth_write(b3_4), pause=0.72, max_anim=1.5)
        self.mark_qa("hoi3_buoc3")

        # ================= BƯỚC 4: PHÉP DỊCH VÒNG (BỔ ĐỀ RANEY) =================
        raney_base, raney_mins, raney_win = self.build_raney_graph()
        self.assert_layout_safe(VGroup(raney_base, raney_mins, raney_win), "vung2", "raney_graph")

        b4_1 = row(T("Đặt"), M_("y_i = u'_i - d_i"), T("nên"), M_("y_1 + y_2 + y_3 + y_4 = 1."))
        b4_2 = row(M_("4"), T("phép dịch vòng luôn đôi một khác nhau."))
        b4_3 = row(T("Chọn chỉ số"), M_("r", ORANGE), T("lớn nhất đạt cực tiểu của"), M_("S_0, S_1, S_2, S_3."))
        b4_4 = row(T("Chỉ phép dịch bắt đầu sau"), M_("r", ORANGE), T("có mọi tổng riêng dương."))
        b4_5 = row(T("Vậy đúng"), M_(r"\dfrac{1}{4}", TEAL), T("số bộ của"), M_("T"), T("thỏa mãn."))
        g34 = layout_left_column([b4_1, b4_2, b4_3, b4_4, b4_5], top_y=-1.08, buff=0.22)
        self.assert_layout_safe(g34, "vung3", "buoc4")

        self.speak(
            "s3_12",
            FadeOut(g33, shift=UP * 0.08), FadeOut(top_sb), FadeOut(bot_sb),
            new_step("Bước 4 · Phép dịch vòng"),
            smooth_reveal(raney_base), smooth_write(b4_1),
            max_anim=1.8,
        )
        self.speak("s3_13", smooth_write(b4_2), max_anim=1.4)
        self.speak("s3_14", smooth_reveal(raney_mins), smooth_write(b4_3), max_anim=1.8)
        self.speak(
            "s3_15",
            Create(raney_win[0]), FadeIn(raney_win[1]), Create(raney_win[2]), FadeIn(raney_win[3]),
            smooth_write(b4_4), smooth_write(b4_5),
            pause=0.72, max_anim=2.0,
        )
        self.mark_qa("hoi3_buoc4")

        # ================= HỒI 4: KẾT QUẢ =================
        track_final = self.build_math_track(U_EX, D_EX, SENSOR_EX)
        self.assert_layout_safe(track_final["all"], "vung2", "hinh_cuoi")

        f1 = row(T("Số phương án thiết kế thỏa mãn là:"))
        f2 = align_equation_chain(
            [
                r"N = \dfrac{1}{4} \cdot |T| = \dfrac{1}{4} \binom{8}{3} \binom{11}{4}",
                r"= \dfrac{1}{4} \cdot 56 \cdot 330 = 14 \cdot 330 = 4620.",
            ],
            anchor_sign="=",
            top_y=-1.82,
            buff=0.38,
            math_size=36,
            color=INK,
        )
        f1.shift([LEFT_COL_X - f1.get_left()[0], -1.16 - f1.get_top()[1], 0])
        g4 = VGroup(f1, f2)
        self.assert_layout_safe(g4, "vung3", "ket_qua")

        self.speak(
            "s4_1",
            FadeOut(g34, shift=UP * 0.08), FadeOut(raney_base), FadeOut(raney_mins), FadeOut(raney_win),
            new_step("Kết quả"),
            smooth_reveal(track_final["all"]),
            smooth_write(f1), smooth_write(f2[0]),
            max_anim=1.8,
        )
        self.speak("s4_2", smooth_write(f2[1]), pause=0.72, max_anim=1.6)
        self.mark_qa("hoi4_ket_qua")

        # ================= HỒI 5: KHUNG TƯ DUY =================
        t1 = row(M_("1."), T("Tách thành các khối lên xuống và mã hóa cảm biến."))
        t2 = row(M_("2."), T("Thêm"), M_("1"), T("vào khối đầu để tổng chênh lệch bằng"), M_("1."))
        t3 = row(M_("3."), T("Dùng phép dịch vòng (Raney) chia đều cho số đỉnh"), M_("k."))
        g5 = layout_left_column([t1, t2, t3], top_y=-1.24, buff=0.36)
        self.assert_layout_safe(g5, "vung3", "khung_tu_duy")

        self.speak("s5_1", FadeOut(g4, shift=UP * 0.08), new_step("Khung tư duy"), smooth_write(t1), max_anim=1.6)
        self.speak("s5_2", smooth_write(t2), smooth_write(t3), pause=0.72, max_anim=1.8)
        self.mark_qa("hoi5_tu_duy")

        # ================= HỒI 6: ĐÁP SỐ & CTA =================
        ans = make_box(
            row(T("Đáp số:", ANS_BORDER), M_("4620"), T("phương án")),
            fill_color=ANS_BG, border_color=ANS_BORDER,
        ).move_to([0, -2.95, 0])
        cta = row(T("Theo dõi Ga Toán Học để học thêm nhiều bài hay.", TEXT_SUB), sz=24)
        if cta.width > MAX_ROW_W:
            cta.scale_to_fit_width(MAX_ROW_W)
        cta.move_to([0, -6.80, 0])
        self.assert_layout_safe(ans, "vung3", "dap_so")
        self.assert_layout_safe(cta, "vung4", "cta")

        self.speak(
            "s6_1",
            FadeOut(g5, shift=UP * 0.08), new_step("Đáp số"),
            smooth_reveal(ans), smooth_reveal(cta),
            pause=0.85,
        )
        self.mark_qa("hoi6_dap_so")
