import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from generate import (MockProvider, SeedanceProvider, ShotRequest,
                      ViduProvider, run_shots)

def shot(i=1, **kw):
    base = dict(shot_id=f"shot-{i}", prompt_zh="青衣少年立于宗门前",
                prompt_en="a youth in teal robe before a sect gate",
                negative="no text, no watermark",
                reference_image="assets/characters/qingyi-shaonian-reference.png")
    return ShotRequest(**{**base, **kw})

class TestSkeleton(unittest.TestCase):
    def test_dry_run_three_shots(self):
        rs = run_shots(MockProvider(), [shot(i) for i in (1, 2, 3)], budget_cap=0)
        self.assertEqual([r.status for r in rs], ["dry_run"] * 3)
        self.assertTrue(all(
            set(r.acceptance) == {"robe_color_stable", "subject_scale_ok",
                                  "no_pseudo_text", "ratio_kept",
                                  "cost_recorded"} for r in rs))

    def test_ratio_pinned(self):
        with self.assertRaises(ValueError):
            run_shots(MockProvider(), [shot(ratio="9:16")], budget_cap=0)

    def test_resolution_pinned_to_720p_estimates(self):
        with self.assertRaises(ValueError):
            run_shots(MockProvider(), [shot(resolution="1080p")], budget_cap=0)

    def test_vidu_estimate_matches_selection_doc(self):
        # 三镜 30 秒 720p ≈ 1.5 USD，错峰 ≈ 0.75
        v = ViduProvider()
        self.assertAlmostEqual(sum(v.estimate_cost(shot(i)) for i in (1, 2, 3)), 1.5)
        self.assertAlmostEqual(
            sum(ViduProvider(off_peak=True).estimate_cost(shot(i)) for i in (1, 2, 3)), 0.75)

    def test_seedance_estimate(self):
        s = SeedanceProvider()
        self.assertAlmostEqual(sum(s.estimate_cost(shot(i)) for i in (1, 2, 3)), 29.7)

    def test_budget_guard_blocks(self):
        with self.assertRaises(RuntimeError):
            run_shots(ViduProvider(), [shot(i) for i in (1, 2, 3)], budget_cap=1.0)

    def test_real_submit_not_wired_yet(self):
        with self.assertRaises(NotImplementedError):
            ViduProvider().submit(shot())

if __name__ == "__main__":
    unittest.main()
