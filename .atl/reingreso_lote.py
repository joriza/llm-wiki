# -*- coding: utf-8 -*-
"""Sequential re-entry of pending IA-Recursos sources (batch policy: spaced, no workers).

Reads video IDs from --ids (comma-separated), fetches each via fetch_yt.py into
raw/inteligencia-artificial/<publishdate>-<slug>.md, sleeping 25-45 s between
videos. Appends progress to .atl/reingreso.log. Stops after 2 consecutive failures.
"""
import datetime
import os
import random
import re
import subprocess
import sys
import time
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FETCH = os.path.join(HERE, "fetch_yt.py")
OUTDIR = os.path.join(HERE, "..", "raw", "inteligencia-artificial")
LOG = os.path.join(HERE, "reingreso.log")
PY = sys.executable


def slugify(title):
    t = unicodedata.normalize("NFKD", title)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")[:70].strip("-")


def log(msg):
    line = "[%s] %s" % (datetime.datetime.now().strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    ids = sys.argv[sys.argv.index("--ids") + 1].split(",")
    ok = fail = consec = 0
    for i, vid in enumerate(ids):
        if consec >= 2:
            log("ABORT: 2 consecutive failures")
            break
        if i:
            time.sleep(random.randint(25, 45))
        r = subprocess.run(
            [PY, FETCH, vid, "--out", os.path.join(OUTDIR, "_tmp-%s.md" % vid)],
            capture_output=True, text=True, timeout=300, cwd=HERE,
        )
        tmp = os.path.join(OUTDIR, "_tmp-%s.md" % vid)
        if not os.path.exists(tmp):
            consec += 1
            fail += 1
            log("FAIL %s: %s" % (vid, (r.stderr or r.stdout or "").strip()[-200:]))
            continue
        with open(tmp, encoding="utf-8") as f:
            first = f.readline().lstrip("# ").strip()
        date = "1970-01-01"
        with open(tmp, encoding="utf-8") as f:
            for line in f:
                m = re.match(r"- \*\*Publicado\*\*: (\d{4}-\d{2}-\d{2})", line)
                if m:
                    date = m.group(1)
                    break
        name = "%s-%s.md" % (date, slugify(first))
        dest = os.path.normpath(os.path.join(OUTDIR, name))
        n = 2
        while os.path.exists(dest):
            dest = os.path.normpath(os.path.join(OUTDIR, "%s-%s-%d.md" % (date, slugify(first), n)))
            n += 1
        os.rename(tmp, dest)
        consec = 0
        ok += 1
        log("OK %s -> %s" % (vid, os.path.basename(dest)))
    log("DONE ok=%d fail=%d total=%d" % (ok, fail, len(ids)))


if __name__ == "__main__":
    main()
