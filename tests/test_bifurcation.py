import unittest
import numpy as np
from src.bifurcation import (
    compute_tent_bifurcation,
    compute_logistic_bifurcation,
)

class TestBifurcationDiagrams(unittest.TestCase):

    def test_tent_contraction_below_one(self):
        p_vals, x_kept, _, _ = compute_tent_bifurcation(
            p_min=0.1, p_max=0.9, num_p=9, n_transient=400, n_keep=50
        )
        self.assertTrue(np.all(x_kept < 1e-10))

    def test_tent_attractor_boundaries(self):
        p_vals, x_kept, _, _ = compute_tent_bifurcation(
            p_min=1.5, p_max=1.5, num_p=1, n_transient=600, n_keep=200
        )
        states = x_kept[:, 0]
        self.assertGreaterEqual(states.min(), 0.375 - 1e-3)
        self.assertLessEqual(states.max(), 0.75 + 1e-3)

    def test_tent_chaos_at_two(self):
        p_vals, x_kept, _, _ = compute_tent_bifurcation(
            p_min=2.0, p_max=2.0, num_p=1, n_transient=500, n_keep=300
        )
        states = x_kept[:, 0]
        self.assertTrue(np.any(states < 0.5))
        self.assertTrue(np.any(states > 0.5))

    def test_logistic_fixed_point_and_period_two(self):
        _, x_kept_20, _, _ = compute_logistic_bifurcation(
            r_min=2.0, r_max=2.0, num_r=1, n_transient=400, n_keep=50
        )
        self.assertAlmostEqual(float(x_kept_20[:, 0].mean()), 0.5, places=4)

        _, x_kept_32, _, _ = compute_logistic_bifurcation(
            r_min=3.2, r_max=3.2, num_r=1, n_transient=500, n_keep=100
        )
        unique_points = np.unique(np.round(x_kept_32[:, 0], 3))
        self.assertEqual(len(unique_points), 2)

if __name__ == "__main__":
    unittest.main()
