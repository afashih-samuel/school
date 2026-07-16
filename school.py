from dataclasses import dataclass
from re import S


# ---------------------------------------------------------------------------
# Student class using @dataclass
# ---------------------------------------------------------------------------
@dataclass
class Student:
    name: str
    score: float

    def __str__(self) -> str:
        return f"{self.name:<20} {self.score:>6.1}"


# 1. Enter students


def enter_students() -> list[Student]:

    students: list[Student] = []
    print("=" * 50)
    print("   Class Score Manager")
    print("=" * 50)
    print("Enter student names and scores.")
    print("Type 'done' as the name when finished.\n")

    while True:
        name = input("Student nane (or 'done')").strip()
        if name.lower() == "done":
            break
        if not name:
            print("   Name cannot be empty. Try again.")
            continue

        while True:
            score_input = input(f"  Score for {name}: ").strip()
            try:
                score = float(score_input)
                if score < 0 or score > 100:
                    print("Score should be between 0 and 100. Try again.")
                    continue
                break
            except ValueError:
                print("  Invalid number. Try again.")
        students.append(Student(name=name, score=score))
        print(f"  Added: {name} -- {score}\n")

    return students
