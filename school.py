from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Student class using @dataclass
# ---------------------------------------------------------------------------
@dataclass
class Student:
    name: str
    score: float

    def __str__(self) -> str:
        return f"{self.name:<20} {self.score:>6.1f}"


# 1. Enter students


def enter_students() -> list[Student]:

    students: list[Student] = []
    print("=" * 50)
    print("   Class Score Manager")
    print("=" * 50)
    print("Enter student names and scores.")
    print("Type 'done' as the name when finished.\n")

    while True:
        name = input("Student name (or 'done') : ").strip()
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


def demo_mode() -> list[Student]:
    """Return a preset list of students for quick testing."""
    return [
        Student("Alice", 92.0),
        Student("Bob", 78.5),
        Student("Charlie", 65.0),
        Student("Diana", 88.0),
        Student("Eve", 54.5),
        Student("Frank", 71.0),
        Student("Grace", 95.0),
        Student("Hank", 42.0),
    ]


def display_report(students: list[Student]) -> None:
    for s in students:
        print(s)


def find_max_score(students: list[Student]) -> Student | None:
    if not students:
        return None
    return max(students, key=lambda s: s.score)


def main() -> None:
    # students = enter_students()
    students = demo_mode()
    display_report(students)
    print(f"The max score belong to : {find_max_score(students)}")


if __name__ == "__main__":
    main()
