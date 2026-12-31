import argparse
import csv
from collections import defaultdict
from statistics import correlation, mean

PASS_MARK = 10
FACTORS = {"studytime": "Study time", "failures": "Past failures", "internet": "Internet", "higher": "Wants university"}


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def grades(rows):
    return [int(r["G3"]) for r in rows]


def summary(rows):
    marks = grades(rows)
    passed = sum(m >= PASS_MARK for m in marks) / len(marks)
    return f"{len(marks):>4} students  avg {mean(marks):5.2f}  pass {passed:.0%}"


def group_by(rows, key):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    return dict(sorted(groups.items()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", default="students_sample.csv")
    args = parser.parse_args()

    rows = load(args.file)
    print("Overall")
    print(summary(rows))

    for key, title in FACTORS.items():
        print(f"\n{title}")
        for value, group in group_by(rows, key).items():
            print(f"{value:<6}{summary(group)}")

    first = [int(r["G1"]) for r in rows]
    print(f"\nCorrelation between first period and final grade: {correlation(first, grades(rows)):.2f}")


if __name__ == "__main__":
    main()
