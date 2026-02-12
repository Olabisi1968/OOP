# createa a class sutdent which will take name and age in constructor
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @classmethod
    def from_string(cls,data_str):
        name,age = data_str.split(",")
        return cls(name,int(age))
    @staticmethod
    def is_valid_age(age):
        return isinstance(age,int) and age>0
    
s1 =Student("john",20)
s2 = Student.from_string("Ron,18")
print(Student.is_valid_age(18))
print(Student.is_valid_age("2"))