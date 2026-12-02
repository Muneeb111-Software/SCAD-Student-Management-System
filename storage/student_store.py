
from typing import List, Optional
from models.student import Student


class StudentStore:
    """Manage student records in temporary memory."""

    def __init__(self) -> None:
        self.students: List[Student] = []
        self.next_id: int = 1

    def get_all(self) -> List[Student]:
        """Return all student records."""
        return self.students

    def add(self, name: str, mark: float) -> Student:
        """Add a student and generate a unique ID."""
        student: Student = {
            "id": self.next_id,
            "name": name,
            "mark": mark
        }

        self.students.append(student)
        self.next_id += 1

        return student

    def find_by_id(self, student_id: int) -> Optional[Student]:
        """Find a student using their ID."""
        for student in self.students:
            if student["id"] == student_id:
                return student

        return None

    def delete(self, student_id: int) -> bool:
        """Delete a student using their ID."""
        student = self.find_by_id(student_id)

        if student is None:
            return False

        self.students.remove(student)
        return True
