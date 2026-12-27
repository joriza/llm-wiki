# -*- coding: utf-8 -*-
"""Offline smoke tests for fetch_yt.py --out with stubbed network deps.

Run: python .atl/test_fetch_yt.py
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent
SCRIPT = BASE / "fetch_yt.py"

STUB_REQUESTS = '''
import json

class Resp:
    def __init__(self, text):
        self.text = text
    def raise_for_status(self):
        pass

def get(url, headers=None, timeout=None):
    player = {
        "videoDetails": {
            "title": "Vídeo de prueba",
            "author": "Canal Stub",
            "lengthSeconds": "125",
            "shortDescription": "desc",
        },
        "microformat": {
            "playerMicroformatRenderer": {
                "publishDate": "2026-01-02T00:00:00Z",
                "viewCount": "42",
            }
        },
    }
    data = json.dumps(player)
    return Resp("<html><script>var ytInitialPlayerResponse = " + data + ";</script></html>")
'''

STUB_YTA = '''
class Snippet:
    def __init__(self, start, text):
        self.start = start
        self.text = text

class Fetched:
    def __init__(self, snippets):
        self.snippets = snippets

class Transcript:
    def __init__(self):
        self.language_code = "es"
        self.is_generated = True
    def fetch(self):
        return Fetched([Snippet(0, "Hola mundo."), Snippet(3, "Segunda frase.")])

class YouTubeTranscriptApi:
    def list(self, video_id):
        return [Transcript()]
'''


class TestFetchYtSmoke(unittest.TestCase):
    def test_sin_traceback_y_escribe_out(self):
        self.assertNotIn("if False", SCRIPT.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as td:
            stubs = Path(td) / "stubs"
            stubs.mkdir()
            (stubs / "requests.py").write_text(STUB_REQUESTS, encoding="utf-8")
            (stubs / "youtube_transcript_api.py").write_text(STUB_YTA, encoding="utf-8")
            out = Path(td) / "out.md"
            env = dict(os.environ)
            env["PYTHONPATH"] = str(stubs)
            r = subprocess.run(
                [sys.executable, str(SCRIPT), "vid12345678", "--out", str(out)],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=60, env=env,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("WROTE:", r.stdout)
            text = out.read_text(encoding="utf-8")
            self.assertIn("# Vídeo de prueba", text)
            self.assertIn("- **Canal**: Canal Stub", text)
            self.assertIn("[00:00] Hola mundo. Segunda frase.", text)

    def test_import_modulo_sin_error(self):
        # Con stubs de requests para entornos sin la dependencia instalada.
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "requests.py").write_text("", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = td + os.pathsep + str(BASE)
            r = subprocess.run(
                [sys.executable, "-c",
                 "import importlib.util,sys;"
                 "s=importlib.util.spec_from_file_location('fetch_yt', sys.argv[1]);"
                 "m=importlib.util.module_from_spec(s); s.loader.exec_module(m);"
                 "print(m.fmt_ts(61))",
                 str(SCRIPT)],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=30, env=env,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("01:01", r.stdout)


if __name__ == "__main__":
    unittest.main()
