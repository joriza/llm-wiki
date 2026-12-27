"""Offline smoke tests for fetch_yt_asr.py (no network access).

Run: python .atl/test_fetch_yt_asr.py
"""
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True

BASE = Path(__file__).resolve().parent
SCRIPT = BASE / "fetch_yt_asr.py"


def cargar_modulo():
    spec = importlib.util.spec_from_file_location("fetch_yt_asr", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"No se pudo cargar {SCRIPT}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestFetchYtAsr(unittest.TestCase):
    def test_help_sin_error_de_ruta(self):
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("usage", (r.stdout + r.stderr).lower())
        self.assertNotIn("Traceback", r.stderr)

    def test_import_sin_error_de_ruta(self):
        mod = cargar_modulo()
        self.assertTrue(callable(mod.main))

    def test_fecha_recopilacion_es_hoy(self):
        mod = cargar_modulo()
        md = {
            "title": "T",
            "author": "A",
            "upload_date": "20260101",
            "duration": 60,
            "views": 1,
            "description": "",
        }

        class Info:
            duration = 60

        with tempfile.TemporaryDirectory() as td:
            out = os.path.join(td, "raw.md")
            with mock.patch.object(mod, "metadata", return_value=md), \
                 mock.patch.object(mod, "download_audio", return_value="audio.mp3"), \
                 mock.patch.object(mod, "transcribe", return_value=([], Info())), \
                 mock.patch.object(mod, "blockify", return_value=[(0, "hola")]), \
                 mock.patch.object(sys, "argv", [str(SCRIPT), "vid1", "--out", out]), \
                 contextlib.redirect_stdout(io.StringIO()):
                mod.main()
            text = Path(out).read_text(encoding="utf-8")
        self.assertIn(f"- **Recopilado**: {date.today().isoformat()}", text)
        self.assertNotIn("- **Recopilado**: 2026-11-11", text)

    def test_sin_rutas_absolutas_hermes(self):
        for nombre in ("fetch_yt_asr.py", "descarga_playlist_8M.py"):
            src = (BASE / nombre).read_text(encoding="utf-8")
            self.assertNotIn("C:\\Users", src, nombre)
            self.assertNotIn("hermes-agent", src, nombre)


if __name__ == "__main__":
    unittest.main()
