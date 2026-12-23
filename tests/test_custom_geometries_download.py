"""The cached form of an OpenStreetMap download must not depend on anything but the map itself."""
import importlib.util
import json
import unittest
from pathlib import Path

BUILD = Path(__file__).resolve().parents[1] / "data" / "custom-geometries" / "build.py"


def load():
    spec = importlib.util.spec_from_file_location("custom_geometries_build", BUILD)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def answer(user, uid, version=3):
    return {"osm3s": {"copyright": "ODbL", "timestamp_osm_base": user},
            "elements": [{"type": "relation", "id": 7, "version": version, "timestamp": "2026-01-01T00:00:00Z",
                          "changeset": 5, "user": user, "uid": uid, "tags": {"name": "A"}, "members": []}]}


class OsmCanonicalTest(unittest.TestCase):
    def setUp(self):
        self.canonical = load().osm_canonical

    def test_a_renamed_contributor_changes_nothing(self):
        self.assertEqual(self.canonical(answer("old name", 1), "d"), self.canonical(answer("new name", 2), "d"))

    def test_an_edit_of_the_map_does(self):
        self.assertNotEqual(self.canonical(answer("a", 1), "d"), self.canonical(answer("a", 1, version=4), "d"))

    def test_the_answer_itself_is_left_alone(self):
        data = answer("a", 1)
        self.canonical(data, "d")
        self.assertEqual(data["elements"][0]["user"], "a")
        self.assertNotIn("user", json.loads(self.canonical(data, "d"))["elements"][0])


if __name__ == "__main__":
    unittest.main()
