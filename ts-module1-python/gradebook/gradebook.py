import sys
import csv
from statistics import mean, median

def main():
    filename = get_filename()
    students = load_students(filename)

    if not students:
        sys.exit("No valid student scores found.")

    scores = [s["score"] for s in students]
    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])

    print(f"Students: {len(students)}")
    print(f"Mean: {mean(scores):.1f}")
    print(f"Median: {median(scores):.1f}")
    print(f"Highest: {highest['name']} ({format_score(highest['score'])})")
    print(f"Lowest: {lowest['name']} ({format_score(lowest['score'])})")

    write_report(students, "report.txt")
    print("Report saved to report.txt")

def get_filename():
    if len(sys.argv) < 2:
        sys.exit("Too few arguments")

    if len(sys.argv) > 2:
        sys.exit("Too many arguments")

    filename = sys.argv[1]
    if not sys.argv[1].endswith(".csv"):
        sys.exit("File must be a .csv file")

    return filename

def load_students(filename):
    
    students = []

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:  
                name = row["name"].strip()
                raw_score = row["score"].strip()
                try:
                    score = float(raw_score)
                except ValueError:
                    print(f'Skipping {name}: score "{raw_score}" is not a number')
                    continue

                students.append({
                    "name": name,
                    "course": row.get("course", "").strip(),
                    "score": score,
                    "grade": letter(score),
                })

    except FileNotFoundError:
        sys.exit(f"File does not exist: {filename}")

    return students


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def format_score(score):
    return int(score) if score.is_integer() else score

def write_report(students, output_file):
    ranked = sorted(students, key=lambda s: s["score"], reverse=True)
    with open(output_file, "w", encoding="utf-8") as file:
        for s in ranked:
            file.write(f"{s['name']}, {format_score(s['score'])}, {s['grade']}\n")

if __name__ == "__main__":
    main()