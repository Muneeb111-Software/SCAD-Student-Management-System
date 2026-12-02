
from typing import List, Optional
from config import MIN_MARK, MAX_MARK
from models.student import Student
from storage.student_store import StudentStore


class StudentService:
    """Handle student business logic and validation."""

    def __init__(self, store: StudentStore) -> None:
        self.store = store

    def validate_student(self, name: str, mark: float) -> Optional[str]:
        """Check student name and marks. Return an error if invalid."""

        if not isinstance(name, str) or not name.strip():
            return "Valid name is required"

        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            return "Mark must be a number"

        if mark < MIN_MARK or mark > MAX_MARK:
            return f"Mark must be between {MIN_MARK} and {MAX_MARK}"

        return None

    def get_all_students(self) -> List[Student]:
        """Return all students."""
        return self.store.get_all()

    def add_student(self, name: str, mark: float) -> Student:
        """Validate and add a new student."""
        error = self.validate_student(name, mark)

        if error:
            raise ValueError(error)

        return self.store.add(name.strip(), mark)

    def update_student(
        self, student_id: int, name: str, mark: float
    ) -> Optional[Student]:
        """Update an existing student after validation."""
        student = self.store.find_by_id(student_id)

        if student is None:
            return None

        error = self.validate_student(name, mark)

        if error:
            raise ValueError(error)

        student["name"] = name.strip()
        student["mark"] = mark

        return student

    def delete_student(self, student_id: int) -> bool:
        """Delete a student by ID."""
        return self.store.delete(student_id)
