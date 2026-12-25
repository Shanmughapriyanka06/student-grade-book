import unittest
from gradebook import Student, Course, get_grade

class TestGradeBook(unittest.TestCase):
    def test_average(self):
        s = Student("Priya", "01")
        s.add_marks("Python", 90)
        s.add_marks("Maths", 80)
        self.assertEqual(s.calculate_average(), 85)

    def test_grade_A(self):
        self.assertEqual(get_grade(95), "A")

    def test_grade_B(self):
        self.assertEqual(get_grade(85), "B")

    def test_grade_F(self):
        self.assertEqual(get_grade(40), "F")

    def test_add_marks(self):
        s = Student("Test", "02")
        s.add_marks("Python", 100)
        self.assertEqual(s.marks["Python"], 100)

    def test_course_add_student(self):
        c = Course("Python")
        c.add_student(Student("Priya", "01"))
        self.assertEqual(len(c.students), 1)

    def test_empty_average(self):
        s = Student("Empty", "03")
        self.assertEqual(s.calculate_average(), 0)

if __name__ == "__main__":
    unittest.main()
