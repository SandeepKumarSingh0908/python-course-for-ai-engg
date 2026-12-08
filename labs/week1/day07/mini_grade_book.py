students = [
    {"name": "Alice", "scores": [85, 92, 78, 90, 88]},
    {"name": "Bob", "scores": [72, 68, 74, 71]},
    {"name": "Charlie", "scores": [95, 98, 92, 97, 100, 94]},
    {"name": "Diana", "scores": []},
    {"name": "Eve", "scores": [55, 62, 58]},
]

def calculate_avg(scores):
    if not scores:
        return 0.0
    else:
        return sum(scores)/len(scores)
    
def get_grade(avg_score):
    if avg_score >= 90:
        return "A"
    elif avg_score >= 80:
        return "B"
    elif avg_score >= 70:
        return "C"
    elif avg_score >= 60:
        return "D"
    elif avg_score < 60:
        return "E"
    
def get_status(grade):
    if grade in ["A","B","C","D"]:
        return "Pass"
    else:
        return "Fail"
    

for student in students:
    avg_score = calculate_avg(student.get("scores"))
    grade = get_grade(avg_score)
    status = get_status(grade)
    print(f"Name: {student.get("name")}, Avg: {avg_score}, Grade: {grade}, Status: {status}")