class Student:
    def __init__(self, student_id: str, name: str, age: int, gender: str, email: str, course: str, gpa: float = 0.0, attendance: float = 100.0, marks: dict = None):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.email = email
        self.course = course
        self.gpa = gpa
        self.attendance = attendance
        self.marks = marks if marks is not None else {}

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "email": self.email,
            "course": self.course,
            "gpa": self.gpa,
            "attendance": self.attendance,
            "marks": self.marks
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Student':
        return cls(
            student_id=data.get("student_id"),
            name=data.get("name"),
            age=data.get("age"),
            gender=data.get("gender"),
            email=data.get("email"),
            course=data.get("course"),
            gpa=data.get("gpa", 0.0),
            attendance=data.get("attendance", 100.0),
            marks=data.get("marks", {})
        )