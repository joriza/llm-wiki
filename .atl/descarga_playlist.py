# -*- coding: utf-8 -*-
"""Gated sequential download of playlist raws — protocolo v2 (2026-11-13).

Protection against IP blocking is MECHANICAL (runner + state files), independent
of the agent/model driving the loop: disk-clock gate, egress-IP integrity checks,
error taxonomy, per-exit budget, exit registry, exit probe, anti-double-session
lock, central id-keyed state, listing cache.

Usage:
  python descarga_playlist.py <playlist_url_or_id> <out_dir_name> [flags]

Flags:
  --one              process ONLY the first pending entry and exit (interleaved loop)
  --refresh-list     force playlist re-listing (default: reuse cache fresh < 24 h)
  --budget N         max processed entries per egress IP before tramo close (default 15)
  --gate-floor S     min seconds between entry attempts (default 60; jitter U(0,30) added)
  --max-age-hours H  listing cache freshness (default 24)
  --probe-id ID      video id used to validate a new exit (default mY-_RkYDRuM)
  --no-probe         skip exit probe (only for exits already validated today)
  --defer-gate       with --one: exit 7 instead of sleeping if gate remainder > defer-min
  --gate-status      print gate/egress/budget state and exit (no downloads)

Exit codes:
  0 ok (done, or --one entry processed)   1 fatal (no entries / no cache)
  2 abort (2 consecutive transient failures)
  3 budget reached -> rotate exit / close tramo
  4 429 tramo closed -> rotate exit / playbook (never retry same exit)
  5 lock held (another instance alive)    6 route/probe fail-closed
  7 gate deferred (only with --defer-gate)
  8 --one entry failed (transient/restricted/meta-fail; pending re-pass)

Log markers (machine-readable): GATE, PROBE-OK, PROBE-FAILED, PROBE-INCONCLUSIVE,
EXIT-ROTATED, ROUTE-CHANGED, ROUTE-DEAD, EGRESS-UNKNOWN, TRAMO-CLOSED,
BUDGET-REACHED, LOCK-HELD, CACHE-HIT, CACHE-FALLBACK, SKIP-NO-SUBS, SKIP-PRIVATE,
META FAIL, FAIL, ABORT, DONE.

State files:
  .atl/puerta-youtube.json            global gate {egress, last_attempt, used}
  .atl/salidas.md                     exit registry (append-only): IP -> ok/flagged + date
  .atl/scratch/<name>/estado.json     id -> {status, ts, title}; commit is source of truth
  .atl/descarga.lock                  pid lock (anti-double-session)

Raws -> .atl/scratch/<name>/   Log -> .atl/descarga-<name>.log
Never parallel. Full mode (without --one) is for re-pass only, still gated.
Cross-batch dedupe pre-flight: IDs already in raw/ (Fuente line) -> SKIP-DUPLICATE,
no budget, no gate, no YouTube requests.
Status transitions done by the ingest loop: downloaded -> ingested -> committed.
"""
import json
import os
import re
import subprocess
import sys
import time
import random

from yt_common import slugify  # pyright: ignore[reportMissingImports]

try:
    import requests
except ImportError:
    requests = None

PROBE_DEFAULT = "mY-_RkYDRuM"
ATL = ".atl"
GATE_FILE = os.path.join(ATL, "puerta-youtube.json")
LOCK_FILE = os.path.join(ATL, "descarga.lock")
SALIDAS_FILE = os.path.join(ATL, "salidas.md")
FYT = os.path.join(ATL, "fetch_yt.py")
PY = sys.executable
EGRESS_URLS = os.environ.get(
    "EGRESS_URLS", "https://api.ipify.org,https://ifconfig.me/ip").split(",")
GATE_JITTER_MAX = float(os.environ.get("GATE_JITTER_MAX", 30))  # test hook
GATE_DEFER_MIN = float(os.environ.get("GATE_DEFER_MIN", 15))    # test hook

STATUSES_SKIP = {"downloaded", "ingested", "committed", "skip-nosubs", "skip-private",
                 "skip-duplicate", "meta-fail"}


USAGE = "usage: descarga_playlist.py <playlist_url_or_id> <out_dir_name> [flags]"


class Logger:
    def __init__(self, stream):
        self.stream = stream

    def __call__(self, msg):
        line = "[%s] %s" % (time.strftime("%H:%M:%S"), msg)
        self.stream.write(line + "\n")
        self.stream.flush()
        try:
            print(line, flush=True)
        except UnicodeEncodeError:  # consola cp1252 de Windows ante titulos con emoji
            print(line.encode("ascii", "backslashreplace").decode("ascii"), flush=True)


def _usage_error(msg):
    sys.stderr.write(msg + "\n" + USAGE + "\n")
    sys.exit(9)


def parse_args(argv):
    bools = {"--one": False, "--refresh-list": False, "--no-probe": False,
             "--defer-gate": False, "--gate-status": False}
    opts = {"--budget": 15, "--gate-floor": 60.0, "--max-age-hours": 24.0,
            "--probe-id": PROBE_DEFAULT}
    pos, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a in bools:
            bools[a] = True
        elif a in opts:
            if i + 1 >= len(argv):
                _usage_error(f"error: {a} requiere un valor")
            i += 1
            v = argv[i]
            try:
                opts[a] = int(v) if a == "--budget" else v if a == "--probe-id" else float(v)
            except ValueError:
                _usage_error(f"error: valor invalido para {a}: {v}")
        elif a.startswith("-"):
            _usage_error(f"error: flag desconocido: {a}")
        else:
            pos.append(a)
        i += 1
    if not bools["--gate-status"] and len(pos) < 2:
        _usage_error("error: faltan <playlist_url_or_id> y <out_dir_name>")
    return pos, bools, opts


def route_identity():
    """(identity, status). FYT_SOURCE -> local interface check; else public egress IP."""
    sa = os.environ.get("FYT_SOURCE")
    if sa:
        try:
            out = subprocess.run(["ipconfig"], capture_output=True, text=True,
                                 errors="replace", timeout=15).stdout or ""
        except Exception:
            out = ""
        return "fyt:%s" % sa, ("ok" if sa in out else "dead")
    if requests is None:
        return None, "unknown"
    for url in EGRESS_URLS:
        try:
            r = requests.get(url.strip(), timeout=10,
                             headers={"User-Agent": "curl/8.5.0"})
            ip = (r.text or "").strip()
            if ip and len(ip) <= 45 and re.match(r"^[0-9a-fA-F:.]+$", ip):
                return ip, "ok"
        except Exception:
            continue
    return None, "unknown"


def load_gate(log=print):
    try:
        with open(GATE_FILE, encoding="utf-8") as f:
            g = json.load(f)
        if not isinstance(g, dict):
            raise ValueError("gate not a dict")
        return g
    except Exception:
        log("GATE missing/corrupt -> fail-open (fresh gate state)")
        return {"egress": None, "last_attempt": 0, "used": 0}


def save_gate(g):
    tmp = GATE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(g, f)
    os.replace(tmp, GATE_FILE)


def gate_remainder(g, floor):
    elapsed = time.time() - float(g.get("last_attempt") or 0)
    return max(0.0, floor + random.uniform(0, GATE_JITTER_MAX) - elapsed)


def salidas_record(ip, status, note):
    if not os.path.exists(SALIDAS_FILE):
        with open(SALIDAS_FILE, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Registro de salidas (IP de egress -> estado), append-only\n")
            f.write("# | fecha | salida | estado | nota |\n")
    with open(SALIDAS_FILE, "a", encoding="utf-8", newline="\n") as f:
        f.write("| %s | %s | %s | %s |\n" % (time.strftime("%Y-%m-%d"), ip, status, note))


def salidas_ok_today(ip):
    try:
        with open(SALIDAS_FILE, encoding="utf-8") as f:
            today = time.strftime("%Y-%m-%d")
            for line in f:
                if today in line and ip and ip in line and "| ok |" in line:
                    return True
    except Exception:
        pass
    return False


def pid_alive(pid):
    if os.name == "nt":
        try:
            r = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/NH"],
                               capture_output=True, text=True, timeout=15)
            return str(pid) in (r.stdout or "")
        except Exception:
            return True  # si no se puede verificar, asumir vivo (fail-closed)
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def acquire_lock(log=print):
    if os.path.exists(LOCK_FILE):
        try:
            with open(LOCK_FILE, encoding="utf-8") as f:
                pid = int(f.read().split()[0])
        except Exception:
            pid = None
        if pid and pid != os.getpid() and pid_alive(pid):
            return False
        log("LOCK stale (pid %s) -> reemplazado" % pid)
    with open(LOCK_FILE, "w", encoding="utf-8") as f:
        f.write("%d %d\n" % (os.getpid(), int(time.time())))
    return True


def release_lock():
    try:
        if os.path.exists(LOCK_FILE):
            with open(LOCK_FILE, encoding="utf-8") as f:
                pid = int(f.read().split()[0])
            if pid == os.getpid():
                os.remove(LOCK_FILE)
    except Exception:
        pass


def load_estado(entries, out_dir, log=print):
    path = os.path.join(out_dir, "estado.json")
    st = {}
    try:
        with open(path, encoding="utf-8") as f:
            st = json.load(f)
        if not isinstance(st, dict):
            raise ValueError
    except Exception:
        st = {}
    seeded = 0
    for e in entries:
        vid = e["id"]
        if vid in st:
            continue
        existing = [f for f in os.listdir(out_dir) if vid in f]
        if any(".done" in f for f in existing):
            status = "downloaded"
        elif any(".no-subs" in f for f in existing):
            status = "skip-nosubs"
        elif any(".private" in f for f in existing):
            status = "skip-private"
        else:
            status = "pending"
        st[vid] = {"status": status, "ts": int(time.time()),
                   "title": (e.get("title") or "UNKNOWN")[:90]}
        seeded += 1
    save_estado(st, path)
    if seeded:
        log("ESTADO seeded %d entradas desde marcadores" % seeded)
    return st, path


def save_estado(st, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False)
    os.replace(tmp, path)


def set_estado(st, path, vid, status, title):
    st[vid] = {"status": status, "ts": int(time.time()), "title": (title or "UNKNOWN")[:90]}
    save_estado(st, path)


def raw_processed_ids():
    """IDs ya procesados en lotes anteriores: scan de la linea Fuente de raw/ (una pasada local)."""
    ids = set()
    pat = re.compile(r"watch\?v=([A-Za-z0-9_-]{11})")
    for root, _dirs, files in os.walk("raw"):
        for f in files:
            if not f.endswith(".md"):
                continue
            try:
                with open(os.path.join(root, f), encoding="utf-8", errors="replace") as fh:
                    m = pat.search(fh.read(4000))
            except Exception:
                continue
            if m:
                ids.add(m.group(1))
    return ids


def classify_failure(joined):
    j = (joined or "").lower()
    if "429" in j or "ipblocked" in j:
        return "429"
    if "no subtitles" in j or "no transcripts" in j:
        return "nosubs"
    if "members" in j or "private video" in j:
        return "private"
    if any(s in j for s in ("timed out", "timeout", "connection", "getaddrinfo",
                            "url error", "network", "unreachable")):
        return "transient"
    return "restricted"


def run_fetch(vid, outp, timeout=900):
    r = subprocess.run([PY, FYT, vid, "--out", outp],
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or ""), (r.stderr or "")


def main():
    pos, FL, OP = parse_args(sys.argv[1:])
    PL, NAME = (pos + [None, None])[:2]
    OUT = os.path.join(ATL, "scratch", NAME or "gate-status")
    LOG = os.path.join(ATL, "descarga-%s.log" % (NAME or "gate-status"))
    os.makedirs(OUT, exist_ok=True)
    logf = open(LOG, "a", encoding="utf-8")
    log = Logger(logf)

    try:
        # ---- gate-status: read-only inspection ----
        if FL["--gate-status"]:
            rid, rst = route_identity()
            g = load_gate(log)
            wait = gate_remainder(g, OP["--gate-floor"])
            print(json.dumps({"route": rid, "route_status": rst, "gate": g,
                              "remainder_s": round(wait, 1),
                              "budget": OP["--budget"]}, ensure_ascii=False))
            sys.exit(0)

        # ---- anti-double-session lock ----
        if not acquire_lock(log):
            log("LOCK-HELD: otra instancia viva -> no lanzar segunda descarga")
            sys.exit(5)

        log("START playlist %s -> %s" % (PL, NAME))

        # ---- route identity (fail-closed on dead cell route) ----
        rid, rst = route_identity()
        if rst == "dead":
            log("ROUTE-DEAD: FYT_SOURCE %s ya no esta asignada -> fail-closed" % rid)
            sys.exit(6)
        if rid is None:
            log("EGRESS-UNKNOWN: no se pudo verificar la IP de salida (check failure != cambio)")

        # ---- gate: rotation detection (expected at launch), budget carry ----
        g = load_gate(log)
        rotated = bool(g.get("egress") and rid and g["egress"] != rid)
        if rotated:
            log("EXIT-ROTATED %s -> %s (presupuesto reiniciado)" % (g["egress"], rid))
            g["used"] = 0
        used = int(g.get("used") or 0)
        if rid:
            g["egress"] = rid

        # ---- exit probe for new/invalidated exits (counts toward the gate) ----
        probe_needed = (rid is not None and not FL["--no-probe"]
                        and (rotated or not salidas_ok_today(rid)))
        if probe_needed:
            wait = gate_remainder(g, OP["--gate-floor"])
            if FL["--one"] and FL["--defer-gate"] and wait > GATE_DEFER_MIN:
                log("GATE-DEFERRED %.0f s hasta la proxima descarga" % wait)
                save_gate(g)
                sys.exit(7)
            if wait > 0:
                log("GATE espera %.0f s antes de la sonda" % wait)
                time.sleep(wait)
            probe_out = os.path.join(OUT, "probe-%s.md" % OP["--probe-id"])
            if os.path.exists(probe_out):
                os.remove(probe_out)
            prc, pout, perr = run_fetch(OP["--probe-id"], probe_out)
            g["last_attempt"] = time.time()
            save_gate(g)
            joined = pout + perr
            if prc == 0 and "WROTE:" in pout:
                salidas_record(rid, "ok", "sonda")
                log("PROBE-OK %s valida la salida %s" % (OP["--probe-id"], rid))
            elif classify_failure(joined) == "429":
                salidas_record(rid, "flagged", "429 en sonda")
                log("PROBE-FAILED 429 en salida %s -> no gastar fuentes; rotar salida" % rid)
                sys.exit(4)
            else:
                salidas_record(rid, "inconclusa", classify_failure(joined))
                log("PROBE-INCONCLUSIVE (%s) salida %s -> fail-closed; usar --probe-id valido o --no-probe"
                    % (classify_failure(joined), rid))
                sys.exit(6)
        save_gate(g)

        # ---- listing with cache ----
        cache = os.path.join(ATL, "scratch", "playlist-%s.json" % NAME)
        fresh = (os.path.exists(cache)
                 and (time.time() - os.path.getmtime(cache)) < OP["--max-age-hours"] * 3600)
        entries = None
        if fresh and not FL["--refresh-list"]:
            with open(cache, encoding="utf-8") as f:
                entries = json.load(f)
            log("CACHE-HIT playlist-%s.json (%d entradas)" % (NAME, len(entries)))
        else:
            r = subprocess.run(
                [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json",
                 "--no-warnings", "--cookies-from-browser", "firefox", PL],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=300)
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
            if not entries and os.path.exists(cache):
                with open(cache, encoding="utf-8") as f:
                    entries = json.load(f)
                log("CACHE-FALLBACK listing fallo -> cache existente (%d entradas)" % len(entries))
            elif not entries:
                log("ABORT: no entries (sin cache)")
                sys.exit(1)
            else:
                seen, uniq = set(), []
                for e in entries:
                    if e["id"] not in seen:
                        seen.add(e["id"])
                        uniq.append(e)
                if len(uniq) != len(entries):
                    log("DEDUPE: %d entradas -> %d unicas" % (len(entries), len(uniq)))
                entries = uniq
                with open(cache, "w", encoding="utf-8") as f:
                    json.dump(entries, f, ensure_ascii=False, indent=1)
                log("PLAYLIST entries=%d (rc=%d)" % (len(entries), r.returncode))

        estado, est_path = load_estado(entries, OUT, log)
        done_ids = raw_processed_ids()
        log("DEDUPE-PREFLIGHT %d ids ya procesados en raw/" % len(done_ids))

        # ---- sequential gated loop ----
        ok = fail = skip = consec = processed = 0
        for i, e in enumerate(entries, 1):
            vid = e["id"]
            title = e.get("title") or "UNKNOWN"
            st = estado.get(vid, {}).get("status", "pending")
            existing = [f for f in os.listdir(OUT) if vid in f]
            if existing or st in STATUSES_SKIP:
                log("SKIP %d/%d %s (%s)" % (i, len(entries), vid, st if st != "pending" else existing[0]))
                continue
            if vid in done_ids:
                set_estado(estado, est_path, vid, "skip-duplicate", title)
                log("SKIP-DUPLICATE %d/%d %s (ya procesado: raw/)" % (i, len(entries), vid))
                skip += 1
                continue
            if used >= OP["--budget"]:
                log("BUDGET-REACHED: salida %s proceso %d fuentes -> cerrar tramo y rotar salida" % (rid, used))
                sys.exit(3)
            if FL["--one"] and processed >= 1:
                break

            # mid-run route integrity check (every 5 processed entries)
            if processed and processed % 5 == 0:
                rid2, rst2 = route_identity()
                if rst2 == "dead":
                    log("ROUTE-DEAD a mitad de tramo -> fail-closed")
                    sys.exit(6)
                if rid2 and rid and rid2 != rid:
                    time.sleep(5)
                    rid3, _ = route_identity()
                    if rid3 and rid3 != rid:
                        salidas_record(rid, "changed", "cambio de salida a mitad de tramo")
                        log("ROUTE-CHANGED %s -> %s: la ruta cambio sin rotacion declarada -> fail-closed" % (rid, rid3))
                        sys.exit(6)
                if not rid2:
                    log("EGRESS-UNKNOWN en chequeo periodico (check failure != cambio)")

            wait = gate_remainder(g, OP["--gate-floor"])
            if FL["--one"] and FL["--defer-gate"] and wait > GATE_DEFER_MIN:
                log("GATE-DEFERRED %.0f s hasta la proxima descarga" % wait)
                save_gate(g)
                sys.exit(7)
            if wait > 0:
                log("GATE espera %.0f s antes de %s" % (wait, vid))
                time.sleep(wait)
            log("DL %d/%d %s %s" % (i, len(entries), vid, title[:70]))

            # metadata (watch page + player API; no timedtext) — 3 intentos: la llamada
            # --dump-json vuelve vacía de forma intermitente (bot-check puntual)
            m = None
            m_exc = None
            for _attempt in range(3):
                meta = subprocess.run(
                    [sys.executable, "-m", "yt_dlp", "--dump-json", "--no-warnings",
                     "--ignore-no-formats-error",
                     "--cookies-from-browser", "firefox",
                     "https://www.youtube.com/watch?v=%s" % vid],
                    capture_output=True, text=True, encoding="utf-8", errors="replace",
                    timeout=180)
                mjoined = (meta.stdout or "") + (meta.stderr or "")
                try:
                    m = json.loads((meta.stdout or "").strip().splitlines()[0])
                    break
                except Exception as ex:
                    m_exc = ex
                    if classify_failure(mjoined) == "429":
                        set_estado(estado, est_path, vid, "failed", title)
                        salidas_record(rid, "flagged", "429 en metadatos")
                        log("TRAMO-CLOSED: 429 en metadatos de %s -> rotar salida" % vid)
                        sys.exit(4)
                    log("META-RETRY %d %s: %s" % (_attempt + 1, vid, ex))
                    time.sleep(15)
            if m is None:
                log("META FAIL %s: %s" % (vid, m_exc))
                set_estado(estado, est_path, vid, "meta-fail", title)
                used += 1
                g["last_attempt"] = time.time()
                g["used"] = used
                save_gate(g)
                processed += 1
                fail += 1
                consec += 1
                if consec >= 2:
                    log("ABORT: 2 consecutive failures")
                    sys.exit(2)
                if FL["--one"]:
                    sys.exit(8)
                continue

            ud = m.get("upload_date") or "19700101"
            date = "%s-%s-%s" % (ud[:4], ud[4:6], ud[6:])
            mtitle = m.get("title") or "UNKNOWN"
            channel = m.get("channel") or m.get("uploader") or "UNKNOWN"

            outp = os.path.join(OUT, "%s-%s.md" % (date, slugify(mtitle)))
            try:
                frc, fout, ferr = run_fetch(vid, outp)
            except subprocess.TimeoutExpired:
                frc, fout, ferr = 1, "", "timeout descargando transcript"
            fjoined = fout + ferr
            used += 1
            g["last_attempt"] = time.time()
            g["used"] = used
            save_gate(g)
            processed += 1

            if frc == 0 and "WROTE:" in fout:
                open(os.path.join(OUT, "%s.done" % vid), "w").close()
                set_estado(estado, est_path, vid, "downloaded", mtitle)
                log("OK %s [%s | %s] -> %s" % (vid, channel, date, os.path.basename(outp)))
                ok += 1
                consec = 0
                if FL["--one"]:
                    sys.exit(0)
                continue

            kind = classify_failure(fjoined)
            if kind == "429":
                set_estado(estado, est_path, vid, "failed", mtitle)
                salidas_record(rid, "flagged", "429 en descarga")
                log("TRAMO-CLOSED: 429 en %s -> no reintentar esta salida; playbook de rotacion" % vid)
                sys.exit(4)
            if kind == "nosubs":
                open(os.path.join(OUT, "%s.no-subs" % vid), "w").close()
                set_estado(estado, est_path, vid, "skip-nosubs", mtitle)
                log("SKIP-NO-SUBS %s (sin pistas de subtitulos)" % vid)
                skip += 1
                if FL["--one"]:
                    sys.exit(0)
                continue
            if kind == "private":
                open(os.path.join(OUT, "%s.private" % vid), "w").close()
                set_estado(estado, est_path, vid, "skip-private", mtitle)
                log("SKIP-PRIVATE %s (members-only/privado)" % vid)
                skip += 1
                if FL["--one"]:
                    sys.exit(0)
                continue
            # transient | restricted -> pending re-pass, count toward consecutive abort
            set_estado(estado, est_path, vid, "failed", mtitle)
            log("FAIL %s [%s]: %s" % (vid, kind, " | ".join(
                (ferr or fout or "").strip().splitlines()[-3:])))
            fail += 1
            consec += 1
            if consec >= 2:
                log("ABORT: 2 consecutive failures")
                sys.exit(2)
            if FL["--one"]:
                sys.exit(8)

        log("DONE ok=%d fail=%d skip=%d total=%d" % (ok, fail, skip, len(entries)))
    finally:
        release_lock()
        logf.close()
    sys.exit(0)


if __name__ == "__main__":
    main()
