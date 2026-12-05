import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "Main Calculator" / "bet_spider"
sys.path.insert(0, str(APP))

from check_teams_dates_leagues import live_match_check
from dictionaries import non_cleaned_dictionaries, dictionaries_with_bet_data
from json_loader import load_json
from runner import main


class OfflineSmokeTests(unittest.TestCase):
    def setUp(self):
        for mapping in (non_cleaned_dictionaries, dictionaries_with_bet_data):
            for value in mapping.values():
                value.clear()

    def test_match_normalization(self):
        left = {"team_1": "Example-North", "team_2": "Example-South"}
        right = {"team_1": "Example North", "team_2": "Example South"}
        self.assertTrue(live_match_check(left, right))

    def test_loader_preserves_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dictionary_bet_over_opap.json"
            original = json.dumps({"demo": {"team_1": "Fictional"}})
            path.write_text(original, encoding="utf-8")
            load_json(directory)
            self.assertIn("demo", non_cleaned_dictionaries[path.stem])
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_demo_runs_original_pipeline(self):
        fixture = ROOT / "examples" / "synthetic"
        before = {p.name: p.read_bytes() for p in fixture.glob("*.json")}
        output = io.StringIO()
        with patch.dict(os.environ, {}), contextlib.redirect_stdout(output):
            main()
        self.assertIn("OFFLINE DEMO", output.getvalue())
        self.assertIn("Example North", output.getvalue())
        self.assertEqual(before, {p.name: p.read_bytes() for p in fixture.glob("*.json")})


if __name__ == "__main__":
    unittest.main()
