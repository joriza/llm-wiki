"""Offline self-test for descarga_playlist.py v2 (stubs, zero YouTube access).

Run:  python .atl/test_descarga_v2.py
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = os.path.dirname(os.path.abspath(__file__))
SANDBOX = os.path.join(BASE, "test-sandbox")
RUNNER = os.path.join(BASE, "descarga_playlist.py")
PY = sys.executable

PASS, FAIL = [], []


def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name + ((" | " + detail) if detail and not cond else ""))


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


STUB_YTDLP = '''# stub yt_dlp for offline tests
import json, os, sys
def main():
    argv = sys.argv[1:]
    if "--flat-playlist" in argv:
        if os.environ.get("STUB_LIST_FAIL"):
            sys.exit(1)
        for e in json.loads(os.environ.get("STUB_ENTRIES", "[]")):
            print(json.dumps({"id": e["id"], "title": e.get("title", "t")}))
        return
    vid = None
    for a in argv:
        if a.startswith("https://www.youtube.com/watch?v="):
            vid = a.split("v=")[1].split("&")[0]
    if os.environ.get("STUB_META_FAIL"):
        sys.stderr.write("ERROR: list index out of range\\n")
        sys.exit(1)
    print(json.dumps({"id": vid, "title": os.environ.get("STUB_TITLE", "Stub " + (vid or "?")),
                      "upload_date": "20260101", "channel": "Stub Channel"}))
main()
'''

STUB_REQUESTS = '''# minimal requests stub for offline tests: real HTTP to local URLs via urllib
import urllib.request


class Response:
    def __init__(self, body):
        self.text = body


def get(url, timeout=None, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8", "replace")
    return Response(body)
'''

STUB_FETCH = '''# stub fetch_yt for offline tests
import os, sys
vid = sys.argv[1]
out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
mapping = dict(p.split(":", 1) for p in os.environ.get("STUB_MAP", "").split(",") if p)
mode = mapping.get(vid, "ok")
if mode == "ok":
    open(out, "w", encoding="utf-8").write("# stub raw\\n[00:00] hola\\n")
    print("WROTE: %s (1 snippets)" % out)
elif mode == "nosubs":
    sys.stderr.write("[fallback yt-dlp: RuntimeError: no subtitles via yt-dlp (all clients failed)]\\n")
    sys.exit(1)
elif mode == "private":
    sys.stderr.write("ERROR: This video is available to this channel's members on all levels\\n")
    sys.exit(1)
elif mode == "429":
    sys.stderr.write("HTTP Error 429: Too Many Requests\\n")
    sys.exit(1)
elif mode == "transient":
    sys.stderr.write("urllib.error.URLError: <urlopen error timed out>\\n")
    sys.exit(1)
'''


def fresh_sandbox():
    shutil.rmtree(SANDBOX, ignore_errors=True)
    atlx = os.path.join(SANDBOX, ".atl")
    os.makedirs(atlx, exist_ok=True)
    shutil.copy(RUNNER, os.path.join(atlx, "descarga_playlist.py"))
    shutil.copy(os.path.join(BASE, "yt_common.py"), os.path.join(atlx, "yt_common.py"))
    write(os.path.join(atlx, "fetch_yt.py"), STUB_FETCH)
    write(os.path.join(SANDBOX, "stubs", "yt_dlp.py"), STUB_YTDLP)
    write(os.path.join(SANDBOX, "stubs", "requests.py"), STUB_REQUESTS)
    return atlx


class IPState:
    seq = ["10.0.0.1"]
    idx = 0
    fail = False


class IPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if IPState.fail:
            self.send_error(503)
            return
        val = IPState.seq[min(IPState.idx, len(IPState.seq) - 1)]
        IPState.idx += 1
        self.send_response(200)
        self.end_headers()
        self.wfile.write(val.encode())
    def log_message(self, format, *args):
        pass


def run(atlx, args, extra_env=None):
    env = dict(os.environ)
    env["PYTHONPATH"] = os.path.join(SANDBOX, "stubs")
    env["GATE_JITTER_MAX"] = "0"
    env["GATE_DEFER_MIN"] = "5"
    env.pop("FYT_SOURCE", None)
    env["EGRESS_URLS"] = f"http://127.0.0.1:{PORT}/ip"
    env.update(extra_env or {})
    return subprocess.run([PY, os.path.join(atlx, "descarga_playlist.py")] + args,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=120, cwd=SANDBOX, env=env)


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""


def gate_json(atlx):
    try:
        with open(os.path.join(atlx, "puerta-youtube.json"), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def main():
    # local IP server for egress checks
    srv = HTTPServer(("127.0.0.1", 0), IPHandler)
    global PORT
    PORT = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    entries2 = json.dumps([{"id": "aaa1", "title": "A one"}, {"id": "bbb2", "title": "B two"}])

    # T1 --one success flow, gate file, estado, marker
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t1", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": entries2})
    check("T1 exit 0", r.returncode == 0, r.stdout + r.stderr)
    check("T1 marker .done", os.path.exists(os.path.join(atlx, "scratch", "t1", "aaa1.done")))
    est = json.loads(read(os.path.join(atlx, "scratch", "t1", "estado.json")) or "{}")
    check("T1 estado downloaded", est.get("aaa1", {}).get("status") == "downloaded", str(est))
    g = gate_json(atlx)
    check("T1 gate egress+used", g.get("egress") == "10.0.0.1" and g.get("used") == 1, str(g))
    check("T1 playlist cache", os.path.exists(os.path.join(atlx, "scratch", "playlist-t1.json")))

    # T2 gate enforces wait between attempts
    t0 = time.time()
    r = run(atlx, ["plurl", "t1", "--one", "--no-probe", "--gate-floor", "3"],
            {"STUB_ENTRIES": entries2})
    dt = time.time() - t0
    check("T2 exit 0 second entry", r.returncode == 0, r.stdout + r.stderr)
    check("T2 gate waited >= 3s", dt >= 3.0, f"dt={dt:.1f}")
    check("T2 second done", os.path.exists(os.path.join(atlx, "scratch", "t1", "bbb2.done")))

    # T3 listing cache hit (no re-list)
    r = run(atlx, ["plurl", "t1", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": entries2, "STUB_LIST_FAIL": "1"})
    check("T3 CACHE-HIT despite listing fail", r.returncode == 0 and "CACHE-HIT" in read(
        os.path.join(atlx, "descarga-t1.log")), r.stdout + r.stderr)

    # T4 SKIP-NO-SUBS taxonomy
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t4", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "nn1", "title": "N one"}]),
             "STUB_MAP": "nn1:nosubs"})
    check("T4 exit 0", r.returncode == 0, r.stdout + r.stderr)
    check("T4 .no-subs marker", os.path.exists(os.path.join(atlx, "scratch", "t4", "nn1.no-subs")))
    est = json.loads(read(os.path.join(atlx, "scratch", "t4", "estado.json")) or "{}")
    check("T4 estado skip-nosubs", est.get("nn1", {}).get("status") == "skip-nosubs")

    # T5 SKIP-PRIVATE taxonomy
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t5", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "pp1", "title": "P one"}]),
             "STUB_MAP": "pp1:private"})
    check("T5 exit 0", r.returncode == 0, r.stdout + r.stderr)
    check("T5 .private marker", os.path.exists(os.path.join(atlx, "scratch", "t5", "pp1.private")))

    # T6 429 -> tramo closed, exit 4, exit flagged in registry
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t6", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "qq1", "title": "Q one"}]),
             "STUB_MAP": "qq1:429"})
    check("T6 exit 4", r.returncode == 4, f"rc={r.returncode}")
    check("T6 TRAMO-CLOSED logged", "TRAMO-CLOSED" in read(os.path.join(atlx, "descarga-t6.log")))
    check("T6 salidas flagged", "| flagged |" in read(os.path.join(atlx, "salidas.md")))

    # T7 budget -> exit 3 before second download
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t7", "--one", "--no-probe", "--gate-floor", "0", "--budget", "1"],
            {"STUB_ENTRIES": entries2})
    check("T7 first ok", r.returncode == 0, r.stdout + r.stderr)
    r = run(atlx, ["plurl", "t7", "--one", "--no-probe", "--gate-floor", "0", "--budget", "1"],
            {"STUB_ENTRIES": entries2})
    check("T7 budget exit 3", r.returncode == 3, f"rc={r.returncode}")
    check("T7 BUDGET-REACHED logged", "BUDGET-REACHED" in read(os.path.join(atlx, "descarga-t7.log")))

    # T8 lock held -> exit 5
    atlx = fresh_sandbox()
    write(os.path.join(atlx, "descarga.lock"), f"{os.getpid()} {int(time.time())}\n")
    r = run(atlx, ["plurl", "t8", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": entries2})
    check("T8 lock exit 5", r.returncode == 5, f"rc={r.returncode}")

    # T9 mid-run route change -> fail-closed exit 6
    atlx = fresh_sandbox()
    IPState.seq = ["10.0.0.1", "10.0.0.99", "10.0.0.99"]
    IPState.idx = 0
    six = json.dumps([{"id": f"c{k}", "title": f"C {k}"} for k in range(1, 7)])
    r = run(atlx, ["plurl", "t9", "--no-probe", "--gate-floor", "0"],  # full mode, no --one
            {"STUB_ENTRIES": six})
    IPState.seq = ["10.0.0.1"]
    IPState.idx = 0
    check("T9 ROUTE-CHANGED exit 6", r.returncode == 6, f"rc={r.returncode} out={r.stdout[-400:]}")
    check("T9 ROUTE-CHANGED logged", "ROUTE-CHANGED" in read(os.path.join(atlx, "descarga-t9.log")))

    # T10 egress unreachable -> check failure != change, flow continues
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t10", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "u1", "title": "U one"}]),
             "EGRESS_URLS": "http://127.0.0.1:9/x"})
    check("T10 exit 0 with unknown egress", r.returncode == 0, r.stdout + r.stderr)
    check("T10 EGRESS-UNKNOWN logged", "EGRESS-UNKNOWN" in read(os.path.join(atlx, "descarga-t10.log")))

    # T11 dead cell route -> exit 6
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t11", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": entries2, "FYT_SOURCE": "203.0.113.99"})
    check("T11 ROUTE-DEAD exit 6", r.returncode == 6, f"rc={r.returncode}")

    # T12 probe: ok exit validates and downloads; 429 probe -> fail-closed
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t12", "--one", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "v1", "title": "V one"}])})
    check("T12 probe-ok flow exit 0", r.returncode == 0, r.stdout + r.stderr)
    check("T12 PROBE-OK logged", "PROBE-OK" in read(os.path.join(atlx, "descarga-t12.log")))
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t12b", "--one", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "v2", "title": "V two"}]),
             "STUB_MAP": "mY-_RkYDRuM:429"})
    check("T12 probe-429 exit 4", r.returncode == 4, f"rc={r.returncode}")

    # T13 meta fail -> exit 8, pending re-pass
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t13", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "m1", "title": "M one"}]),
             "STUB_META_FAIL": "1"})
    check("T13 meta-fail exit 8", r.returncode == 8, f"rc={r.returncode}")
    est = json.loads(read(os.path.join(atlx, "scratch", "t13", "estado.json")) or "{}")
    check("T13 estado meta-fail", est.get("m1", {}).get("status") == "meta-fail")

    # T14 two consecutive transient -> abort exit 2 (full mode)
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t14", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "x1", "title": "X one"}, {"id": "x2", "title": "X two"}]),
             "STUB_MAP": "x1:transient,x2:transient"})
    check("T14 abort exit 2", r.returncode == 2, f"rc={r.returncode}")
    check("T14 ABORT logged", "ABORT" in read(os.path.join(atlx, "descarga-t14.log")))

    # T15 defer gate -> exit 7 without downloading
    atlx = fresh_sandbox()
    write(os.path.join(atlx, "puerta-youtube.json"),
          json.dumps({"egress": "10.0.0.1", "last_attempt": time.time(), "used": 0}))
    r = run(atlx, ["plurl", "t15", "--one", "--no-probe", "--defer-gate", "--gate-floor", "30"],
            {"STUB_ENTRIES": json.dumps([{"id": "d1", "title": "D one"}])})
    check("T15 defer exit 7", r.returncode == 7, f"rc={r.returncode}")
    check("T15 no download on defer", not os.path.exists(os.path.join(atlx, "scratch", "t15", "d1.done")))

    # T16 gate-status reads without lock and without downloads
    atlx = fresh_sandbox()
    r = run(atlx, ["--gate-status"], {"STUB_ENTRIES": "[]"})
    check("T16 gate-status exit 0", r.returncode == 0, r.stdout + r.stderr)
    check("T16 gate-status json", '"route_status"' in (r.stdout or ""))

    # T17 pre-flight dedupe: ID ya procesado (raw existente) -> SKIP-DUPLICATE sin presupuesto
    atlx = fresh_sandbox()
    write(os.path.join(SANDBOX, "raw", "dom", "2026-01-01-previo.md"),
          "# Previo\n\n- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=dup11111111)\n")
    r = run(atlx, ["plurl", "t17", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "dup11111111", "title": "D up"}, {"id": "new11111111", "title": "N ew"}])})
    check("T17 exit 0", r.returncode == 0, r.stdout + r.stderr)
    est = json.loads(read(os.path.join(atlx, "scratch", "t17", "estado.json")) or "{}")
    check("T17 dup1 skip-duplicate", est.get("dup11111111", {}).get("status") == "skip-duplicate", str(est.get("dup11111111")))
    check("T17 new1 downloaded", est.get("new11111111", {}).get("status") == "downloaded", str(est.get("new11111111")))
    g = gate_json(atlx)
    check("T17 dup no gasta presupuesto", g.get("used") == 1, str(g))
    check("T17 SKIP-DUPLICATE logged", "SKIP-DUPLICATE" in read(os.path.join(atlx, "descarga-t17.log")))

    # T18 re-pass: skip-duplicate persistente por estado
    r = run(atlx, ["plurl", "t17", "--one", "--no-probe", "--gate-floor", "0"],
            {"STUB_ENTRIES": json.dumps([{"id": "dup11111111", "title": "D up"}, {"id": "new11111111", "title": "N ew"}])})
    check("T18 re-pass persistente exit 0", r.returncode == 0, r.stdout + r.stderr)
    est2 = json.loads(read(os.path.join(atlx, "scratch", "t17", "estado.json")) or "{}")
    check("T18 sin re-descarga", est2.get("new11111111", {}).get("status") == "downloaded"
          and est2.get("dup11111111", {}).get("status") == "skip-duplicate")

    # T19 parser: opción sin valor -> uso/exit 9 sin traceback
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t19", "--budget"], {"STUB_ENTRIES": "[]"})
    check("T19 --budget sin valor exit 9", r.returncode == 9, f"rc={r.returncode} out={r.stdout + r.stderr}")
    check("T19 uso y sin traceback",
          "usage:" in (r.stdout + r.stderr).lower() and "Traceback" not in r.stderr,
          r.stdout + r.stderr)

    # T20 parser: flag desconocido -> uso/exit 9 sin traceback
    atlx = fresh_sandbox()
    r = run(atlx, ["plurl", "t20", "--bogus"], {"STUB_ENTRIES": "[]"})
    check("T20 flag desconocido exit 9", r.returncode == 9, f"rc={r.returncode} out={r.stdout + r.stderr}")
    check("T20 uso y sin traceback",
          "usage:" in (r.stdout + r.stderr).lower() and "Traceback" not in r.stderr,
          r.stdout + r.stderr)

    srv.shutdown()
    print(f"\n{len(PASS)} passed, {len(FAIL)} failed")
    if FAIL:
        print("failed: " + ", ".join(FAIL))
        sys.exit(1)


if __name__ == "__main__":
    main()
