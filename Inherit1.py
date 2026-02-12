class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def get_info(self):
        return f"(self.name) is (self.age) yrs old"
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    f get_student(self):
    print(f"id of student is {self.student_id}")
        
p1 = Person('Aman',25)
stu1 = Student('sam',21,'st101')
print(p1.get_info())
    
print(stu1.get_info())
stu1.get_student()