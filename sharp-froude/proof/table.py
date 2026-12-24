"""Match a full replay to the published CSV and the table in Appendix A."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(path):
    with path.open(newline="", encoding="ascii") as stream:
        return list(csv.reader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--cross-check", action="store_true")
    args = parser.parse_args()
    standard = load(ROOT / "bounds.csv")
    replay = load(args.results)
    if len(standard) != 36 or len(replay) != 36 or standard[0] != replay[0]:
        raise ValueError("expected a header and all 35 intervals")
    for row, expected in zip(replay[1:], standard[1:]):
        if args.cross_check:
            row[2] = str(int(row[2]) - 13)
        if row != expected:
            raise ValueError(f"replay mismatch in {expected[0]}")
    tex = (ROOT.parent / "cover.tex").read_text(encoding="ascii")
    printed = []
    for line in tex.splitlines():
        if "&" in line:
            if not line.endswith(r"\\"):
                raise ValueError("incomplete table row")
            cells = [s.strip() for s in line[:-2].split("&")]
            printed.append(cells)
    if len(printed) != 35:
        raise ValueError("expected 35 rows in the paper")
    for cells, row in zip(printed, standard[1:]):
        name, poles, nodes, left, right, error, speed = row
        title = r"\textbf{Center}" if name == "center" else name
        bound = "3e-29" if name == "center" else "5e-8" if int(name[1:]) <= 28 else "2e-9"
        if error != bound or cells != [title, poles, nodes, left, right, speed or r"\textemdash"]:
            raise ValueError(f"manuscript mismatch in {name}")
    print("All 35 intervals agree with the CSV and Appendix A.")


if __name__ == "__main__":
    main()
