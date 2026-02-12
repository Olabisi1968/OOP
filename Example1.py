# Create a Student class with attributes name, age, and student_id. 
# Add a method study(subject) that prints a message. 
# Create three instances of the class.

class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    def study(self, subject):
        print(f"{self.name} is studying {subject}.")


# Creating three instances of the Student class
student1 = Student("Ola", 20, "S001")
student2 = Student("Tolu", 22, "S002")
student3 = Student("Kate", 19, "S003")

# Example method calls
student1.study("Math")
student2.study("Physics")
student3.study("Computer Science")
