#!/usr/bin/env python3
# check_yt.py — verifica si el bloqueo IP de YouTube (429 timedtext) sigue activo
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

VIDEO = sys.argv[1] if len(sys.argv) > 1 else 'dQw4w9WgXcQ'

def try_transcript_api():
    from youtube_transcript_api import YouTubeTranscriptApi
    api = YouTubeTranscriptApi()
    try:
        t = api.fetch(VIDEO)
        try:
            n = len(t.list())
        except Exception:
            n = len(t)
        print(f'FETCH OK: {n} segmentos')
        return True
    except Exception as e:
        print(f'FETCH ERROR: {type(e).__name__}: {e}')
        return False

def try_ytdlp():
    import subprocess
    try:
        r = subprocess.run(
            ['yt-dlp', '--skip-download', '--write-auto-subs', '--sub-langs', 'es,en',
             '--sub-format', 'vtt', '--print', '%(title)s', '-o', 'NUL', VIDEO],
            capture_output=True, text=True, timeout=60
        )
        print('yt-dlp exit:', r.returncode)
        print('yt-dlp stdout:', (r.stdout or '')[:200])
        print('yt-dlp stderr:', (r.stderr or '')[:300])
        return r.returncode == 0
    except Exception as e:
        print(f'yt-dlp ERROR: {type(e).__name__}: {e}')
        return False

print(f'=== Verificando bloqueo YouTube — video {VIDEO} ===')
ok_api = try_transcript_api()
print('---')
ok_yt = try_ytdlp()
print(f'=== RESULTADO: transcript_api={"OK" if ok_api else "BLOQUEADO"} | yt-dlp={"OK" if ok_yt else "BLOQUEADO"} ===')
