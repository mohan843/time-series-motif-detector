import unittest

from motif_detector import find_motifs, subsequence_distance, z_normalize


class MotifDetectorTests(unittest.TestCase):
    def test_z_normalize_has_zero_mean_and_unit_scale(self):
        normalized = z_normalize([2, 4, 6])
        self.assertAlmostEqual(sum(normalized), 0.0)
        self.assertAlmostEqual(sum(value * value for value in normalized) / 3, 1.0)

    def test_identical_shape_has_zero_distance(self):
        series = [0, 1, 2, 3, 10, 20, 30, 40]
        self.assertAlmostEqual(subsequence_distance(series, 0, 4, 4), 0.0)

    def test_finds_repeated_pattern(self):
        series = [0, 1, 2, 1, 0, 4, 5, 6, 5, 4, 0, 1, 2, 1, 0]
        motifs = find_motifs(series, 5, top_k=1)
        self.assertEqual((motifs[0].first_start, motifs[0].second_start), (0, 10))
        self.assertAlmostEqual(motifs[0].distance, 0.0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            z_normalize([])
        with self.assertRaises(ValueError):
            find_motifs([1, 2], 3)
        with self.assertRaises(ValueError):
            find_motifs([1, 2, 3], 2, exclusion=-1)


if __name__ == "__main__":
    unittest.main()
