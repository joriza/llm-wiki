"""Offline tests for scripts/ideacion-canal.py.

Run: python scripts/test_ideacion_canal.py
"""
import importlib.util
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "ideacion-canal.py"


def cargar_modulo():
    spec = importlib.util.spec_from_file_location("ideacion_canal", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"No se pudo cargar {SCRIPT}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestIdeacionCanal(unittest.TestCase):
    def test_leer_fuentes_cuenta_todas_las_filas_del_index(self):
        lineas = (RAIZ / "index.md").read_text(encoding="utf-8").splitlines()
        filas = [linea for linea in lineas if re.match(r"^\| \[", linea)]
        fuentes = cargar_modulo().leer_fuentes()
        self.assertGreater(len(filas), 0)
        self.assertEqual(len(fuentes), len(filas))
        self.assertTrue(
            any("/" in f["dominio"] for f in fuentes),
            "leer_fuentes() debe incluir dominios con '/'",
        )

    def test_salida_con_pythonioencoding_cp1252_no_falla_y_es_utf8_legible(self):
        env = dict(os.environ)
        env["PYTHONIOENCODING"] = "cp1252"
        r = subprocess.run(
            [sys.executable, str(SCRIPT)],
            capture_output=True,
            cwd=str(RAIZ),
            env=env,
            timeout=60,
        )
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", errors="replace"))
        try:
            stdout = r.stdout.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail(f"stdout no es UTF-8 legible con PYTHONIOENCODING=cp1252: {exc}")
        stderr = r.stderr.decode("utf-8", errors="replace")
        self.assertIn("Fuentes parseadas:", stdout)
        self.assertNotIn("\ufffd", stdout)
        self.assertNotIn("\ufffd", stderr)
        self.assertNotIn("Traceback", stderr)


if __name__ == "__main__":
    unittest.main()
