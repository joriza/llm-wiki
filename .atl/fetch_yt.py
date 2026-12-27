# -*- coding: utf-8 -*-
"""Fetch YouTube metadata + transcript as timestamped blocks.

Usage: python fetch_yt.py <video_id>
Prints a metadata header, then [mm:ss] blocks of the transcript.
Prefers manually-created Spanish subtitles; falls back to auto-generated.
Never modifies anything; output to stdout only.
"""
import json
import os
import re
import subprocess
import sys

import requests

# Salida UTF-8 siempre: titulos/descripciones con emojis crashean stdout cp1252 (Windows).
sys.stdout = __import__('io').TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# yt-dlp executable (venv hermes) and fallback chain of player clients.
YTDLP = sys.executable  # antes: ejecutable del venv hermes (eliminado); ahora python -m yt_dlp
YTDLP_CLIENTS = ["mweb", "web_embedded", "ios"]
PROXY = None  # set from --proxy

UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept-Language": "es-ES,es;q=0.9",
}


def ytdlp_transcript(video_id):
    """Fetch auto subs via yt-dlp; return (lang_label, [(start_sec, text), ...])."""
    import tempfile, os, glob

    tmpd = tempfile.mkdtemp(prefix="fyt_")
    cmd = [
        YTDLP, "-m", "yt_dlp", "--skip-download", "--write-auto-subs", "--write-subs",
        "--sub-langs", "es.*,en.*", "--sub-format", "vtt/srt/best",
        "--no-warnings", "--quiet",
    ]
    if PROXY:
        cmd += ["--proxy", PROXY]
    sa = os.environ.get("FYT_SOURCE")
    if sa:
        cmd += ["--source-address", sa]
    cmd += ["--js-runtimes", "node"]
    # Cookies de Firefox (perfil real): levanta el 429 de timedtext tras bloqueo de IP.
    try:
        cmd += ["--cookies-from-browser", "firefox"]
    except Exception:
        pass
    # Cliente por defecto primero (sin extractor-args): evita el 429 de timedtext via
    # FYT_SOURCE (ruta celular); mweb/web_embedded/ios quedan como fallbacks.
    for client in [None] + YTDLP_CLIENTS:
        c = cmd + (["--extractor-args", f"youtube:player_client={client}"] if client else [])
        c += ["-o", os.path.join(tmpd, "subs"), f"https://www.youtube.com/watch?v={video_id}"]
        r = subprocess.run(c, capture_output=True, text=True, timeout=180)
        files = glob.glob(os.path.join(tmpd, "subs*.vtt")) + glob.glob(os.path.join(tmpd, "subs*.srt"))
        if files:
            break
        if r.returncode != 0 and "429" in (r.stderr or ""):
            raise RuntimeError("429 from YouTube (yt-dlp, client %s)" % client)
    else:
        if not files:
            raise RuntimeError("no subtitles via yt-dlp (all clients failed)")
    path = files[0]
    kind = "auto" if ".vtt" in path else "sub"
    mlang = re.search(r"\.(es|en)[.-]", path)
    lang = "%s (yt-dlp)" % (mlang.group(1) if mlang else "es")
    cues = []
    ts = re.compile(r"(\d+):(\d+):(\d+)[.,](\d+)\s*-->")
    text = open(path, encoding="utf-8", errors="replace").read().splitlines()
    for i, line in enumerate(text):
        m = ts.search(line)
        if not m:
            continue
        start = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        # collect following lines until blank
        buf = []
        for l2 in text[i + 1:]:
            if not l2.strip():
                break
            if "-->" in l2 or re.match(r"^\d+$", l2.strip()) or l2.strip().startswith(("WEBVTT", "Kind:", "Language:")):
                break
            buf.append(l2)
        t = " ".join(buf)
        t = re.sub(r"<[^>]+>", "", t)  # strip tags (<c>, <00:00:01.000>)
        t = t.replace("&nbsp;", " ").replace("&#39;", "'").replace("&amp;", "&")
        t = t.strip()
        if t:
            cues.append((start, t))
    return lang, cues



def get_player_response(video_id):
    r = requests.get(
        f"https://www.youtube.com/watch?v={video_id}&hl=es",
        headers=UA,
        timeout=30,
    )
    r.raise_for_status()
    html = r.text
    m = re.search(r"ytInitialPlayerResponse\s*=\s*", html)
    if not m:
        return None, None
    start = m.end()
    try:
        data, _ = json.JSONDecoder().raw_decode(html[start:])
    except ValueError:
        return None, None
    m2 = re.search(r"ytInitialData\s*=\s*", html)
    ytdata = None
    if m2:
        try:
            ytdata, _ = json.JSONDecoder().raw_decode(html[m2.end():])
        except ValueError:
            ytdata = None
    return data, ytdata


class _Cue:
    def __init__(self, start, text):
        self.start = start
        self.text = text


def get_transcript(video_id):
    """Primary: youtube-transcript-api. Fallback: yt-dlp VTT (block use; spacing >= 60 s)."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi

        api = YouTubeTranscriptApi()
        tlist = api.list(video_id)
        trs = list(tlist)
        if not trs:
            raise RuntimeError("no transcripts available")

        def rank(t):
            lang = (t.language_code or "").lower()
            es = lang.startswith("es")
            pref = {"es-es": 0, "es-419": 1, "es": 1, "es-us": 2, "es-mx": 2}
            lang_score = pref.get(lang, 3 if not es else 2)
            return (0 if (es and not t.is_generated) else 1, lang_score, 0 if not t.is_generated else 1)

        trs.sort(key=rank)
        t = trs[0]
        fetched = t.fetch()
        return f"{t.language_code} ({'auto' if t.is_generated else 'manual'})", t.is_generated, fetched.snippets
    except Exception as e:
        sys.stderr.write(f"[fallback yt-dlp: {type(e).__name__}: {e}]\n")
        lang, cues = ytdlp_transcript(video_id)
        return f"{lang} (yt-dlp, auto)", True, [_Cue(s, t) for s, t in cues]


def fmt_ts(seconds):
    s = int(round(seconds))
    return f"{s // 60:02d}:{s % 60:02d}"


def blockify(snippets):
    """Group transcript snippets into readable blocks starting at [mm:ss]."""
    blocks = []
    buf = []
    buf_start = None
    buf_len = 0

    def flush():
        nonlocal buf, buf_start, buf_len
        if buf:
            text = " ".join(x.strip() for x in buf if x.strip())
            text = re.sub(r"\s+", " ", text)
            if text:
                blocks.append((buf_start, text))
            buf = []
            buf_start = None
            buf_len = 0

    for sn in fetched if False else snippets:
        start = sn.start
        text = sn.text.replace("\n", " ").strip()
        if not text:
            continue
        if buf_start is None:
            buf_start = start
        buf.append(text)
        buf_len += len(text) + 1
        ends_sentence = bool(re.search(r"[.!?…»\"\)]$", text))
        if (buf_len >= 220 and ends_sentence) or buf_len >= 480:
            flush()
    flush()
    return blocks


def main():
    video_id = sys.argv[1]
    args = sys.argv[2:]
    out_path = None
    slug = None
    global PROXY
    if "--out" in args:
        out_path = args[args.index("--out") + 1]
    if "--slug" in args:
        slug = args[args.index("--slug") + 1]
    if "--proxy" in args:
        PROXY = args[args.index("--proxy") + 1]
    pr, ytdata = get_player_response(video_id)
    vd = (pr or {}).get("videoDetails", {})
    mf = ((pr or {}).get("microformat", {}) or {}).get("playerMicroformatRenderer", {})

    title = vd.get("title") or mf.get("title", {}).get("simpleText") or "UNKNOWN"
    author = vd.get("author") or "UNKNOWN"
    length = int(vd.get("lengthSeconds") or mf.get("lengthSeconds") or 0)
    publish = mf.get("publishDate") or mf.get("uploadDate") or "UNKNOWN"
    views = mf.get("viewCount") or "UNKNOWN"
    desc = (vd.get("shortDescription") or "").strip()

    transcript, is_generated, snippets = get_transcript(video_id)
    lang = transcript

    if out_path:
        kind = "subtítulos automáticos" if is_generated else "subtítulos manuales"
        note = (
            "Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; "
            "puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio "
            "aproximado de cada bloque."
            if is_generated
            else "Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. "
            "Las marcas de tiempo indican el inicio aproximado de cada bloque."
        )
        url = f"https://www.youtube.com/watch?v={video_id}"
        lines = [
            f"# {title}",
            "",
            f"- **Fuente**: [Vídeo en YouTube]({url})",
            f"- **Canal**: {author}",
            f"- **Publicado**: {publish[:10]}",
            "- **Recopilado**: %s" % __import__("datetime").date.today().isoformat(),
            f"- **Idioma**: {lang.split()[0]} ({kind} {transcript}, transcripción literal)",
            f"- **Duración**: {fmt_ts(length)}",
            "",
            f"> {note}",
            "",
            "---",
            "",
        ]
        for start, text in blockify(snippets):
            lines.append(f"[{fmt_ts(start)}] {text}")
            lines.append("")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")
        print(f"WROTE: {out_path} ({len(list(snippets))} snippets)")
        return

    print(f"TITLE: {title}")
    print(f"AUTHOR: {author}")
    print(f"PUBLISHED: {publish}")
    print(f"DURATION: {fmt_ts(length)}")
    print(f"VIEWS: {views}")
    print(f"LANG: {lang}")
    print(f"DESCRIPTION-START")
    print(desc)
    print("DESCRIPTION-END")
    print("TRANSCRIPT-START")
    for start, text in blockify(snippets):
        print(f"[{fmt_ts(start)}] {text}")
    print("TRANSCRIPT-END")


if __name__ == "__main__":
    main()
