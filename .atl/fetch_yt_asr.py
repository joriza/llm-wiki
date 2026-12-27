"""Fetch YouTube metadata + audio and transcribe with faster-whisper (timedtext-blocked fallback).

Usage: python fetch_yt_asr.py <video_id> --out <path> [--model small|base]
Downloads audio via yt-dlp (media CDN is NOT IP-blocked; timedtext is), transcribes
locally with faster-whisper, and writes a raw source file with [mm:ss] blocks.
Never modifies anything else; respects AGENTS.md raw conventions.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date

YTDLP = sys.executable
YTDLP_CMD = [YTDLP, "-m", "yt_dlp"]
PROXY = None


def metadata(video_id):
    cmd = [*YTDLP_CMD, "--js-runtimes", "node", "--impersonate", "chrome", "--dump-json", "--no-warnings",
           f"https://www.youtube.com/watch?v={video_id}"]
    if PROXY:
        cmd += ["--proxy", PROXY]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"metadata failed: {r.stderr[-400:]}")
    d = json.loads(r.stdout)
    return {
        "title": d.get("title"),
        "author": d.get("uploader") or d.get("channel"),
        "upload_date": d.get("upload_date"),  # YYYYMMDD
        "duration": d.get("duration"),
        "views": d.get("view_count"),
        "description": (d.get("description") or "").strip(),
    }


def download_audio(video_id, tmpd):
    out = os.path.join(tmpd, "audio")
    cmd = [*YTDLP_CMD, "--js-runtimes", "node", "--impersonate", "chrome", "-f", "ba/best",
           "-o", out + ".%(ext)s", "--no-warnings",
           f"https://www.youtube.com/watch?v={video_id}"]
    if PROXY:
        cmd += ["--proxy", PROXY]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1200)
    if r.returncode != 0:
        raise RuntimeError(f"audio download failed: {r.stderr[-400:]}")
    for f in os.listdir(tmpd):
        if f.startswith("audio."):
            return os.path.join(tmpd, f)
    raise RuntimeError("no audio file found")


def fmt_ts(seconds):
    s = int(round(seconds))
    return f"{s // 60:02d}:{s % 60:02d}"


def transcribe(audio_path, model_name="small"):
    import warnings
    warnings.filterwarnings("ignore")
    os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
    from faster_whisper import WhisperModel  # pyright: ignore[reportMissingImports]
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio_path, language="es", vad_filter=True)
    return list(segments), info


def blockify(segs):
    blocks = []
    buf, buf_start, buf_len = [], None, 0

    def flush():
        nonlocal buf, buf_start, buf_len
        if buf:
            text = re.sub(r"\s+", " ", " ".join(buf)).strip()
            if text:
                blocks.append((buf_start, text))
            buf, buf_start, buf_len = [], None, 0

    for sn in segs:
        text = sn.text.strip()
        if not text:
            continue
        if buf_start is None:
            buf_start = sn.start
        buf.append(text)
        buf_len += len(text) + 1
        if (buf_len >= 220 and re.search(r"[.!?…»\")]", text)) or buf_len >= 480:
            flush()
    flush()
    return blocks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video_id")
    parser.add_argument("--out", help="ruta de salida para el raw markdown")
    parser.add_argument("--model", default="small", help="modelo faster-whisper (default: small)")
    parser.add_argument("--proxy", help="proxy para yt-dlp")
    args = parser.parse_args()
    global PROXY
    video_id = args.video_id
    out_path = args.out
    model_name = args.model
    PROXY = args.proxy

    md = metadata(video_id)
    tmpd = tempfile.mkdtemp(prefix="fytasr_")
    try:
        audio = download_audio(video_id, tmpd)
        segs, info = transcribe(audio, model_name)
        blocks = blockify(segs)
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)

    dur = md.get("duration") or int(info.duration)
    publish = (md.get("upload_date") or "")
    if len(publish) == 8:
        publish = f"{publish[:4]}-{publish[4:6]}-{publish[6:]}"
    url = f"https://www.youtube.com/watch?v={video_id}"
    note = ("Transcripción generada localmente con faster-whisper (small) a partir del audio del vídeo, "
            "por bloqueo de IP en el endpoint de subtítulos de YouTube (timedtext 429). No es la transcripción "
            "literal del canal: puede contener errores de reconocimiento. Las marcas de tiempo indican el "
            "inicio aproximado de cada bloque.")
    lines = [
        f"# {md.get('title') or 'UNKNOWN'}",
        "",
        f"- **Fuente**: [Vídeo en YouTube]({url})",
        f"- **Canal**: {md.get('author') or 'UNKNOWN'}",
        f"- **Publicado**: {publish or 'UNKNOWN'}",
        f"- **Recopilado**: {date.today().isoformat()}",
        "- **Idioma**: español (audio, transcripción automática local con whisper)",
        f"- **Duración**: {fmt_ts(dur)}",
        "",
        f"> {note}",
        "",
        "---",
        "",
    ]
    for start, text in blocks:
        lines.append(f"[{fmt_ts(start)}] {text}")
        lines.append("")
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")
        print(f"WROTE: {out_path} ({len(blocks)} blocks)")
        print(f"META: title={md.get('title')} | author={md.get('author')} | date={publish} | dur={fmt_ts(dur)}")
    else:
        for k in ("title", "author", "upload_date", "duration"):
            print(f"{k.upper()}: {md.get(k)}")
        print("DESCRIPTION-START")
        print(md.get("description", ""))
        print("DESCRIPTION-END")
        for start, text in blocks:
            print(f"[{fmt_ts(start)}] {text}")


if __name__ == "__main__":
    main()
