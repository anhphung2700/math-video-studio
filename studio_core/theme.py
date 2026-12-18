"""Hệ thị giác Pastel Studio Master: cấu hình Manim, bảng màu, bố cục 4 vùng, nền, watermark."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

from manim import (
    ORIGIN, ImageMobject, Line, Rectangle, TexTemplate, Text, VGroup, config,
)

# --------------------------------------------------------------------------- #
# Bảng màu Pastel Editorial Light
# --------------------------------------------------------------------------- #
BG = "#FAF8F4"
GRID = "#E5E7EB"
GRID_STROKE_WIDTH = 0.9
GRID_STROKE_OPACITY = 0.45
GRID_STEP = 0.5

TEXT_MAIN = "#1E293B"
TEXT_SUB = "#64748B"

BLUE, BLUE_FILL, BLUE_FILL_OPACITY = "#3B82F6", "#93C5FD", 0.35        # đường chính / dữ kiện A
ORANGE, ORANGE_FILL, ORANGE_FILL_OPACITY = "#F97316", "#FDBA74", 0.35  # đường phụ / dữ kiện B
PURPLE, PURPLE_FILL, PURPLE_FILL_OPACITY = "#8B5CF6", "#DDD6FE", 0.45  # phần chung / điểm đặc biệt
PINK, PINK_FILL, PINK_FILL_OPACITY = "#EC4899", "#FBCFE8", 0.45        # đối tượng thứ 4
TEAL = "#0D9488"    # viền hộp câu hỏi / chốt bước
AMBER = "#D97706"   # điểm nhấn
ANS_BG = "#FEF3C7"
ANS_BORDER = "#F59E0B"
HAIRLINE = "#CBD5E1"
NOTE_GRAY = "#475569"   # ghi chú ghim 1 cụm ngắn (xám đậm)

# --------------------------------------------------------------------------- #
# Bố cục 4 vùng chuẩn 9:16 (đơn vị Manim; y từ -8.0 đến +8.0)
# Mỗi vùng là tuple (y_thấp, y_cao).
# --------------------------------------------------------------------------- #
FRAME_W, FRAME_H = 9.0, 16.0
SAFE_X = 3.85                      # lề an toàn trái/phải (>= 70px @1080)
LEFT_COL_X = -3.78
MAX_ROW_W = 7.56                   # <= 88% khung hình
Z1_HEADER = (6.08, 7.95)           # 0%  -> 12%
Z2_STAGE = (-0.64, 5.76)           # 14% -> 54%
Z3_SOLUTION = (-5.76, -0.96)       # 56% -> 86%
Z4_BOTTOM_SAFE = (-8.0, -5.92)     # 87% -> 100% (chỉ CTA nhẹ Hồi 1 & 6)
ZONES = {
    "vung1": Z1_HEADER, "vung2": Z2_STAGE, "vung3": Z3_SOLUTION, "vung4": Z4_BOTTOM_SAFE,
    "vung2_3": (Z3_SOLUTION[0], Z2_STAGE[1]),   # trang toàn văn đề bài (Hồi 1), không có hình vẽ
}
WATERMARK_MAX_RIGHT = 3.92
WATERMARK_MAX_TOP = 7.82
WATERMARK_OPACITY = 1.0   # logo góc phải hiện rõ, sáng (thay logo chìm 0.03 giữa khung)

# --------------------------------------------------------------------------- #
# Font tiếng Việt
# --------------------------------------------------------------------------- #
PREFERRED_FONT = "Be Vietnam Pro"
FALLBACK_FONT = "DejaVu Sans"


def resolve_vi_font() -> str:
    """Ưu tiên Be Vietnam Pro (kiểm tra bằng fc-list), fallback DejaVu Sans."""
    try:
        out = subprocess.run(
            ["fc-list", ":family"], capture_output=True, text=True, timeout=20
        ).stdout
        if PREFERRED_FONT.lower() in out.lower():
            return PREFERRED_FONT
    except (OSError, subprocess.SubprocessError):
        pass
    return FALLBACK_FONT


BRAND_FONT = resolve_vi_font()

# --------------------------------------------------------------------------- #
# LaTeX template
# --------------------------------------------------------------------------- #
STUDIO_TEX_TEMPLATE = TexTemplate()
STUDIO_TEX_TEMPLATE.add_to_preamble(r"\usepackage{amsmath,amssymb,mathtools,xcolor}")

# --------------------------------------------------------------------------- #
# Cấu hình Manim cố định (QA có thể hạ độ phân giải qua biến môi trường)
# --------------------------------------------------------------------------- #
def _apply_config() -> None:
    w, h = (int(v) for v in os.environ.get("STUDIO_RES", "1080,1920").split(","))
    config.pixel_width = w
    config.pixel_height = h
    config.frame_width = FRAME_W
    config.frame_height = FRAME_H
    config.frame_rate = int(os.environ.get("STUDIO_FPS", "60"))
    config.background_color = BG
    config.tex_template = STUDIO_TEX_TEMPLATE


_apply_config()


# --------------------------------------------------------------------------- #
# Nền & watermark
# --------------------------------------------------------------------------- #
def build_background() -> VGroup:
    """Nền kem #FAF8F4 + lưới siêu mảnh #E5E7EB phủ toàn khung hình."""
    plate = Rectangle(
        width=FRAME_W + 0.2, height=FRAME_H + 0.2,
        fill_color=BG, fill_opacity=1, stroke_width=0,
    )
    lines = VGroup()
    style = dict(color=GRID, stroke_width=GRID_STROKE_WIDTH, stroke_opacity=GRID_STROKE_OPACITY)
    n_x = int(FRAME_W / 2 / GRID_STEP)
    n_y = int(FRAME_H / 2 / GRID_STEP)
    for i in range(-n_x, n_x + 1):
        x = i * GRID_STEP
        lines.add(Line([x, -FRAME_H / 2, 0], [x, FRAME_H / 2, 0], **style))
    for j in range(-n_y, n_y + 1):
        y = j * GRID_STEP
        lines.add(Line([-FRAME_W / 2, y, 0], [FRAME_W / 2, y, 0], **style))
    bg = VGroup(plate, lines)
    bg.set_z_index(-100)
    return bg


CORNER_LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "brand" / "logo_corner.png"
CORNER_LOGO_HEIGHT = 0.95   # ~114px @1080x1920: rõ nét nhưng không lấn tiêu đề (đáy logo > đỉnh tiêu đề)


def build_watermark():
    """Logo kênh Ga Toán Học ở góc trên phải: ảnh màu đầy đủ, rõ và sáng (opacity 1), không khung.

    Đặt trong Vùng 1 (header), mép phải x = WATERMARK_MAX_RIGHT, mép trên y = WATERMARK_MAX_TOP;
    đáy logo nằm trên đỉnh tiêu đề `make_title` nên không đè chữ. z_index 1000 để luôn nổi trên cùng.
    """
    logo = ImageMobject(str(CORNER_LOGO_PATH))
    logo.set_height(CORNER_LOGO_HEIGHT)
    logo.set_opacity(WATERMARK_OPACITY)
    logo.shift([WATERMARK_MAX_RIGHT - logo.get_right()[0],
                WATERMARK_MAX_TOP - logo.get_top()[1], 0])
    logo.set_z_index(1000)
    return logo


CENTER_WM_PATH = Path(__file__).resolve().parent.parent / "assets" / "brand" / "logo_watermark.png"
CENTER_WM_WIDTH = 5.4
CENTER_WM_OPACITY = 0.03
CENTER_WM_Z = -50


def build_center_watermark():
    """(Cũ, không còn dùng mặc định) Logo chìm mờ giữa khung. Giữ lại để lesson cũ gọi không lỗi."""
    logo = ImageMobject(str(CENTER_WM_PATH))
    logo.set_width(CENTER_WM_WIDTH)
    logo.move_to(ORIGIN)
    logo.set_opacity(CENTER_WM_OPACITY)
    logo.set_z_index(CENTER_WM_Z)
    return logo
