from dataclasses import dataclass

@dataclass 
class Student:
    name: str
    score: float

    def __str__(self) -> str:
    return f"{self.name:<20} {self.score:>6.1}"
