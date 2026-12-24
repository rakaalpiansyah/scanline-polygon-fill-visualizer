import unittest

from scanline_polygon_fill import DEFAULT_POLYGON, scanline_polygon_fill


class ScanlineTests(unittest.TestCase):
    def test_default_polygon_counts_notch_once(self):
        pixels = scanline_polygon_fill(DEFAULT_POLYGON)
        self.assertEqual(pixels.count((30, 30)), 1)
        self.assertEqual(len(pixels), len(set(pixels)))

    def test_touching_spans_keep_the_shared_pixel_and_the_gap_above(self):
        polygon = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
        for vertices in [polygon, polygon[::-1]]:
            pixels = scanline_polygon_fill(vertices)
            self.assertEqual([x for x, y in pixels if y == 2], [0, 1, 2, 3, 4])
            self.assertEqual([x for x, y in pixels if y == 3], [0, 1, 3, 4])
            self.assertFalse(any(y == 4 for x, y in pixels))
