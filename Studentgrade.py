

class StudentGrades:
    def __init__(self, grades_dict):
        self.grades_dict = grades_dict

    def __iter__(self):
        for student, grades in self.grades_dict.items():
            average = sum(grades) / len(grades) if grades else 0
            status = "Pass" if average >= 70 else "Fail"
            yield student, average, status


# --- Example usage ---
students = {
    "Alice": [85, 90, 78],
    "Bob": [60, 65, 58],
    "Charlie": [70, 72, 68]
}

for name, avg, status in StudentGrades(students):
    print(name, avg, status)
