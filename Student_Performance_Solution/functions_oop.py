"""functions_oop.py - Part 2: functions, lambda/map/filter and OOP."""


def calculate_grade(marks, pass_mark=40):
    """Return a letter grade. Below pass_mark is an 'F'."""
    if marks < pass_mark:
        return "F"
    elif marks >= 85:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 55:
        return "C"
    return "D"


def average(*marks):
    """Average of any number of marks (*args)."""
    return round(sum(marks) / len(marks), 2) if marks else 0


class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self._marks = list(marks)          # private (by convention) marks list

    def get_marks(self):
        return list(self._marks)           # return a copy so it can't be changed

    def total(self):
        return sum(self._marks)

    def average(self):
        return average(*self._marks)

    def grade(self):
        return calculate_grade(self.average())

    def get_remark(self):
        return "Keep working hard." if self.average() < 60 else "Good performance."

    def __str__(self):
        return f"{self.student_id} | {self.name} | Avg {self.average()} | {self.grade()}"


class TopperStudent(Student):
    """A student who is a topper - overrides get_remark (polymorphism)."""

    def get_remark(self):
        return f"Excellent! {self.name} is a topper."


def demo():
    print("calculate_grade(72):", calculate_grade(72))
    print("calculate_grade(45, pass_mark=50):", calculate_grade(45, pass_mark=50))
    print("calculate_grade(marks=90):", calculate_grade(marks=90))
    print("average(70, 80, 90):", average(70, 80, 90))

    marks = [35, 48, 62, 77, 91, 28]
    squared_pct = list(map(lambda m: min(m + 5, 100), marks))      # grace marks
    passed = list(filter(lambda m: m >= 40, marks))
    print("map  (+5 grace):", squared_pct)
    print("filter (>= 40):", passed)

    people = [Student("S1", "Asha", [60, 55, 58, 62, 70]),
              TopperStudent("S2", "Bala", [92, 88, 95, 90, 85])]
    for p in people:                                                # polymorphism
        print(p, "->", p.get_remark())


if __name__ == "__main__":
    demo()
