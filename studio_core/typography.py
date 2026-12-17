"""LaTeX-first typography: căn baseline tuyệt đối, lưới lề trái, hộp, header & ghi chú ghim.

QUY TẮC: không bao giờ `VGroup(Text, MathTex).arrange(RIGHT)` - dùng `make_inline_row`.
"""
from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, NORMAL, BOLD, ITALIC, Line, MathTex, RoundedRectangle, Text, VGroup,
)

from .theme import (
    HAIRLINE, LEFT_COL_X, MAX_ROW_W, NOTE_GRAY, TEAL, TEXT_MAIN, TEXT_SUB, Z3_SOLUTION, resolve_vi_font,
)

FONT_VI = resolve_vi_font()
MATH_RATIO = 1.33  # khớp x-height Be Vietnam Pro với Computer Modern (1.18 làm công thức nhỏ hơn chữ ~30%)
STEP_LABEL_Y = 7.12
TITLE_Y = 6.48
HEADER_RULE_Y = 6.00
PIN_Y = 5.50
PIN_MAX_RIGHT = 4.5 - 80 / 120   # cách mép phải >= 80px @1080
_TALL_TOKENS = (r"\dfrac", r"\frac", r"\int", r"\sum", r"\sqrt", r"\prod", r"\binom", r"\lim", r"\left")


SERIF_FONT = "Latin Modern Roman"   # nét chữ LaTeX, đủ dấu tiếng Việt
SERIF_MATH_RATIO = 1.27             # x-height Latin Modern khớp Computer Modern


def use_text_font(font: str, math_ratio: float) -> None:
    """Đổi font chữ tiếng Việt cho toàn bộ typography (gọi 1 lần ở đầu file lesson)."""
    global FONT_VI, MATH_RATIO
    FONT_VI, MATH_RATIO = font, math_ratio


def use_serif_text() -> None:
    """Chế độ 'sách giáo khoa': toàn bộ chữ tiếng Việt dùng serif Latin Modern như LaTeX."""
    use_text_font(SERIF_FONT, SERIF_MATH_RATIO)


def _text(s: str, size: float, color: str, weight=NORMAL, slant=NORMAL) -> Text:
    return Text(s, font=FONT_VI, font_size=size, color=color, weight=weight, slant=slant)


def _baseline_text(s: str, size: float, color: str, weight, base_y: float, slant=NORMAL) -> Text:
    """Text đặt đúng baseline `base_y`, bất chấp dấu mũ cao hay chân chữ g,p,q,y."""
    t = _text(s, size, color, weight, slant)
    probe = _text("x" + s, size, color, weight, slant)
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


def make_title(title: str) -> VGroup:
    """Tiêu đề kiểu sách in: Sentence case, 1 màu mực #1E293B, 3-6 chữ, căn lề trái LEFT_COL_X.

    Trả về VGroup(chữ tiêu đề, đường kẻ mảnh #CBD5E1 ngăn header với hình vẽ).
    Nhãn bước nhỏ phía trên: dùng `make_step_label`.
    """
    if not isinstance(title, str):
        raise TypeError("make_title nhận 1 chuỗi duy nhất (không ghép 2 đoạn/2 màu)")
    words = title.split()
    if not 2 <= len(words) <= 6:
        raise ValueError(f"Tiêu đề nên 3-6 chữ, đang có {len(words)}: {title!r}")
    if title.upper() == title and any(c.isalpha() for c in title):
        raise ValueError(f"Cấm tiêu đề ALL CAPS, dùng Sentence case: {title!r}")
    text = _baseline_text(title, 42, TEXT_MAIN, BOLD, 0.0)
    if text.width > MAX_ROW_W:
        text.scale_to_fit_width(MAX_ROW_W)
    text.shift([LEFT_COL_X - text.get_left()[0], TITLE_Y - text.get_center()[1], 0])
    rule = Line([LEFT_COL_X, 0, 0], [LEFT_COL_X + MAX_ROW_W, 0, 0], color=HAIRLINE, stroke_width=1.2)
    rule.move_to([0, HEADER_RULE_Y, 0])
    return VGroup(text, rule)


def make_step_label(label: str) -> Text:
    """Nhãn bước siêu nhỏ màu xám #64748B ngay trên tiêu đề, vd 'Bước 2 · Hàm độ cao'."""
    t = _text(label, 22, TEXT_SUB)
    t.shift([LEFT_COL_X - t.get_left()[0], STEP_LABEL_Y - t.get_center()[1], 0])
    return t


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


_GLUE_LEFT = ",.;:)!?"


def make_paragraph(parts, width: float = MAX_ROW_W, text_size: float = 26, pitch: float | None = None,
                   color: str = TEXT_MAIN, weight=NORMAL, indent: float = 0.0) -> VGroup:
    """Đoạn văn chữ + LaTeX tự xuống dòng, thẳng baseline, lề trái LEFT_COL_X + indent.

    parts: ("t", chữ) | ("i", chữ nghiêng) | ("b", chữ đậm) | ("m", LaTeX) | ("br",) xuống dòng;
    phần tử thứ 3 (tuỳ chọn) là màu. Dấu , . ; : ) đầu chuỗi chữ được dính vào token trước.
    Trả về VGroup các dòng (mỗi dòng là VGroup token).
    """
    ideal = MATH_RATIO * text_size
    ref = _text("x", text_size, TEXT_MAIN, weight)
    base_y, xmid_y = ref.get_bottom()[1], ref.get_center()[1]
    space = 0.0048 * text_size
    pitch = 0.0215 * text_size if pitch is None else pitch
    width = width - indent
    tokens = []
    for part in parts:
        kind = part[0]
        if kind == "br":
            tokens.append((None, False))
            continue
        content = part[1]
        col = part[2] if len(part) > 2 else color
        if kind in ("t", "i", "b"):
            w = BOLD if kind == "b" else weight
            sl = ITALIC if kind == "i" else NORMAL
            for k, word in enumerate(content.split()):
                glue = k == 0 and content[:1] in _GLUE_LEFT
                tokens.append((_baseline_text(word, text_size, col, w, base_y, sl), glue))
        elif kind == "m":
            tokens.append((_baseline_math(content, ideal, col, base_y, xmid_y), False))
        else:
            raise ValueError(f"Loại phần tử không hợp lệ: {kind!r}")
    lines, cursor = [[]], None
    for mob, glue in tokens:
        if mob is None:
            lines.append([])
            cursor = None
            continue
        x = 0.0 if cursor is None else cursor + (0.02 if glue else space)
        if cursor is not None and not glue and x + mob.width > width:
            lines.append([])
            x = 0.0
        mob.shift([x - mob.get_left()[0], 0, 0])
        cursor = mob.get_right()[0]
        lines[-1].append(mob)
    rows = VGroup(*[VGroup(*ln) for ln in lines if ln])
    for k, row in enumerate(rows):
        row.shift([LEFT_COL_X + indent, -k * pitch, 0])
    return rows


def make_pin_note(parts) -> VGroup:
    """Ghim 1 ràng buộc cốt lõi dưới đường kẻ header: tối đa 8 chữ, 1 màu xám đậm, lề trái.

    parts: [("t","chữ"), ("m",r"LaTeX"), ...] - màu bị khóa về NOTE_GRAY; mỗi "m" tính 1 chữ.
    Dữ kiện đã có trên hình thì KHÔNG ghim lại.
    """
    flat = []
    n_words = 0
    for p in parts:
        flat.append((p[0], p[1], NOTE_GRAY))
        n_words += len(p[1].split()) if p[0] == "t" else 1
    if n_words > 8:
        raise ValueError(f"Ghi chú ghim tối đa 8 chữ, đang có {n_words}")
    row = make_inline_row(flat, text_size=26, buff=0.12)
    row.shift([LEFT_COL_X - row.get_left()[0], PIN_Y - row.get_center()[1], 0])
    if row.get_right()[0] > PIN_MAX_RIGHT:
        raise ValueError("Ghi chú ghim chạm mép phải (cách mép < 80px)")
    return row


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
