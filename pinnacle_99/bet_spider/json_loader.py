"""Read JSON dictionaries from a local directory without deleting input files."""
import json
import os
from pathlib import Path
from dictionaries import non_cleaned_dictionaries


def json_cleaner():
    """Legacy compatibility: input files are never erased in this archive."""
    return None


def load_json(directory=None):
    """Merge recognized JSON dictionary files into the original containers."""
    directory = Path(directory or os.environ.get("ARBITRAGE_DATA_DIR", "data"))
    for path in sorted(directory.rglob("*.json")):
        if path.stem not in non_cleaned_dictionaries:
            continue
        try:
            with path.open(encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, dict):
                non_cleaned_dictionaries[path.stem].update(data)
        except (OSError, ValueError):
            print("Skipping unreadable or invalid JSON:", path.name)
