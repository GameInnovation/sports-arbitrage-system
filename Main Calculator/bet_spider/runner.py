"""Run the historical calculator with synthetic, offline demonstration data."""
from pathlib import Path
import os


def main():
    demo = Path(__file__).resolve().parents[2] / "examples" / "synthetic"
    os.environ["ARBITRAGE_DATA_DIR"] = str(demo)
    from calculator import go_for_arbs_if_pass_check
    print("OFFLINE DEMO — fictional matches and odds; no account or network access.")
    go_for_arbs_if_pass_check()


if __name__ == "__main__":
    main()
