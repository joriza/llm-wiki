# -*- coding: utf-8 -*-
"""Offline tests for the shared YouTube helpers (no network access).

Run: python .atl/test_yt_common.py
"""
import unittest
from types import SimpleNamespace

import yt_common


class TestSlugify(unittest.TestCase):
    def test_acentos_y_espacios(self):
        self.assertEqual(yt_common.slugify("¡Hola, mundo! ¿Qué tal?"), "hola-mundo-que-tal")

    def test_limita_a_80_y_recorta_guiones(self):
        s = yt_common.slugify("a" * 100)
        self.assertEqual(len(s), 80)
        self.assertFalse(s.startswith("-"))
        self.assertFalse(s.endswith("-"))

    def test_vacio(self):
        self.assertEqual(yt_common.slugify(""), "")


class TestFmtTs(unittest.TestCase):
    def test_valores(self):
        self.assertEqual(yt_common.fmt_ts(0), "00:00")
        self.assertEqual(yt_common.fmt_ts(59.6), "01:00")
        self.assertEqual(yt_common.fmt_ts(3661), "61:01")


class TestBlockify(unittest.TestCase):
    @staticmethod
    def cues(pairs):
        return [SimpleNamespace(start=s, text=t) for s, t in pairs]

    def test_agrupa_cortos_hasta_sentence_larga(self):
        # Un bloque de <220 chars con cierre de oración no debe separarse;
        # al superar 220 y terminar en oración, se vacía en el siguiente corte.
        text_a = "Hola mundo."
        cues = self.cues([(0, text_a), (2, "Segunda frase.")])
        blocks = yt_common.blockify(cues)
        self.assertEqual(len(blocks), 1)
        self.assertEqual(blocks[0], (0, "Hola mundo. Segunda frase."))

    def test_corta_en_220_si_termina_oracion(self):
        first = ("A" * 219) + "."
        cues = self.cues([(0, first), (5, "Siguiente.")])
        blocks = yt_common.blockify(cues)
        self.assertEqual(len(blocks), 2)
        self.assertEqual(blocks[0][0], 0)
        self.assertEqual(blocks[1], (5, "Siguiente."))

    def test_corta_en_480_sin_oracion(self):
        cues = self.cues([(0, "x" * 240), (10, "y" * 240), (20, "z")])
        blocks = yt_common.blockify(cues)
        self.assertEqual(len(blocks), 2)
        self.assertEqual(blocks[0][0], 0)
        self.assertEqual(len(blocks[0][1]), 240 + 1 + 240)
        self.assertEqual(blocks[1], (20, "z"))

    def test_ignora_vacios_y_normaliza_espacios(self):
        cues = self.cues([(0, "  "), (1, "Hola\nmundo"), (2, "  "), (3, "  fin  ")])
        blocks = yt_common.blockify(cues)
        self.assertEqual(blocks, [(1, "Hola mundo fin")])

    def test_vacio(self):
        self.assertEqual(yt_common.blockify([]), [])


if __name__ == "__main__":
    unittest.main()
