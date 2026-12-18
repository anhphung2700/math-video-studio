#!/usr/bin/env python3
"""Pipeline 2 pha: --qa (TTS + render nhanh + keyframe) -> --final (render master).

    python build.py lessons/<ten_bai>.py --qa
    python build.py lessons/<ten_bai>.py --final

Lesson file phải định nghĩa `SEGMENTS = [("id", "lời thoại"), ...]` và 1 lớp kế thừa StudioMathScene.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from studio_core.tts_ffmpeg import generate_lesson_audio, master_video  # noqa: E402


def load_lesson(path: Path):
    spec = importlib.util.spec_from_file_location(f"lesson_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "SEGMENTS"):
        sys.exit(f"{path} thiếu biến SEGMENTS = [(id, lời thoại), ...]")
    m = re.search(r"^class\s+(\w+)\(\s*StudioMathScene\s*\)", path.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"{path} không có lớp kế thừa StudioMathScene")
    lint_hoi1(mod, path)
    return mod.SEGMENTS, m.group(1)


# Cụm mở bài kiểu "template AI" bị cấm trong câu Hook s1_0
HOOK_BANNED = ("xin chào", "hôm nay", "chào các bạn", "cùng nhau", "hãy cùng", "rất thú vị", "rất hay",
               "đừng bỏ lỡ", "bí kíp", "siêu dễ", "siêu hay")
SUMMARY_WORDS = ("tóm tắt", "tóm lại", "nói gọn", "hiểu đơn giản", "nói cách khác", "tức là", "nghĩa là")


def _norm(text: str) -> str:
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower()).split())


def lint_hoi1(mod, path: Path) -> None:
    """Hồi 1 phải ĐỌC NGUYÊN VĂN TOÀN BỘ ĐỀ rồi mới sang Hồi 2 tóm tắt.

    - Đoạn thoại đầu tiên là Hook, id bắt đầu bằng "s1_".
    - Không đoạn "s1_*" nào được tóm tắt / diễn giải (cấm các cụm trong SUMMARY_WORDS).
    - Mọi đoạn "s1_*" phải đứng trước mọi đoạn "s2_*" trở đi.
    - Nếu lesson khai báo DE_BAI (toàn văn đề ở dạng đọc thành lời), từng câu của DE_BAI phải
      xuất hiện nguyên văn, đúng thứ tự, trong lời thoại Hồi 1 (sau câu Hook).
    """
    segs = mod.SEGMENTS
    errs = []
    if not segs or not segs[0][0].startswith("s1_"):
        errs.append('đoạn thoại đầu tiên phải là Hook của Hồi 1 (id "s1_...")')
    ids = [sid for sid, _ in segs]
    s1_idx = [i for i, sid in enumerate(ids) if sid.startswith("s1_")]
    later = [i for i, sid in enumerate(ids) if not sid.startswith("s1_")]
    if s1_idx and later and max(s1_idx) > min(later):
        errs.append("có đoạn s1_* nằm sau phần tóm tắt/giải; phải đọc xong toàn bộ đề rồi mới tóm tắt")
    for sid, text in segs:
        if sid.startswith("s1_"):
            hit = [w for w in SUMMARY_WORDS if w in text.lower()]
            if hit:
                errs.append(f'{sid}: Hồi 1 chỉ đọc nguyên văn đề, không tóm tắt/diễn giải ("{hit[0]}")')
    if segs:
        hook = segs[0][1]
        hit = [w for w in HOOK_BANNED if w in hook.lower()]
        if hit:
            errs.append(f'{segs[0][0]}: câu Hook không dùng cụm mở bài sáo rỗng ("{hit[0]}")')
        n_words = len(_norm(hook).split())
        if not 8 <= n_words <= 18:
            errs.append(f"{segs[0][0]}: câu Hook nên 10–16 chữ (hiện {n_words} chữ)")
    de_bai = getattr(mod, "DE_BAI", None)
    if de_bai is None:
        errs.append("chưa khai báo DE_BAI (toàn văn đề dạng lời đọc) nên không kiểm được việc đọc đủ nguyên văn đề")
    else:
        spoken = _norm(" ".join(t for sid, t in segs[1:] if sid.startswith("s1_")))
        pos = 0
        for sent in re.split(r"(?<=[.?!;:])\s+", de_bai.strip()):
            ns = _norm(sent)
            if not ns:
                continue
            k = spoken.find(ns, pos)
            if k < 0:
                errs.append(f'Hồi 1 chưa đọc nguyên văn (hoặc sai thứ tự) câu đề: "{sent.strip()[:90]}"')
            else:
                pos = k + len(ns)
    if errs:
        sys.exit(f"[lint] {path.name} vi phạm quy tắc Hồi 1:\n  - " + "\n  - ".join(errs))


def run_manim(lesson: Path, scene: str, media_dir: Path, res: str, fps: int, out_name: str,
              audio_dir: Path, qa_ts: Path) -> Path:
    shutil.rmtree(media_dir, ignore_errors=True)
    env = dict(os.environ, PYTHONPATH=f"{ROOT}{os.pathsep}{os.environ.get('PYTHONPATH', '')}",
               STUDIO_RES=res, STUDIO_FPS=str(fps),
               LESSON_AUDIO_DIR=str(audio_dir), QA_TS_PATH=str(qa_ts))
    cmd = [sys.executable, "-m", "manim", "render", "-v", "ERROR", "--progress_bar", "none",
           "--disable_caching", "-r", res, "--fps", str(fps),
           "--media_dir", str(media_dir), "-o", out_name, str(lesson), scene]
    print("[manim]", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, env=env, check=True)
    videos = [p for p in media_dir.rglob(f"{out_name}.mp4") if "partial_movie_files" not in p.parts]
    if not videos:
        sys.exit("Không tìm thấy video Manim vừa render")
    return videos[0]


def ffprobe_json(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format",
                          "-show_streams", str(path)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def report(path: Path) -> None:
    info = ffprobe_json(path)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    num, den = (int(x) for x in v["r_frame_rate"].split("/"))
    fmt = info["format"]
    print("\n===== BÁO CÁO VIDEO =====")
    print(f"Đường dẫn : {path}")
    print(f"Thời lượng: {float(fmt['duration']):.2f} s")
    print(f"Độ phân giải: {v['width']}x{v['height']}")
    print(f"FPS       : {num / den:.2f}")
    print(f"Bitrate   : {int(fmt['bit_rate']) / 1e6:.2f} Mbps")
    print(f"Dung lượng: {path.stat().st_size / 1e6:.2f} MB")


def do_qa(lesson: Path, name: str, scene: str, audio_dir: Path) -> None:
    qa_ts = ROOT / "media" / f"{name}_qa_timestamps.json"
    qa_ts.parent.mkdir(parents=True, exist_ok=True)
    qa_ts.unlink(missing_ok=True)
    video = run_manim(lesson, scene, ROOT / "media" / f"{name}_qa", "540,960", 15,
                      f"{name}_qa", audio_dir, qa_ts)
    if not qa_ts.exists():
        sys.exit("Không có mốc QA: lesson cần gọi self.mark_qa(...) ở cuối mỗi Hồi/Bước")
    marks = json.loads(qa_ts.read_text(encoding="utf-8"))["marks"]
    duration = float(ffprobe_json(video)["format"]["duration"])
    out_dir = ROOT / "assets" / name
    shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(parents=True)
    paths = []
    for i, m in enumerate(marks, 1):
        t = max(0.0, min(m["time"], duration) - 0.1)
        tag = re.sub(r"[^\w\-]+", "_", m["tag"]).strip("_") or "mark"
        png = out_dir / f"qa_{i:02d}_{tag}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video),
                        "-frames:v", "1", str(png)], check=True)
        paths.append(png)
    print("\n===== ẢNH KEYFRAME QA - BẮT BUỘC MỞ XEM TỪNG ẢNH =====")
    for p in paths:
        print(p)


def print_download_links(name: str) -> None:
    """In link tải 1 chạm (raw) và link thư mục output trên GitHub."""
    def git(*a: str) -> str:
        try:
            return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True,
                                  check=True).stdout.strip()
        except Exception:
            return ""
    branch = git("rev-parse", "--abbrev-ref", "HEAD") or "main"
    repo = "anhphung2700/math-video-studio"
    base = f"https://github.com/{repo}"
    video = ROOT / "output" / f"{name}_final.mp4"
    if not video.exists():
        print(f"LỖI: không thấy {video}")
        return
    print(f"\nBẮT BUỘC push: git add -f output/{name}_final.mp4 && git ls-files output/{name}_final.mp4")
    print("\n===== LINK TẢI (sau khi push) =====")
    print(f"Link tải trực tiếp: {base}/raw/{branch}/output/{name}_final.mp4")
    print(f"Link thư mục output: {base}/tree/{branch}/output")


def do_final(lesson: Path, name: str, scene: str, audio_dir: Path) -> None:
    qa_ts = ROOT / "media" / f"{name}_final_timestamps.json"
    raw = run_manim(lesson, scene, ROOT / "media" / f"{name}_final", "1080,1920", 60,
                    f"{name}_raw", audio_dir, qa_ts)
    out = ROOT / "output" / f"{name}_final.mp4"
    master_video(raw, out)
    report(out)
    print_download_links(name)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lesson", type=Path)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--qa", action="store_true")
    mode.add_argument("--final", action="store_true")
    args = ap.parse_args()

    lesson = args.lesson.resolve()
    name = lesson.stem
    segments, scene = load_lesson(lesson)
    audio_dir = ROOT / "audio" / name
    manifest = generate_lesson_audio(segments, audio_dir)  # --final: cache => không gọi lại edge-tts
    total = sum(s["duration"] for s in manifest["segments"].values())
    print(f"[tts] {len(segments)} đoạn, tổng thoại {total:.1f}s -> {audio_dir}")
    (do_qa if args.qa else do_final)(lesson, name, scene, audio_dir)


if __name__ == "__main__":
    main()
