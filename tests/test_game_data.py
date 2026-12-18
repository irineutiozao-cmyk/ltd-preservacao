import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GameDataTests(unittest.TestCase):
    def load(self, name):
        return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

    def test_48_unique_levels(self):
        data = self.load("levels.json")
        levels = data["levels"]
        self.assertEqual(data["level_count"], 48)
        self.assertEqual(len(levels), 48)
        self.assertEqual(len({x["id"] for x in levels}), 48)
        self.assertEqual(levels[0]["id"], "LEVEL_001")
        self.assertEqual(levels[-1]["id"], "LEVEL_048")

    def test_runner_distribution(self):
        data = self.load("levels.json")
        counts = {}
        for level in data["levels"]:
            counts[level["runner_id"]] = counts.get(level["runner_id"], 0) + 1
        self.assertEqual(counts, {
            "bugs_bunny": 12, "tweety": 8, "daffy_duck": 8,
            "wile_e_coyote": 7, "speedy_gonzales": 7,
            "taz": 5, "road_runner": 1
        })

    def test_chaser_distribution(self):
        data = self.load("levels.json")
        counts = {}
        for level in data["levels"]:
            counts[level["chaser_id"]] = counts.get(level["chaser_id"], 0) + 1
        self.assertEqual(counts, {
            "elmer_fudd": 17, "sylvester": 15, "gossamer": 8,
            "road_runner": 7, "wile_e_coyote": 1
        })

    def test_every_level_has_playable_configuration(self):
        for level in self.load("levels.json")["levels"]:
            self.assertGreater(level["target_distance"], 0)
            self.assertTrue(level["obstacle_sets"])
            self.assertTrue(level["objectives"])
            self.assertIn(level["difficulty_profile"],
                          {"tutorial", "easy", "normal", "advanced", "hard", "expert"})

    def test_character_and_chaser_registries(self):
        self.assertEqual(len(self.load("characters.json")["characters"]), 7)
        self.assertEqual(len(self.load("chasers.json")["chasers"]), 5)
        self.assertGreaterEqual(len(self.load("obstacles.json")["obstacles"]), 5)


if __name__ == "__main__":
    unittest.main()
