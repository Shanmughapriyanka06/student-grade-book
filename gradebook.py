import json

def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = {}

    def add_marks(self, subject, mark):
        self.marks[subject] = mark

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def get_grade(self):
        return get_grade(self.calculate_average())

    def to_dict(self):
        return {"name": self.name, "roll_no": self.roll_no, "marks": self.marks}

    @staticmethod
    def from_dict(data):
        s = Student(data["name"], data["roll_no"])
        s.marks = data["marks"]
        return s

class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def save_to_json(self, filename="data.json"):
        data = {"course": self.course_name, "students": [s.to_dict() for s in self.students]}
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Saved to {filename}")

    def load_from_json(self, filename="data.json"):
        with open(filename, "r") as f:
            data = json.load(f)
        self.course_name = data["course"]
        self.students = [Student.from_dict(s) for s in data["students"]]
