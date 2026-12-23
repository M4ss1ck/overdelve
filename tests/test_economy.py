import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "tools"))
import economy_sim as sim


class EconomyTest(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads(sim.PATH.read_text())
        self.tb = sim.Tables(self.cfg)

    def test_every_level_gives_a_visible_gain(self):
        gains = [b / a - 1 for a, b in zip(self.tb.mult[1:], self.tb.mult[2:])]
        self.assertGreaterEqual(min(gains), 0.015)

    def test_boss_is_beatable_at_every_rank_without_renown_or_heroes(self):
        best = self.tb.mult[-1] / self.tb.mult[self.cfg["boss"]["first_level_target"]]
        for rank in range(self.cfg["rank"]["ceiling_by_depth"][-1]):
            need = (self.cfg["rank"]["boss_growth"] / self.cfg["rank"]["income"]) ** rank
            self.assertGreater(best, need, f"Rank {rank}")

    def test_ranks_leave_room_for_every_depth(self):
        ceilings = self.cfg["rank"]["ceiling_by_depth"]
        self.assertEqual(ceilings, sorted(set(ceilings)))
        self.assertGreaterEqual(ceilings[1], self.cfg["depth_100_rank"])

    def test_offline_income_stops_at_the_cap(self):
        def gold_after(hours):
            game = sim.Game(self.cfg)
            planet = game.planets[0]
            planet.play(game, planet.start + hours * 3600, planet.start + hours * 3600)
            return planet.gold
        self.assertLess(gold_after(4), gold_after(8))
        self.assertEqual(gold_after(8), gold_after(100))

    def test_first_planet_pacing(self):
        game = sim.Game(self.cfg)
        days = game.play_until_cleared(0, 10)
        self.assertAlmostEqual(days, sim.CLEAR_DAYS[0], delta=sim.CLEAR_DAYS[0] * sim.TOLERANCE)
        minutes = (game.runs[0][3] - 18 * 3600) / 60
        self.assertAlmostEqual(minutes, sim.FIRST_RUN_MINUTES, delta=sim.FIRST_RUN_MINUTES * sim.TOLERANCE)


if __name__ == "__main__":
    unittest.main()
