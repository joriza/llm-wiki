# -*- coding: utf-8 -*-
"""Sequential spaced download of playlist raws (AGENTS.md re-entry policy).

Playlist PLqe2XRWDm9RF9H0q6sr6NqwLiWWe88j8M -> .atl/scratch/8M/
Never parallel: spacing >= 25 s; on 429 wait 5-10 min; 2 consecutive NETWORK fails -> abort.
Videos with no subtitles are SKIPPED (not failures): there are plenty of other sources.
Log: .atl/descarga-8M.log
"""
import json
import os
import re
import subprocess
import sys
import time
import random
import unicodedata

PL = "https://www.youtube.com/playlist?list=PLqe2XRWDm9RF9H0q6sr6NqwLiWWe88j8M"
OUT = os.path.join(".atl", "scratch", "8M")
LOG = os.path.join(".atl", "descarga-8M.log")
FYT = os.path.join(".atl", "fetch_yt.py")
PY = r"C:\Users\USER\AppData\Local\hermes\hermes-agent\venv\Scripts\python.exe"

os.makedirs(OUT, exist_ok=True)
logf = open(LOG, "a", encoding="utf-8")


def log(msg):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), msg)
    logf.write(line + "\n")
    logf.flush()
    print(line, flush=True)


def slugify(title):
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:80]


log("START playlist 8M")

# 1) Playlist entries (metadata endpoint; timedtext block does not affect it).
r = subprocess.run(
    [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json", "--no-warnings", PL],
    capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
entries = []
for line in (r.stdout or "").splitlines():
    line = line.strip()
    if not line.startswith("{"):
        continue
    try:
        e = json.loads(line)
    except ValueError:
        continue
    if e.get("id"):
        entries.append({"id": e["id"], "title": e.get("title") or "UNKNOWN"})
with open(os.path.join(".atl", "scratch", "playlist-8M.json"), "w", encoding="utf-8") as f:
    json.dump(entries, f, ensure_ascii=False, indent=1)
log("PLAYLIST entries=%d (rc=%d)" % (len(entries), r.returncode))
if not entries:
    log("ABORT: no entries")
    sys.exit(1)

# 2) Sequential spaced downloads: metadata -> path -> transcript.
ok = fail = skip = consec = 0
for i, e in enumerate(entries, 1):
    vid = e["id"]
    existing = [f for f in os.listdir(OUT) if vid in f]
    if existing:
        log("SKIP %d/%d %s (already: %s)" % (i, len(entries), vid, existing[0]))
        continue
    time.sleep(random.uniform(25, 40))
    log("DL %d/%d %s %s" % (i, len(entries), vid, (e.get("title") or "")[:70]))

    meta = subprocess.run(
        [sys.executable, "-m", "yt_dlp", "--dump-json", "--no-warnings",
         "https://www.youtube.com/watch?v=%s" % vid],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    try:
        m = json.loads((meta.stdout or "").strip().splitlines()[0])
        ud = m.get("upload_date") or "19700101"
        date = "%s-%s-%s" % (ud[:4], ud[4:6], ud[6:])
        title = m.get("title") or "unknown"
        channel = m.get("channel") or m.get("uploader") or "UNKNOWN"
    except Exception as ex:
        log("META FAIL %s: %s" % (vid, ex))
        date, title, channel = "1970-01-01", "UNKNOWN", "UNKNOWN"
        fail += 1
        consec += 1
        if consec >= 2:
            log("ABORT: 2 consecutive failures")
            break
        continue
    outp = os.path.join(OUT, "%s-%s.md" % (date, slugify(title)))
    rc = subprocess.run(
        [PY, FYT, vid, "--out", outp],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
    if rc.returncode == 0 and "WROTE:" in (rc.stdout or ""):
        log("OK %s [%s | %s] -> %s" % (vid, channel, date, os.path.basename(outp)))
        ok += 1
        consec = 0
    else:
        tail = (rc.stderr or rc.stdout or "").strip().splitlines()[-3:]
        joined = " ".join(tail)
        if "no subtitles" in joined:
            log("SKIP-NO-SUBS %s (no subtitles available)" % vid)
            skip += 1
            continue  # not a failure; never aborts
        log("FAIL %s: %s" % (vid, " | ".join(tail)))
        fail += 1
        consec += 1
        if "429" in joined:
            wait = random.uniform(300, 600)
            log("429 -> waiting %.0f s" % wait)
            time.sleep(wait)
        if consec >= 2:
            log("ABORT: 2 consecutive failures")
            break

log("DONE ok=%d fail=%d skip-nosubs=%d total=%d" % (ok, fail, skip, len(entries)))
