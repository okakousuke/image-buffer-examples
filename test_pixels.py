import unittest
from pathlib import Path
from pixels import rows, crop, unpack10
from demo import render, ramp


class TestPixels(unittest.TestCase):
    def test_stride(self):
        raw = bytes.fromhex("010203 FF 040506")
        self.assertEqual(rows(raw, 1, 2, 4), [[(1, 2, 3)], [(4, 5, 6)]])

    def test_bgr(self):
        self.assertEqual(rows(bytes(range(6)), 2, 1, 6, "BGR"),
                         [[(2, 1, 0), (5, 4, 3)]])

    def test_bad_inputs(self):
        for args in [(1, 2, 4), (1, 1, 2), (0, 1, 3), (1, 1, 3, "XYZ")]:
            with self.assertRaises(ValueError):
                rows(bytes(6), *args)

    def test_negative_top(self):
        with self.assertRaises(ValueError):
            crop([[1]], 0, -1, 1, 1)

    def test_crop(self):
        self.assertEqual(crop([[0, 1], [2, 3]], 1, 1, 2, 2), [[3]])
        with self.assertRaises(ValueError):
            crop([[1]], 0, 0, 2, 1)

    def test_alignment(self):
        for n in range(1024):
            self.assertEqual(unpack10(n << 6, "high"), n)
            self.assertEqual(unpack10(n, "low"), n)
        with self.assertRaises(ValueError):
            unpack10(65536, "high")

    def test_ramp(self):
        self.assertEqual(ramp("low")[0], [(0, 0, 0)] * 16)
        self.assertEqual(ramp("high")[0][-1], (240, 240, 240))

    def test_html(self):
        page = Path(__file__).with_name("comparison.html").read_text(encoding="utf-8")
        self.assertEqual(page.strip(), render())
        self.assertEqual(page.count("<svg"), 8)
