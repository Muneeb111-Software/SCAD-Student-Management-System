
def calculate_grade(mark: float) -> str:
    """
    Calculate the grade based on student marks.

    A: 80-100
    B: 70-79
    C: 60-69
    D: 50-59
    F: Below 50
    """

    if not isinstance(mark, (int, float)) or isinstance(mark, bool):
        raise ValueError("Mark must be a number")

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"
