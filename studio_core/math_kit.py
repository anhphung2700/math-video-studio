"""Bộ công cụ hình học & diễn hoạt dùng chung: phẳng 2D, không gian 3D/Oxyz, hàm số/tích phân."""
from __future__ import annotations

from typing import Callable, Iterable, Sequence

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, Arc, Axes, BackgroundRectangle, DashedLine, DashedVMobject, Dot,
    DoubleArrow, Ellipse, Indicate, Line, MathTex, ParametricFunction, Polygon, ShowPassingFlash,
    VGroup, VMobject, always_redraw, Arrow,
)
from manim.utils.space_ops import line_intersection

from .theme import (
    BG, BLUE, BLUE_FILL, ORANGE, PURPLE, TEXT_MAIN, TEXT_SUB,
)

__all__ = [
    "labeled_dot", "studio_right_angle", "studio_angle", "dimension_brace", "equal_ticks",
    "AxonometricProjector", "lerp_points", "studio_axes", "smooth_curve",
    "sweeping_integral_area", "moving_point_with_projections", "pulse", "flash_edge",
]


def _v(p) -> np.ndarray:
    a = np.array(p, dtype=float)
    return np.append(a, 0.0) if a.shape == (2,) else a


def _ends(line):
    return (_v(line.get_start()), _v(line.get_end())) if hasattr(line, "get_start") else (_v(line[0]), _v(line[1]))


def _unit(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def _vertex_and_dirs(line1, line2):
    s1, e1 = _ends(line1)
    s2, e2 = _ends(line2)
    v = line_intersection((s1, e1), (s2, e2))
    far1 = max((s1, e1), key=lambda p: np.linalg.norm(p - v))
    far2 = max((s2, e2), key=lambda p: np.linalg.norm(p - v))
    return v, _unit(far1 - v), _unit(far2 - v)


# --------------------------------------------------------------------------- #
# Hình học phẳng 2D
# --------------------------------------------------------------------------- #
def labeled_dot(pos, label: str, direction=UP + RIGHT, color: str = TEXT_MAIN,
                bg_color: str = BG, buff: float = 0.24, font_size: float = 34) -> VGroup:
    """Chấm sắc nét + nhãn MathTex đẩy ra ngoài, có nền kem chống đè cạnh/lưới."""
    dot = Dot(_v(pos), radius=0.075, color=color)
    lab = MathTex(label, font_size=font_size, color=color)
    lab.next_to(dot, direction, buff=buff)
    bg = BackgroundRectangle(lab, color=bg_color, fill_opacity=0.88, buff=0.05)
    group = VGroup(bg, lab, dot)
    group.dot, group.label = dot, lab
    return group


def studio_right_angle(line1, line2, length: float = 0.26, color: str = TEXT_SUB) -> VMobject:
    """Ký hiệu góc vuông luôn nằm về phía hai cạnh dài của giao điểm."""
    v, u1, u2 = _vertex_and_dirs(line1, line2)
    mark = VMobject(color=color, stroke_width=2.4)
    mark.set_points_as_corners([v + u1 * length, v + (u1 + u2) * length, v + u2 * length])
    return mark


def studio_angle(line1, line2, label: str = "", radius: float = 0.45, color: str = ORANGE,
                 font_size: float = 28) -> VGroup:
    """Cung góc (góc nhỏ giữa hai tia) + nhãn góc."""
    v, u1, u2 = _vertex_and_dirs(line1, line2)
    a1 = np.arctan2(u1[1], u1[0])
    a2 = np.arctan2(u2[1], u2[0])
    delta = (a2 - a1 + np.pi) % (2 * np.pi) - np.pi
    arc = Arc(radius=radius, start_angle=a1, angle=delta, arc_center=v, color=color, stroke_width=3)
    group = VGroup(arc)
    if label:
        mid = a1 + delta / 2
        direction = np.array([np.cos(mid), np.sin(mid), 0.0])
        lab = MathTex(label, font_size=font_size, color=color)
        lab.move_to(v + direction * (radius + 0.28))
        group.add(lab)
    return group


def dimension_brace(p1, p2, label_tex: str, offset: float = 0.32, color: str = TEXT_SUB,
                    font_size: float = 30) -> VGroup:
    """Đường gióng kích thước 2 đầu mũi tên mảnh + nhãn LaTeX nền kem ở giữa."""
    p1, p2 = _v(p1), _v(p2)
    d = _unit(p2 - p1)
    n = np.array([-d[1], d[0], 0.0]) * np.sign(offset or 1)
    a, b = p1 + n * abs(offset), p2 + n * abs(offset)
    ext = VGroup(
        Line(p1 + n * 0.06, a + n * 0.08, color=color, stroke_width=1.4, stroke_opacity=0.7),
        Line(p2 + n * 0.06, b + n * 0.08, color=color, stroke_width=1.4, stroke_opacity=0.7),
    )
    arrow = DoubleArrow(a, b, buff=0, color=color, stroke_width=2, tip_length=0.15,
                        max_tip_length_to_length_ratio=0.3)
    lab = MathTex(label_tex, font_size=font_size, color=color).move_to((a + b) / 2)
    bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.95, buff=0.06)
    return VGroup(ext, arrow, bg, lab)


def equal_ticks(p1, p2, count: int = 1, color: str = TEXT_MAIN, length: float = 0.16,
                gap: float = 0.09) -> VGroup:
    """Vạch đánh dấu đoạn thẳng bằng nhau tại trung điểm."""
    p1, p2 = _v(p1), _v(p2)
    d = _unit(p2 - p1)
    n = np.array([-d[1], d[0], 0.0])
    mid = (p1 + p2) / 2
    ticks = VGroup()
    for i in range(count):
        c = mid + d * gap * (i - (count - 1) / 2)
        ticks.add(Line(c - n * length / 2, c + n * length / 2, color=color, stroke_width=2.6))
    return ticks


# --------------------------------------------------------------------------- #
# Hình học không gian 3D & Oxyz
# --------------------------------------------------------------------------- #
class AxonometricProjector:
    """Phép chiếu trục đo: x -> góc angle_x, y -> góc angle_y, z -> thẳng đứng.

    `ratios` co trục (x, y, z); ví dụ (0.6, 1, 1) cho hình hộp kiểu "cabinet".
    Quy ước nhìn từ góc phần tám (+,+,+): gốc O (0,0,0) là đỉnh khuất.
    """

    VISIBLE_W, HIDDEN_W, HIDDEN_OP = 3.2, 2.0, 0.60

    def __init__(self, origin=(0, 0, 0), scale: float = 1.0, angle_x: float = np.deg2rad(210),
                 angle_y: float = np.deg2rad(-30), ratios=(1.0, 1.0, 1.0)):
        self.origin, self.scale = _v(origin), scale
        rx, ry, rz = ratios
        self.ex = np.array([np.cos(angle_x), np.sin(angle_x), 0.0]) * rx * scale
        self.ey = np.array([np.cos(angle_y), np.sin(angle_y), 0.0]) * ry * scale
        self.ez = np.array([0.0, 1.0, 0.0]) * rz * scale

    def p(self, x: float, y: float, z: float) -> np.ndarray:
        return self.origin + x * self.ex + y * self.ey + z * self.ez

    def pts(self, pts3: Iterable[Sequence[float]]) -> np.ndarray:
        return np.array([self.p(*q) for q in pts3])

    # -- cạnh ------------------------------------------------------------- #
    def edge(self, a, b, color: str = TEXT_MAIN, hidden: bool = False) -> VMobject:
        pa, pb = self.p(*a), self.p(*b)
        if hidden:
            return DashedLine(pa, pb, color=color, stroke_width=self.HIDDEN_W,
                              stroke_opacity=self.HIDDEN_OP, dash_length=0.12, dashed_ratio=0.55)
        return Line(pa, pb, color=color, stroke_width=self.VISIBLE_W)

    def wireframe(self, vertices, edges, hidden_edges=(), color: str = TEXT_MAIN) -> VGroup:
        """vertices: list toạ độ 3D; edges: list (i, j); hidden_edges: tập (i, j) nét khuất."""
        hid = {tuple(sorted(e)) for e in hidden_edges}
        g = VGroup()
        for i, j in edges:
            g.add(self.edge(vertices[i], vertices[j], color, hidden=tuple(sorted((i, j))) in hid))
        return g

    def cuboid(self, dx: float, dy: float, dz: float, color: str = TEXT_MAIN,
               fill_color: str | None = BLUE_FILL, show_hidden: bool = True) -> VGroup:
        """Hình hộp chữ nhật từ gốc; 3 cạnh qua đỉnh khuất O vẽ nét đứt."""
        v = [(x, y, z) for z in (0, dz) for y in (0, dy) for x in (0, dx)]
        # chỉ số: bit0 = x, bit1 = y, bit2 = z
        edges = [(i, i | b) for i in range(8) for b in (1, 2, 4) if not i & b]
        hidden = [(0, 1), (0, 2), (0, 4)] if show_hidden else []
        g = VGroup()
        if fill_color:
            g.add(self.face([v[4], v[5], v[7], v[6]], fill_color, 0.18))  # mặt trên
            g.add(self.face([v[1], v[5], v[7], v[3]], fill_color, 0.12))  # mặt x = dx
            g.add(self.face([v[2], v[3], v[7], v[6]], fill_color, 0.14))  # mặt y = dy
        g.add(self.wireframe(v, edges, hidden, color))
        return g

    # -- mặt, bóng, đường tròn -------------------------------------------- #
    def face(self, pts3, color: str = BLUE_FILL, opacity: float = 0.16) -> Polygon:
        return Polygon(*self.pts(pts3), fill_color=color, fill_opacity=opacity, stroke_width=0)

    def shadow(self, pts3, opacity: float = 0.10) -> Polygon:
        return Polygon(*self.pts(pts3), fill_color=TEXT_MAIN, fill_opacity=opacity, stroke_width=0)

    def ellipse(self, center, r: float, color: str = TEXT_MAIN, plane: str = "xy",
                fill_color: str | None = None, fill_opacity: float = 0.15) -> Ellipse:
        """Đường tròn trong mặt phẳng toạ độ -> Ellipse chính xác (ảnh affine của đường tròn)."""
        a, b = {"xy": (self.ex, self.ey), "xz": (self.ex, self.ez), "yz": (self.ey, self.ez)}[plane]
        e = Ellipse(width=2, height=2, color=color, stroke_width=self.VISIBLE_W)
        m = np.array([[a[0], b[0], 0], [a[1], b[1], 0], [0, 0, 1]]) * np.array([r, r, 1])
        e.apply_matrix(m, about_point=np.zeros(3))
        e.shift(self.p(*center))
        if fill_color:
            e.set_fill(fill_color, opacity=fill_opacity)
        return e

    def circle_edges(self, center, r: float, color: str = TEXT_MAIN, plane: str = "xy") -> VGroup:
        """Đường tròn đáy tách nửa trước (liền) / nửa sau (đứt) cho nón, trụ."""
        a, b = {"xy": (self.ex, self.ey), "xz": (self.ex, self.ez), "yz": (self.ey, self.ez)}[plane]
        c = self.p(*center)
        f = lambda t: c + r * (np.cos(t) * a + np.sin(t) * b)
        t0 = np.arctan2(b[0], a[0])  # tham số tại điểm trái/phải nhất
        halves = [(t0, t0 + np.pi), (t0 + np.pi, t0 + 2 * np.pi)]
        halves.sort(key=lambda h: f((h[0] + h[1]) / 2)[1])  # nửa thấp hơn = nửa trước
        front = ParametricFunction(f, t_range=[*halves[0], 0.02], color=color,
                                   stroke_width=self.VISIBLE_W, use_smoothing=False)
        back = ParametricFunction(f, t_range=[*halves[1], 0.02], color=color,
                                  stroke_width=self.HIDDEN_W, stroke_opacity=self.HIDDEN_OP,
                                  use_smoothing=False)
        return VGroup(DashedVMobject(back, num_dashes=18, dashed_ratio=0.55), front)

    # -- hệ trục Oxyz ----------------------------------------------------- #
    def axes_xyz(self, length: float = 3.0, color: str = TEXT_MAIN, font_size: float = 32) -> VGroup:
        g = VGroup()
        o = self.p(0, 0, 0)
        for name, tip, dirv in (("x", self.p(length, 0, 0), self.ex), ("y", self.p(0, length, 0), self.ey),
                                ("z", self.p(0, 0, length), self.ez)):
            g.add(Arrow(o, tip, buff=0, color=color, stroke_width=3, tip_length=0.22,
                        max_tip_length_to_length_ratio=0.2))
            lab = MathTex(name, font_size=font_size, color=color)
            lab.move_to(tip + _unit(dirv) * 0.3)
            g.add(lab)
        lab_o = MathTex("O", font_size=font_size, color=color).move_to(o + np.array([-0.25, -0.2, 0]))
        g.add(lab_o)
        return g


def lerp_points(pts_3d, pts_2d, alpha: float) -> np.ndarray:
    """Nội suy toạ độ màn hình của hình khối (pts_3d đã chiếu) sang hình trải phẳng (pts_2d)."""
    a, b = np.asarray(pts_3d, dtype=float), np.asarray(pts_2d, dtype=float)
    if a.shape != b.shape:
        raise ValueError(f"lerp_points: số điểm lệch nhau {a.shape} vs {b.shape}")
    return (1 - alpha) * a + alpha * b


# --------------------------------------------------------------------------- #
# Hàm số, đồ thị & tích phân
# --------------------------------------------------------------------------- #
def studio_axes(x_range, y_range, x_length: float, y_length: float) -> Axes:
    """Trục toạ độ Pastel sạch: mảnh, mũi tên nhỏ, tick tối giản, không số."""
    return Axes(
        x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
        tips=True,
        axis_config=dict(color=TEXT_SUB, stroke_width=2.2, include_numbers=False,
                         tip_width=0.16, tip_height=0.18, tick_size=0.05),
    )


def smooth_curve(axes: Axes, func: Callable[[float], float], x_min: float, x_max: float,
                 color: str = BLUE, num_points: int = 450) -> VMobject:
    """Lấy mẫu cực mịn (>= 400 điểm, bước <= 0.005) cho mọi hàm liên tục."""
    step = min((x_max - x_min) / max(num_points, 400), 0.005)
    return axes.plot(func, x_range=[x_min, x_max, step], color=color,
                     stroke_width=4.2, use_smoothing=False)


def sweeping_integral_area(axes: Axes, f_top: Callable, f_bot: Callable | None, a: float,
                           tracker, color: str = BLUE_FILL, opacity: float = 0.40) -> VMobject:
    """Miền diện tích giữa f_top và f_bot quét mượt từ a -> tracker.get_value()."""
    bot = f_bot or (lambda x: 0.0)

    def build():
        b = tracker.get_value()
        if b <= a + 1e-3:
            return VMobject()
        xs = np.linspace(a, b, 160)
        top = [axes.c2p(x, f_top(x)) for x in xs]
        low = [axes.c2p(x, bot(x)) for x in xs[::-1]]
        return Polygon(*top, *low, fill_color=color, fill_opacity=opacity, stroke_width=0)

    return always_redraw(build)


def moving_point_with_projections(axes: Axes, func: Callable, x_tracker, color: str = PURPLE) -> VMobject:
    """Điểm trượt trên đồ thị kèm 2 đường gióng đứt vuông góc xuống Ox, Oy."""
    def build():
        x = x_tracker.get_value()
        y = func(x)
        pt = axes.c2p(x, y)
        g = VGroup(
            DashedLine(pt, axes.c2p(x, 0), color=color, stroke_width=2, dash_length=0.1),
            DashedLine(pt, axes.c2p(0, y), color=color, stroke_width=2, dash_length=0.1),
            Dot(pt, radius=0.095, color=color),
        )
        return g

    return always_redraw(build)


# --------------------------------------------------------------------------- #
# Hiệu ứng nhấn tinh tế (CẤM Circumscribe)
# --------------------------------------------------------------------------- #
class _Pulse(Indicate):
    """Indicate chỉ phóng nhẹ, giữ nguyên màu gốc."""

    def create_target(self):
        target = self.mobject.copy()
        target.scale(self.scale_factor)
        return target


def pulse(mob):
    return _Pulse(mob, scale_factor=1.06, run_time=0.65)


def flash_edge(mob, color: str | None = None):
    ghost = mob.copy().set_fill(opacity=0)
    if color:
        ghost.set_stroke(color)
    return ShowPassingFlash(ghost, time_width=0.35, run_time=0.85)
