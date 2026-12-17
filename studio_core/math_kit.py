"""Bộ công cụ hình học & diễn hoạt dùng chung: phẳng 2D, không gian 3D/Oxyz, hàm số/tích phân."""
from __future__ import annotations

from typing import Callable, Iterable, Sequence

import numpy as np
from manim import (
    DEGREES, DOWN, LEFT, RIGHT, UP, Arc, Axes, BackgroundRectangle, Circle, DashedLine, DashedVMobject, Dot,
    DoubleArrow, Ellipse, Indicate, Line, MathTex, ParametricFunction, Polygon, ShowPassingFlash,
    VGroup, VMobject, always_redraw, Arrow,
)
from manim.utils.space_ops import line_intersection

from .theme import (
    BG, BLUE, BLUE_FILL, ORANGE, PURPLE, TEXT_MAIN, TEXT_SUB,
)

__all__ = [
    "labeled_dot", "studio_right_angle", "studio_angle", "dimension_brace", "equal_ticks",
    "AxonometricProjector", "OrthoCamera3D", "right_angle_3d", "coord_projections_3d", "sphere_3d",
    "frustum_or_cone_3d", "lerp_points", "studio_axes", "smooth_curve",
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
# Chiếu trực chuẩn 3D thực (OrthoCamera3D) & dựng hình chính xác
# --------------------------------------------------------------------------- #
class OrthoCamera3D:
    """Phép chiếu trực chuẩn (orthographic) thật, hệ trục bàn tay phải, Oz thẳng đứng lên trên.

    `azim`: góc phương vị của mắt nhìn quanh Oz (tính từ Ox), `elev`: góc nâng của mắt so với Oxy.
    Trục màn hình: right = (-sin az, cos az, 0), up = (-sin el cos az, -sin el sin az, cos el),
    `view_dir` = (cos el cos az, cos el sin az, sin el) hướng từ vật về phía mắt người xem.
    Vì right, up, view_dir trực chuẩn nên mọi đoạn song song mặt màn hình giữ nguyên độ dài x scale
    và góc vuông trong mặt phẳng vuông góc tia nhìn được bảo toàn.
    """

    VISIBLE_W, HIDDEN_W, HIDDEN_OP = 3.2, 2.0, 0.60

    def __init__(self, origin=(0, 0, 0), scale: float = 1.0, azim: float = -58 * DEGREES,
                 elev: float = 22 * DEGREES):
        self.origin, self.scale = _v(origin), float(scale)
        self.azim, self.elev = float(azim), float(elev)
        ca, sa, ce, se = np.cos(azim), np.sin(azim), np.cos(elev), np.sin(elev)
        self.right = np.array([-sa, ca, 0.0])
        self.up = np.array([-se * ca, -se * sa, ce])
        self.view_dir = np.array([ce * ca, ce * sa, se])
        # ảnh trên màn hình của 3 vector đơn vị (giống AxonometricProjector để dùng chung code)
        self.ex, self.ey, self.ez = (self._screen(e) for e in np.eye(3))

    def _screen(self, v3) -> np.ndarray:
        v3 = np.asarray(v3, dtype=float)
        return np.array([v3 @ self.right, v3 @ self.up, 0.0]) * self.scale

    def p(self, x: float, y: float, z: float) -> np.ndarray:
        """Toạ độ 2D Manim của điểm (x, y, z)."""
        return self.origin + self._screen((x, y, z))

    def pts(self, pts3) -> np.ndarray:
        return np.array([self.p(*q) for q in pts3])

    def depth(self, pt3) -> float:
        """Chiều sâu dọc tia nhìn: càng lớn càng GẦN mắt (vẽ sau theo Painter's algorithm)."""
        return float(np.asarray(pt3, dtype=float) @ self.view_dir)

    def rotated(self, delta_azim: float = 0.0, delta_elev: float = 0.0) -> "OrthoCamera3D":
        """Camera mới xoay nhẹ (dùng trong always_redraw + ValueTracker)."""
        return OrthoCamera3D(self.origin, self.scale, self.azim + delta_azim, self.elev + delta_elev)

    def depth_sort(self, items) -> VGroup:
        """items: list (pts3, mobject) -> VGroup xếp mặt xa trước, mặt gần sau (theo trọng tâm)."""
        order = sorted(items, key=lambda it: self.depth(np.mean(np.asarray(it[0], dtype=float), axis=0)))
        return VGroup(*[mob for _, mob in order])

    def sorted_faces(self, faces3, color: str = BLUE_FILL, opacity: float = 0.16) -> VGroup:
        """Tô nhiều mặt đa giác theo đúng thứ tự chiều sâu."""
        return self.depth_sort([(f, self.face(f, color, opacity)) for f in faces3])

    # dùng chung cài đặt với AxonometricProjector (chỉ phụ thuộc self.p)
    edge = AxonometricProjector.edge
    wireframe = AxonometricProjector.wireframe
    face = AxonometricProjector.face

    def shadow(self, pts3, opacity: float = 0.10, floor_z: float | None = None) -> Polygon:
        """Bóng mờ; `floor_z` (tuỳ chọn) ép các điểm xuống mặt phẳng z = floor_z."""
        pts3 = np.asarray(pts3, dtype=float)
        if floor_z is not None:
            pts3 = pts3.copy()
            pts3[:, 2] = floor_z
        return Polygon(*self.pts(pts3), fill_color=TEXT_MAIN, fill_opacity=opacity, stroke_width=0)

    def axes_xyz(self, length: float = 3.0, color: str = TEXT_MAIN, font_size: float = 32) -> VGroup:
        g = VGroup()
        o = self.p(0, 0, 0)
        for name, e in (("x", (1, 0, 0)), ("y", (0, 1, 0)), ("z", (0, 0, 1))):
            tip = self.p(*(np.array(e) * length))
            g.add(Arrow(o, tip, buff=0, color=color, stroke_width=3, tip_length=0.22,
                        max_tip_length_to_length_ratio=0.2))
            d = tip - o
            d = _unit(d) if np.linalg.norm(d) > 1e-6 else np.array([0.0, 1.0, 0.0])
            g.add(MathTex(name, font_size=font_size, color=color).move_to(tip + d * 0.3))
        dirs = [_unit(self._screen(e)) for e in np.eye(3)]
        away = -_unit(sum(dirs)) if np.linalg.norm(sum(dirs)) > 1e-6 else np.array([-1.0, -1.0, 0.0]) / np.sqrt(2)
        g.add(MathTex("O", font_size=font_size, color=color).move_to(o + away * 0.32))
        return g


def _view_dir(proj) -> np.ndarray:
    """Hướng chiếu (về phía mắt) của một phép chiếu song song bất kỳ có phương thức p()."""
    if hasattr(proj, "view_dir"):
        return _unit(np.asarray(proj.view_dir, dtype=float))
    o = proj.p(0, 0, 0)
    cols = np.array([proj.p(*e) - o for e in np.eye(3)])   # 3 x 3 (cột z = 0)
    k = np.cross(cols[:, 0], cols[:, 1])                    # nhân của ma trận chiếu 2 x 3
    if k @ np.ones(3) < 0:   # AxonometricProjector quy ước mắt ở góc phần tám (+,+,+)
        k = -k
    return _unit(k)


def _depth(proj, pt3) -> float:
    return proj.depth(pt3) if hasattr(proj, "depth") else float(np.asarray(pt3, dtype=float) @ _view_dir(proj))


def _arc(proj, f, t0: float, t1: float, color: str, hidden: bool, stroke_width: float | None = None) -> VMobject:
    """Cung cong 3D f(t) (t0 -> t1) chiếu xuống màn hình, nét liền hoặc nét đứt khuất."""
    vis_w = getattr(proj, "VISIBLE_W", 3.2)
    hid_w = getattr(proj, "HIDDEN_W", 2.0)
    hid_op = getattr(proj, "HIDDEN_OP", 0.6)
    n = max(8, int(abs(t1 - t0) / (2 * np.pi) * 160))
    pts = [proj.p(*f(t)) for t in np.linspace(t0, t1, n + 1)]
    curve = VMobject(color=color)
    curve.set_points_smoothly(pts)
    if not hidden:
        curve.set_stroke(color, width=stroke_width or vis_w)
        return curve
    curve.set_stroke(color, width=hid_w, opacity=hid_op)
    length = sum(np.linalg.norm(b - a) for a, b in zip(pts[:-1], pts[1:]))
    return DashedVMobject(curve, num_dashes=max(4, int(length / 0.2)), dashed_ratio=0.55)


def right_angle_3d(proj, vertex, u_dir, v_dir, size: float = 0.25, color: str = TEXT_SUB,
                   stroke_width: float = 2.0, check: bool = True) -> VMobject:
    """Ký hiệu góc vuông 3D đúng phối cảnh: hình bình hành P, P+d·u, P+d·u+d·v, P+d·v (d = size).

    u_dir, v_dir là 2 vector 3D THỰC dọc 2 cạnh của góc vuông (tự chuẩn hoá).
    Dùng được cho AxonometricProjector lẫn OrthoCamera3D.
    """
    P = np.asarray(vertex, dtype=float)
    u, v = _unit(np.asarray(u_dir, dtype=float)), _unit(np.asarray(v_dir, dtype=float))
    if check and abs(float(np.dot(u, v))) >= 1e-4:
        raise ValueError(f"right_angle_3d: u, v không vuông góc (u·v = {np.dot(u, v):.2e})")
    corners = [P + size * u, P + size * (u + v), P + size * v]
    mark = VMobject(color=color, stroke_width=stroke_width)
    mark.set_points_as_corners([proj.p(*c) for c in corners])
    mark.corners_3d = corners
    return mark


def coord_projections_3d(proj, pt3, color: str = TEXT_SUB, show_axes_ticks: bool = True) -> VGroup:
    """Đường gióng nét đứt cho M(x0, y0, z0) trong Oxyz.

    M -> H(x0, y0, 0); H -> (x0, 0, 0) song song Oy; H -> (0, y0, 0) song song Ox;
    M -> (0, 0, z0) song song mặt Oxy. Trả VGroup có `.foot` (toạ độ 3D của H) và `.ticks`.
    """
    x0, y0, z0 = (float(c) for c in pt3)
    M, H = np.array([x0, y0, z0]), np.array([x0, y0, 0.0])
    segs = [(M, H), (H, np.array([x0, 0.0, 0.0])), (H, np.array([0.0, y0, 0.0])), (M, np.array([0.0, 0.0, z0]))]
    g = VGroup()
    for a, b in segs:
        pa, pb = proj.p(*a), proj.p(*b)
        if np.linalg.norm(pb - pa) > 1e-3:
            g.add(DashedLine(pa, pb, color=color, stroke_width=1.8, stroke_opacity=0.85,
                             dash_length=0.10, dashed_ratio=0.55))
    ticks = VGroup()
    if show_axes_ticks:
        for q in ((x0, 0, 0), (0, y0, 0), (0, 0, z0), (x0, y0, 0)):
            if np.linalg.norm(q) > 1e-9:
                ticks.add(Dot(proj.p(*q), radius=0.05, color=color))
        g.add(ticks)
    g.foot, g.ticks = H, ticks
    return g


def _circle_param(center, r: float, a, b):
    c = np.asarray(center, dtype=float)
    return lambda t: c + r * (np.cos(t) * a + np.sin(t) * b)


def sphere_3d(proj, center, radius: float, color: str = BLUE, fill_color: str = BLUE_FILL,
              fill_opacity: float = 0.22, show_equator: bool = True) -> VGroup:
    """Mặt cầu: đường bao = ảnh của đường tròn lớn vuông góc tia chiếu (với OrthoCamera3D là
    đường tròn bán kính đúng radius * scale), xích đạo z = z_tâm nửa trước liền / nửa sau đứt, chấm tâm.

    Trả VGroup có `.outline`, `.equator`, `.center_dot`.
    """
    c = np.asarray(center, dtype=float)
    k = _view_dir(proj)
    if isinstance(proj, OrthoCamera3D):
        outline = Circle(radius=radius * proj.scale, color=color, stroke_width=proj.VISIBLE_W)
        outline.move_to(proj.p(*c))
    else:   # phép chiếu xiên: đường bao là ảnh elip của đường tròn lớn vuông góc hướng chiếu
        a = _unit(np.cross(k, [0, 0, 1]) if abs(k[2]) < 0.99 else np.cross(k, [1, 0, 0]))
        b = np.cross(k, a)
        outline = _arc(proj, _circle_param(c, radius, a, b), 0, 2 * np.pi, color, False)
    outline.set_fill(fill_color, opacity=fill_opacity)
    g = VGroup(outline)
    equator = VGroup()
    if show_equator:
        ex, ey = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
        f = _circle_param(c, radius, ex, ey)
        tm = np.arctan2(k[1], k[0])   # điểm xích đạo gần mắt nhất
        if np.hypot(k[0], k[1]) < 1e-6:   # nhìn thẳng từ trên/dưới: xích đạo trùng đường bao
            equator.add(_arc(proj, f, 0, 2 * np.pi, color, k[2] < 0, stroke_width=2.2))
        else:
            equator.add(_arc(proj, f, tm + np.pi / 2, tm + 3 * np.pi / 2, color, True))
            equator.add(_arc(proj, f, tm - np.pi / 2, tm + np.pi / 2, color, False, stroke_width=2.2))
        g.add(equator)
    dot = Dot(proj.p(*c), radius=0.06, color=color)
    g.add(dot)
    g.outline, g.equator, g.center_dot = outline, equator, dot
    return g


def _convex_hull_2d(pts) -> list:
    pts = sorted({(round(p[0], 9), round(p[1], 9)) for p in pts})
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def frustum_or_cone_3d(proj, base_center, r_bot: float, height: float, r_top: float = 0.0,
                       color: str = BLUE, fill_color: str = BLUE_FILL, fill_opacity: float = 0.14) -> VGroup:
    """Nón (r_top = 0), trụ (r_top = r_bot) hoặc nón cụt, trục song song Oz, đáy tại base_center.

    Đường sinh biên (silhouette) tính chính xác: pháp tuyến mặt xung quanh tại góc t là
    n(t) = (h cos t, h sin t, r_bot - r_top) và điều kiện tiếp tuyến n(t)·k = 0 (k: hướng chiếu).
    Mỗi cung của đường tròn đáy/nắp là nét liền nếu mặt xung quanh HOẶC mặt đáy/nắp kề nó
    quay về phía mắt, ngược lại là nét đứt khuất.

    Trả VGroup có `.fill`, `.base`, `.top`, `.generators`, `.tangent_params` (các góc t biên),
    `.tangent_points` (list cặp điểm 3D đáy - nắp/đỉnh của 2 đường sinh biên).
    """
    if r_bot < 0 or r_top < 0 or height <= 0:
        raise ValueError("frustum_or_cone_3d: cần r_bot, r_top >= 0 và height > 0")
    c0 = np.asarray(base_center, dtype=float)
    c1 = c0 + np.array([0.0, 0.0, height])
    ex, ey = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
    fb = _circle_param(c0, r_bot, ex, ey)
    ft = _circle_param(c1, r_top, ex, ey)
    k = _view_dir(proj)
    h, dr = float(height), float(r_bot - r_top)

    def lateral(t):   # > 0: mặt xung quanh tại góc t quay về phía mắt
        return h * (k[0] * np.cos(t) + k[1] * np.sin(t)) + dr * k[2]

    A = h * np.hypot(k[0], k[1])
    ts = []
    if A > 1e-9 and abs(dr * k[2]) < A:
        phi = np.arctan2(k[1], k[0])
        delta = np.arccos(-dr * k[2] / A)
        ts = [phi - delta, phi + delta]

    def rim(f, r, cap_visible):
        g = VGroup()
        if r <= 1e-9:
            return g
        if not ts:
            g.add(_arc(proj, f, 0, 2 * np.pi, color, not (cap_visible or lateral(0) > 0)))
            return g
        b0, b1 = ts
        for t0, t1 in ((b0, b1), (b1, b0 + 2 * np.pi)):
            vis = cap_visible or lateral((t0 + t1) / 2) > 0
            g.add(_arc(proj, f, t0, t1, color, not vis))
        return g

    base = rim(fb, r_bot, k[2] < 0)
    top = rim(ft, r_top, k[2] > 0)
    generators, tangent_points = VGroup(), []
    for t in ts:
        B, T = fb(t), ft(t)
        tangent_points.append((B, T))
        generators.add(Line(proj.p(*B), proj.p(*T), color=color,
                            stroke_width=getattr(proj, "VISIBLE_W", 3.2)))
    samples = np.linspace(0, 2 * np.pi, 181)
    pts2 = [proj.p(*fb(t))[:2] for t in samples] + [proj.p(*ft(t))[:2] for t in samples]
    hull = _convex_hull_2d(pts2)
    fill = Polygon(*[np.array([x, y, 0.0]) for x, y in hull], fill_color=fill_color,
                   fill_opacity=fill_opacity, stroke_width=0)
    g = VGroup(fill, base, top, generators)
    g.fill, g.base, g.top, g.generators = fill, base, top, generators
    g.tangent_params, g.tangent_points = ts, tangent_points
    return g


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
