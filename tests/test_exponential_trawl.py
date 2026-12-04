import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from exponential_trawl import TrawlParameters, simulate, empirical_acf, theoretical_fleeting_moments


class TestTrawl(unittest.TestCase):
    def test_exact_decomposition(self):
        x = simulate(TrawlParameters(duration=20, step=.2), seed=42)
        np.testing.assert_array_equal(x['price'], x['fleeting'] + x['permanent'])
        for name in ('price', 'fleeting', 'permanent'):
            self.assertTrue(np.issubdtype(x[name].dtype, np.integer))

    def test_seed_reproducibility(self):
        p = TrawlParameters(duration=15)
        a, b = simulate(p, 31), simulate(p, 31)
        np.testing.assert_array_equal(a['price'], b['price'])

    def test_zero_intensity(self):
        p = TrawlParameters(lambda_positive=0, lambda_negative=0)
        a = simulate(p)
        self.assertEqual(a['n_events'], 0)
        self.assertTrue(np.all(a['price'] == 0))

    def test_theoretical_moments_and_acf(self):
        p = TrawlParameters(lambda_positive=.9, lambda_negative=.5, decay=2, b=.25)
        m, v = theoretical_fleeting_moments(p)
        self.assertAlmostEqual(m, .15)
        self.assertAlmostEqual(v, .525)
        self.assertAlmostEqual(empirical_acf(np.array([1., 2., 3., 2.]), 2)[0], 1.)

    def test_reject_invalid_parameters(self):
        with self.assertRaises(ValueError):
            TrawlParameters(b=1.3)
        with self.assertRaises(ValueError):
            TrawlParameters(decay=0)


if __name__ == '__main__':
    unittest.main()
