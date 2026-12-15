"""LaTeX-first typography: căn baseline tuyệt đối, lưới lề trái, hộp & dải tóm tắt.

QUY TẮC: không bao giờ `VGroup(Text, MathTex).arrange(RIGHT)` - dùng `make_inline_row`.
"""
from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, NORMAL, BOLD, Line, MathTex, RoundedRectangle, Text, VGroup,
)

from .theme import (
    HAIRLINE, LEFT_COL_X, MAX_ROW_W, TEAL, TEXT_MAIN, Z3_SOLUTION, resolve_vi_font,
)

FONT_VI = resolve_vi_font()
MATH_RATIO = 1.33  # khớp x-height Be Vietnam Pro với Computer Modern (1.18 làm công thức nhỏ hơn chữ ~30%)
STRIP_Y = 5.42
TITLE_Y = 6.55
TITLE_MAX_W = 7.4
_TALL_TOKENS = (r"\dfrac", r"\frac", r"\int", r"\sum", r"\sqrt", r"\prod", r"\binom", r"\lim", r"\left")


def _text(s: str, size: float, color: str, weight=NORMAL) -> Text:
    return Text(s, font=FONT_VI, font_size=size, color=color, weight=weight)


def _baseline_text(s: str, size: float, color: str, weight, base_y: float) -> Text:
    """Text đặt đúng baseline `base_y`, bất chấp dấu mũ cao hay chân chữ g,p,q,y."""
    t = _text(s, size, color, weight)
    probe = _text("x" + s, size, color, weight)
    off = probe[1:].get_bottom()[1] - probe[0].get_bottom()[1]  # độ thò xuống dưới baseline thật
    t.shift([0, base_y + off - t.get_bottom()[1], 0])
    return t


def _baseline_math(expr: str, size: float, color: str, base_y: float, xmid_y: float) -> MathTex:
    """MathTex đặt theo trục toán (biểu thức cao) hoặc baseline (biểu thức thường)."""
    m = MathTex(expr, font_size=size, color=color)
    if any(tok in expr for tok in _TALL_TOKENS):
        probe = MathTex("=", expr, font_size=size)
        off = probe[1].get_center()[1] - probe[0].get_center()[1]  # tâm biểu thức so với trục "="
        m.shift([0, xmid_y + off - m.get_center()[1], 0])
    else:
        probe = MathTex("x", expr, font_size=size)
        off = probe[1].get_bottom()[1] - probe[0].get_bottom()[1]
        m.shift([0, base_y + off - m.get_bottom()[1], 0])
    return m


def make_inline_row(parts, text_size: float = 30, math_size: float | None = None,
                    buff: float = 0.13, weight=NORMAL) -> VGroup:
    """Một dòng chữ + LaTeX thẳng baseline.

    parts: [("t", "nhãn Việt", color?), ("m", r"LaTeX", color?), ...]
    """
    ideal = MATH_RATIO * text_size
    if math_size is None or abs(math_size - ideal) > 0.08 * ideal:
        math_size = ideal  # khóa tỷ lệ cỡ chữ
    ref = _text("x", text_size, TEXT_MAIN, weight)
    base_y, xmid_y = ref.get_bottom()[1], ref.get_center()[1]

    items, cursor = [], None
    for part in parts:
        kind, content = part[0], part[1]
        color = part[2] if len(part) > 2 else TEXT_MAIN
        if kind == "t":
            content = content.strip()
            if not content:
                continue
            mob = _baseline_text(content, text_size, color, weight, base_y)
        elif kind == "m":
            mob = _baseline_math(content, math_size, color, base_y, xmid_y)
        else:
            raise ValueError(f"Loại phần tử không hợp lệ: {kind!r} (chỉ 't' hoặc 'm')")
        if cursor is not None:
            mob.shift([cursor + buff - mob.get_left()[0], 0, 0])
        cursor = mob.get_right()[0]
        items.append(mob)
    row = VGroup(*items)
    row.baseline_y = base_y
    return row


def make_title(part1: str, part2: str, color1: str = TEXT_MAIN, color2: str = TEAL) -> VGroup:
    """Tiêu đề 2-5 chữ phối 2 màu, căn giữa y=6.55, tự co nếu dài."""
    row = make_inline_row([("t", part1, color1), ("t", part2, color2)],
                          text_size=44, buff=0.18, weight=BOLD)
    if row.width > TITLE_MAX_W:
        row.scale_to_fit_width(TITLE_MAX_W)
    row.move_to([0, TITLE_Y, 0])
    return row


def _stack_left(rows, x0: float, top_y: float, buff: float) -> None:
    cursor = top_y
    for row in rows:
        row.shift([x0 - row.get_left()[0], cursor - row.get_top()[1], 0])
        cursor = row.get_bottom()[1] - buff


def layout_left_column(rows, top_y: float = -1.18, buff: float = 0.30, indent: float = 0.0) -> VGroup:
    """Khóa mọi dòng vào một trục lề trái LEFT_COL_X + indent."""
    x0 = LEFT_COL_X + indent
    max_w = MAX_ROW_W - indent
    rows = list(rows)
    for row in rows:
        if row.width > max_w:
            row.scale_to_fit_width(max_w)
            row.align_to([x0, 0, 0], LEFT)  # BẮT BUỘC: scale co về tâm sẽ làm lệch lề
    _stack_left(rows, x0, top_y, buff)
    return VGroup(*rows)


def _split_equation(src: str, anchor: str, math_size: float, color: str):
    idx = src.find(anchor)
    if idx < 0:
        return MathTex(src, font_size=math_size, color=color), None
    lhs, rhs = src[:idx].strip(), src[idx + len(anchor):].strip()
    pieces = [p for p in (lhs, anchor, rhs) if p]
    mob = MathTex(*pieces, font_size=math_size, color=color)
    return mob, (1 if lhs else 0)


def align_equation_chain(eq_rows, anchor_sign: str = "=", top_y: float | None = None,
                         buff: float = 0.30, math_size: float = 36, color: str = TEXT_MAIN) -> VGroup:
    """Căn thẳng cột dọc theo dấu =, \\Leftrightarrow, \\Rightarrow...

    eq_rows: list chuỗi LaTeX (tách tại anchor đầu tiên) hoặc MathTex đã tách sẵn
    (anchor tìm bằng get_part_by_tex). Dòng bắt đầu bằng anchor có vế trái rỗng.
    """
    top_y = Z3_SOLUTION[1] - 0.22 if top_y is None else top_y
    rows, anchors = [], []
    for item in eq_rows:
        if isinstance(item, str):
            mob, ai = _split_equation(item, anchor_sign, math_size, color)
            anchor = mob[ai] if ai is not None else mob[0]
        else:
            mob = item
            try:
                anchor = mob.get_part_by_tex(anchor_sign)
            except Exception:
                anchor = mob[0]
        rows.append(mob)
        anchors.append(anchor)
    lead = max(a.get_center()[0] - r.get_left()[0] for r, a in zip(rows, anchors))
    cursor = top_y
    for r, a in zip(rows, anchors):
        dx = (LEFT_COL_X + lead) - a.get_center()[0]
        r.shift([dx, cursor - r.get_top()[1], 0])
        cursor = r.get_bottom()[1] - buff
    block = VGroup(*rows)
    if block.width > MAX_ROW_W:
        block.scale_to_fit_width(MAX_ROW_W)
        block.shift([LEFT_COL_X - block.get_left()[0], top_y - block.get_top()[1], 0])
    return block


def make_strip_summary(parts) -> VGroup:
    """Dải tóm tắt dữ kiện siêu mảnh ở y=5.42 (Hồi 3): 1 dòng chữ-LaTeX trên 1 đường kẻ mảnh."""
    row = make_inline_row(parts, text_size=24, buff=0.1)
    if row.width > MAX_ROW_W:
        row.scale_to_fit_width(MAX_ROW_W)
    row.move_to([0, STRIP_Y, 0])
    rule = Line([-MAX_ROW_W / 2, 0, 0], [MAX_ROW_W / 2, 0, 0], color=HAIRLINE, stroke_width=1.0)
    rule.move_to([0, row.get_bottom()[1] - 0.14, 0])
    return VGroup(row, rule)


def make_box(content, border_color: str = TEAL, fill_color: str = "#FFFFFF",
             fill_opacity: float = 0.94, pad_x: float = 0.35, pad_y: float = 0.22) -> VGroup:
    """Hộp câu hỏi / khung chốt bước / hộp đáp án. Nền nằm SAU chữ, căn giữa x=0."""
    content.move_to([0, content.get_center()[1], 0])
    box = RoundedRectangle(
        corner_radius=0.2,
        width=content.width + 2 * pad_x, height=content.height + 2 * pad_y,
        fill_color=fill_color, fill_opacity=fill_opacity,
        stroke_color=border_color, stroke_width=2.4,
    )
    box.move_to(content)
    return VGroup(box, content)
