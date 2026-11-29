import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ad_weijinci.core import scan_ad_copy


class TestAdWeijinci(unittest.TestCase):
    def test_detects_high_risk_copy(self) -> None:
        res = scan_ad_copy("Are you overweight? 全网最低价，彻底治愈，7天瘦10斤！")
        self.assertGreaterEqual(res["hit_count"], 4)
        self.assertEqual(res["verdict"], "HIGH_RISK_REJECT")

    def test_clean_copy_passes(self) -> None:
        res = scan_ad_copy("Designed for daily comfort with breathable organic cotton and transparent 30-day returns.")
        self.assertEqual(res["hit_count"], 0)
        self.assertEqual(res["verdict"], "PASS")


if __name__ == "__main__":
    unittest.main()
