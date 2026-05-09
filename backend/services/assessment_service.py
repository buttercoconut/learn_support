from ..models.student import Student

# Simple diagnostic algorithm: map grade to level

def assess_student(student: Student) -> dict:
    # Dummy logic: if grade > 3 -> Advanced else Beginner
    level = "Advanced" if student.grade > 3 else "Beginner"
    return {"student_id": student.id, "predicted_level": level}
