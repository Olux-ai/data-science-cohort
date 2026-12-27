#Read scores.csv (name, score) and print the mean, median, top and bottom student

import csv
import sys
from statistics import mean, median


def main():
    students = []

    try:
        with open("scores.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    score = float(row["score"])
                except (ValueError, TypeError, KeyError):
                    print(f'Skipping {row.get("name", "row")}: invalid score')
                    continue
                students.append({"name": row["name"].strip(), "score": score})
    except FileNotFoundError:
        sys.exit("File does not exist")

    if not students:
        sys.exit("No valid scores found")


    scores = [s["score"] for s in students]
    top = max(students, key=lambda s: s["score"])
    bottom = min(students, key=lambda s: s["score"])


    print(f"Mean: {mean(scores):.1f}")
    print(f"Median: {median(scores):.1f}")
    print(f"Top: {top['name']} ({top['score']})")
    print(f"Bottom: {bottom['name']} ({bottom['score']})")

if __name__ == "__main__":
    main()