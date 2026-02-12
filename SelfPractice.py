class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}")

    def result(self):
        if self.marks >= 40:
            print(f"{self.name}, you are PASS")
            return "pass"
        else:
            print(f"{self.name}, you are FAIL")
            return "fail"


students = []

while True:
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    marks = int(input("Enter marks: "))

    s = Student(name, age, marks)
    students.append(s)

    flag = input("Press 0 to exit ")
    if flag == "0":
        break


# Counters
total_students = len(students)
pass_count = 0
fail_count = 0

print("\nStudent Details and Results:\n")

for s in students:
    s.display_info()
    res = s.result()
    if res == "pass":
        pass_count += 1
    else:
        fail_count += 1

print("\nSummary:")
print(f"Total students: {total_students}")
print(f"Pass students: {pass_count}")

print(f"Fail students: {fail_count}")
