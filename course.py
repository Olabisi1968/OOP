
class Person:
    def __init__(self,name,age):
        self._name = name # proctected attribute
        self._age = age
    def get_info(self):
        return f"{self._name}, age  {self._age} yrs"
class Student(Person):
    def __init__(self, name, age,student_id):
        super().__init__(name, age)
        self.student_id = student_id
    def get_info(self):
        return f" student : {super().get_info()} ,ID : {self.student_id}"
    
class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject
    def get_info(self):
        return f"Teacher : {super().get_info()} ,Course : {self.subject}"
class Course:
    course_count=0 #class variable
    def __init__(self,coursename):
        self.coursename = coursename
        self._students = []
        self._teachers = []
        Course.course_count += 1
    def add_student(self,student):
        self._students.append(student)
    def add_Teacher(self,teacher):
        self._teachers.append(teacher)
    def  get_all(self):
        return {
            "students":[s.get_info() for s in self._students],
            "teachers":[t.get_info() for t in self._teachers]
        }    
    @classmethod
    def total_courses(cls):
        return cls.course_count
    @staticmethod
    def course_rules():
        return " attendence should be greater than 90%"
    
    
courseda = Course("Data Analysist")
courseProgramming = Course("Programming")
s1 = Student('student1',15,'st101')
s2= Student('student2',18,'st102')
t1 = Teacher("Teacher1",34,'IT')
courseProgramming.add_student(s1)
courseProgramming.add_student(s2)
courseProgramming.add_Teacher(t1)
print(courseProgramming.get_all())
print("Total no of courses ",Course.total_courses())
print("Rule ::::",Course.course_rules()) 
 