"""python_core.py - Part 1: menu-driven program, collections, strings, comprehensions."""
import csv
import os

SAMPLE_RECORDS = [
    {"id": "S1001", "name": "  divya murugan ", "dept": "CS", "marks": (70, 63, 75, 75, 79)},
    {"id": "S1002", "name": "MEENA NATHAN", "dept": "ECE", "marks": (63, 55, 52, 54, 75)},
    {"id": "S1003", "name": "rahul selvam", "dept": "CS", "marks": (66, 72, 48, 58, 81)},
    {"id": "S1004", "name": "Suresh Pillai", "dept": "IT", "marks": (67, 44, 43, 55, 63)},
    {"id": "S1005", "name": " janani krishnan", "dept": "IT", "marks": (88, 91, 84, 90, 87)},
]


def string_demo(records):
    print("\n--- String methods ---")
    for r in records:
        clean = r["name"].strip().title()
        first, last = clean.split()[0], clean.split()[-1]
        print(f"{clean:18} first={first:8} last={last:8} initials={first[0]}{last[0]} "
              f"first3={clean[:3]}")


def comprehension_demo(records):
    print("\n--- Comprehensions, tuples and sets ---")
    totals = {r["id"]: sum(r["marks"]) for r in records}                # dict comp
    high = [r["name"].strip().title() for r in records
            if sum(r["marks"]) / len(r["marks"]) > 75]                  # list comp
    depts = {r["dept"] for r in records}                                # set comp
    all_marks = [m for r in records for m in r["marks"] if m > 75]
    print("Totals {ID: total}:", totals)
    print("Average > 75:", high)
    print("Unique departments:", depts)
    print("Individual marks > 75:", all_marks)
    a, b = {"CS", "IT", "ECE"}, {"IT", "Mechanical"}
    print("Set ops  union:", a | b, " intersection:", a & b, " difference:", a - b)
    print("Tuple (immutable) marks of first student:", records[0]["marks"])


def load_records_from_csv(path="cleaned_students.csv"):
    """Use the full cleaned data in the menu when available."""
    if not os.path.exists(path):
        return SAMPLE_RECORDS
    recs = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            marks = tuple(float(row[s]) for s in ["Math", "Python", "Statistics", "DBMS", "English"])
            recs.append({"id": row["Student_ID"], "name": row["Name"],
                         "dept": row["Department"], "marks": marks})
    return recs


def lookup(records):
    sid = input("Enter student ID (e.g. S1017): ").strip().upper()
    for r in records:
        if r["id"] == sid:
            avg = sum(r["marks"]) / len(r["marks"])
            print(f"{r['id']} | {r['name'].strip().title()} | {r['dept']} | "
                  f"Total {sum(r['marks']):.0f} | Avg {avg:.1f}")
            return
    print("Student not found.")


def toppers(records, n=3):
    ranked = sorted(records, key=lambda r: sum(r["marks"]), reverse=True)[:n]
    for i, r in enumerate(ranked, 1):
        print(f"{i}. {r['name'].strip().title()} ({r['dept']}) - total {sum(r['marks']):.0f}")


def count_by_dept(records):
    counts = {}
    for r in records:
        counts[r["dept"]] = counts.get(r["dept"], 0) + 1
    for d, c in sorted(counts.items()):
        print(f"{d:12}{c}")


def menu(records):
    while True:
        print("\n===== STUDENT MENU =====\n1. Lookup by ID\n2. Show toppers\n"
              "3. Count by department\n4. Exit")
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            lookup(records)
        elif choice == "2":
            toppers(records)
        elif choice == "3":
            count_by_dept(records)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
            continue


if __name__ == "__main__":
    string_demo(SAMPLE_RECORDS)
    comprehension_demo(SAMPLE_RECORDS)
    menu(load_records_from_csv())
