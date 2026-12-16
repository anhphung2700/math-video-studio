"""StudioMathScene: khung 5 hồi, thoại đồng bộ song song, kiểm tra bố cục & mốc QA."""
from __future__ import annotations

import json
import math
import os
from pathlib import Path

from manim import Scene

from .theme import (
    BG, SAFE_X, ZONES, build_background, build_watermark, build_center_watermark,
)

PAUSE_NORMAL = 0.32
PAUSE_STEP = 0.72   # chuyển bước / chuyển hồi / trước đáp án cuối


class StudioMathScene(Scene):
    """Lớp cơ sở cho mọi bài: `from studio_core import *` rồi kế thừa."""

    def setup(self):
        self.camera.background_color = BG
        self.background = build_background()
        self.watermark = build_watermark()
        self.center_watermark = build_center_watermark()
        self.add(self.background, self.center_watermark, self.watermark)  # z: nền -100, logo giữa -50, chữ góc 1000
        audio_dir = os.environ.get("LESSON_AUDIO_DIR")
        self.audio_dir = Path(audio_dir) if audio_dir else None
        self.segments = {}
        if self.audio_dir and (self.audio_dir / "manifest.json").exists():
            data = json.loads((self.audio_dir / "manifest.json").read_text(encoding="utf-8"))
            self.segments = data["segments"]
        self._qa_marks: list[dict] = []

    # ------------------------------------------------------------------ #
    def speak(self, seg_id: str, *anims, pause: float = PAUSE_NORMAL, max_anim: float = 1.45):
        """Phát thoại song song với animation rồi chờ hết câu + nhịp nghỉ."""
        if seg_id not in self.segments:
            raise KeyError(f"Thiếu đoạn thoại '{seg_id}' trong manifest (LESSON_AUDIO_DIR={self.audio_dir}). "
                           "Chạy qua build.py để sinh TTS.")
        seg = self.segments[seg_id]
        duration = float(seg["duration"])
        self.add_sound(str(self.audio_dir / seg["file"]))
        anim_t = min(0.75 * duration, max_anim) if anims else 0.0
        if anims:
            self.play(*anims, run_time=anim_t)
        self.wait(max(0.05, duration - anim_t + pause))

    # ------------------------------------------------------------------ #
    def assert_layout_safe(self, mob, zone: str = "vung3", name: str = "object"):
        """Ném ValueError nếu mob tràn lề, tràn vùng, hoặc đè watermark."""
        if zone not in ZONES:
            raise ValueError(f"Vùng không hợp lệ '{zone}' (chọn: {', '.join(ZONES)})")
        lo, hi = ZONES[zone]
        l, r = mob.get_left()[0], mob.get_right()[0]
        b, t = mob.get_bottom()[1], mob.get_top()[1]
        if any(math.isnan(v) for v in (l, r, b, t)):
            raise ValueError(f"[{name}] bounding-box chứa NaN")
        tol = 1e-3
        errs = []
        if l < -SAFE_X - tol:
            errs.append(f"tràn lề trái x={l:.3f} < {-SAFE_X}")
        if r > SAFE_X + tol:
            errs.append(f"tràn lề phải x={r:.3f} > {SAFE_X}")
        if b < lo - tol:
            errs.append(f"tràn biên dưới y={b:.3f} < {lo} ({zone})")
        if t > hi + tol:
            errs.append(f"tràn biên trên y={t:.3f} > {hi} ({zone})")
        w = self.watermark
        if (l < w.get_right()[0] and r > w.get_left()[0]
                and b < w.get_top()[1] and t > w.get_bottom()[1]):
            errs.append("đè lên Watermark góc trên phải")
        if errs:
            raise ValueError(f"[{name}] vi phạm bố cục {zone}: " + "; ".join(errs) +
                             f" | bbox x[{l:.3f},{r:.3f}] y[{b:.3f},{t:.3f}]")

    # ------------------------------------------------------------------ #
    def mark_qa(self, tag: str):
        """Ghi mốc thời gian cuối Hồi/Bước để build.py chụp keyframe QA."""
        self._qa_marks.append({"tag": tag, "time": float(self.renderer.time)})
        path = Path(os.environ.get("QA_TS_PATH", "qa_timestamps.json"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"marks": self._qa_marks}, ensure_ascii=False, indent=2),
                        encoding="utf-8")
