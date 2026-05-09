def assess_student(student):
    # simple heuristic: average score
    avg = sum(student.answers) / len(student.answers) if student.answers else 0
    if avg >= 8:
        level = "Advanced"
    elif avg >= 5:
        level = "Intermediate"
    else:
        level = "Beginner"
    return {"student_id": student.id, "predicted_level": level}
