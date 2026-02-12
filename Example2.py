# Create a Course class with attributes course_name and a list of students. 
# Add a method add_student(student_object) that adds a student instance to the list. 
# Create a Student object and a Course object 
# and demonstrate the interaction

class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []  # list to store Student objects

    def add_student(self, student_object):
        self.students.append(student_object)
        print(f"{student_object.name} has been added to {self.course_name}.")


# Create a Student object
student1 = Student("Tolu", 19, "101")

# Create a Course object
course1 = Course("IT")

# Demonstrate interaction
course1.add_student(student1)

# Optional: show enrolled students
print("Enrolled students:")
for student in course1.students:
    print(f"- {student.name} (ID: {student.student_id})")
