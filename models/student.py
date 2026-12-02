
from typing import TypedDict


class Student(TypedDict):
    """Represent a student record."""

    id: int
    name: str
    mark: float
