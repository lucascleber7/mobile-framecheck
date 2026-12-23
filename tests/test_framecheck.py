import csv
import io
import unittest
import framecheck as fc

class FrameCheckTests(unittest.TestCase):
    def test_constant_60fps(self):
        s = fc.summarize([1000 / 60] * 60, 60)
        self.assertAlmostEqual(s["average_fps"], 60)
        self.assertEqual(s["over_budget_frames"], 0)

    def test_hitch_is_detected(self):
        s = fc.summarize([10, 10, 10, 100], 60)
        self.assertEqual(s["over_budget_frames"], 1)
        self.assertEqual(s["p99_ms"], 100)
        self.assertEqual(s["worst_ms"], 100)

    def test_csv_units_and_invalid_values(self):
        self.assertEqual(fc.parse_csv(io.StringIO("frame_ms\n16.5\n20\n")), [16.5, 20])
        for value in ("", "nan", "inf", "0", "-1", "abc"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                fc.parse_csv(io.StringIO("frame_ms\n" + value + "\n"))

    def test_comparison(self):
        result = fc.compare(fc.summarize([20] * 5, 60), fc.summarize([10] * 5, 60))
        self.assertAlmostEqual(result["mean_ms_change_pct"], -50)
        self.assertAlmostEqual(result["average_fps_change_pct"], 100)

    def test_no_samples(self):
        with self.assertRaises(ValueError):
            fc.summarize([], 60)

    def test_bad_target(self):
        for target in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                fc.summarize([16], target)
