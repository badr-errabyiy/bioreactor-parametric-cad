import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bioreactor_sizing import size_tsad_pilot  # noqa: E402


class TestBioreactorSizing(unittest.TestCase):
    def test_50l_pilot_1_to_3_ratio(self) -> None:
        r1, r2 = size_tsad_pilot(0.050, r1_to_r2_ratio=1.0 / 3.0)
        self.assertAlmostEqual(r1.working_volume_m3, 0.0125)
        self.assertAlmostEqual(r2.working_volume_m3, 0.0375)
        self.assertGreater(r2.inner_diameter_m, r1.inner_diameter_m)
        self.assertGreaterEqual(r1.min_wall_thickness_m, 0.003)


if __name__ == "__main__":
    unittest.main()
