"""TTS giọng nam trầm (edge-tts) tuần tự có cache + mastering Broadcast bằng FFmpeg."""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import subprocess
from pathlib import Path

VOICE = "vi-VN-NamMinhNeural"
RATE = "+3%"
PITCH = "-2Hz"
GAP_SECONDS = 0.6
MAX_RETRIES = 6
GITHUB_LIMIT_MB = 48

TRIM_FILTER = (
    "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-45dB,areverse,"
    "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-45dB,areverse"
)  # chỉ cắt ĐẦU và CUỐI; KHÔNG stop_periods=-1 để giữ nhịp nghỉ dấu , .
AUDIO_FILTER = "highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2.2,loudnorm=I=-14:TP=-1.5:LRA=9"


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def probe_duration(path: Path) -> float:
    out = _run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                "-of", "default=nk=1:nw=1", str(path)]).stdout
    return float(out.strip())


def _norm_segments(segments) -> list[tuple[str, str]]:
    out = []
    for s in segments:
        if isinstance(s, dict):
            out.append((s["id"], s["text"]))
        else:
            out.append((s[0], s[1]))
    ids = [i for i, _ in out]
    if len(set(ids)) != len(ids):
        raise ValueError("Trùng seg_id trong danh sách đoạn thoại")
    return out


def _cache_key(text: str) -> str:
    return hashlib.sha256(f"{VOICE}|{RATE}|{PITCH}|{text}".encode("utf-8")).hexdigest()


def _network_kwargs() -> dict:
    """Tôn trọng proxy/CA của môi trường (edge-tts mặc định dùng certifi và bỏ qua proxy)."""
    import ssl

    import edge_tts.communicate as ec

    cafile = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if cafile and Path(cafile).exists() and hasattr(ec, "SSL_CTX"):
        ctx = ssl.create_default_context(cafile=cafile)
        ec.SSL_CTX = ctx
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    return {"proxy": proxy} if proxy else {}


async def _synthesize(text: str, raw: Path) -> None:
    import edge_tts

    last: Exception | None = None
    for attempt in range(MAX_RETRIES):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH,
                                       **_network_kwargs()).save(str(raw))
            if raw.exists() and raw.stat().st_size > 1000:
                return
            raise RuntimeError("edge-tts trả về file rỗng")
        except Exception as exc:  # noqa: BLE001 - mạng/websocket (vd. close code 1006)
            last = exc
            await asyncio.sleep(min(2 ** attempt, 30))
    raise RuntimeError(f"edge-tts thất bại sau {MAX_RETRIES} lần: {last!r}")


def _trim(raw: Path, out: Path) -> None:
    _run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", TRIM_FILTER,
          "-ar", "48000", "-ac", "1", str(out)])


async def _generate(segments, out_dir: Path) -> dict:
    sem = asyncio.Semaphore(1)  # tuần tự tuyệt đối
    results: dict[str, dict] = {}

    async def one(seg_id: str, text: str) -> None:
        async with sem:
            key = _cache_key(text)
            wav = out_dir / f"{key[:20]}.wav"
            cached = wav.exists() and wav.stat().st_size > 1000
            if not cached:
                raw = out_dir / f"{key[:20]}.raw.mp3"
                await _synthesize(text, raw)
                _trim(raw, wav)
                raw.unlink(missing_ok=True)
                await asyncio.sleep(GAP_SECONDS)
            results[seg_id] = {"file": wav.name, "duration": probe_duration(wav),
                               "text": text, "cached": cached}

    await asyncio.gather(*(one(i, t) for i, t in segments))
    return results


def generate_lesson_audio(segments, out_dir) -> dict:
    """Sinh (hoặc dùng lại cache) audio từng đoạn thoại, ghi manifest.json.

    segments: list {"id","text"} hoặc tuple (id, text).
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    segs = _norm_segments(segments)
    results = asyncio.run(_generate(segs, out_dir))
    manifest = {
        "voice": VOICE, "rate": RATE, "pitch": PITCH,
        "segments": {i: results[i] for i, _ in segs},
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                           encoding="utf-8")
    return manifest


def _encode(raw_mp4: Path, out_mp4: Path, crf: int) -> None:
    _run(["ffmpeg", "-y", "-v", "error", "-i", str(raw_mp4),
          "-af", AUDIO_FILTER,
          "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
          "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-r", "60",
          "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
          "-movflags", "+faststart", str(out_mp4)])


def master_video(raw_mp4, out_mp4) -> Path:
    """Studio Master: không nhạc nền, EQ/loudnorm giọng nam, x264 crf12 (<=48MB cho GitHub)."""
    raw_mp4, out_mp4 = Path(raw_mp4), Path(out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    for crf in (12, 14, 16, 18):  # 12 chuẩn; 14 theo yêu cầu; 16/18 chỉ khi vẫn quá lớn
        _encode(raw_mp4, out_mp4, crf)
        size_mb = out_mp4.stat().st_size / 1e6
        if size_mb <= GITHUB_LIMIT_MB:
            return out_mp4
        print(f"[master] crf {crf}: {size_mb:.1f} MB > {GITHUB_LIMIT_MB} MB, nén lại...")
    print(f"[master] CẢNH BÁO: file vẫn {size_mb:.1f} MB, GitHub có thể từ chối.")
    return out_mp4
