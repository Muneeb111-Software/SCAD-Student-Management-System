
import unittest
from services.grade_service import calculate_grade


class TestGradeCalculation(unittest.TestCase):

    # Test normal values
    def test_normal_grades(self):
        sself.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(75), "B")
        self.assertEqual(calculate_grade(65), "C")
        self.assertEqual(calculate_grade(55), "D")
        self.assertEqual(calculate_grade(30), "F")

    # Test boundary values
    def test_boundary_values(self):
        self.assertEqual(calculate_grade(90), "B")
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(0), "F")

    # Test invalid values
    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)

        with self.assertRaises(ValueError):
            calculate_grade(101)

        with self.assertRaises(ValueError):
            calculate_grade("abc")

        with self.assertRaises(ValueError):
            calculate_grade(True)


if __name__ == "__main__":
    unittest.main()
