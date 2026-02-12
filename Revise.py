# create getinfo method  that will showo student record like name: '' and age :"'


class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"name: {self.name} and age: {self.age}")

n = input("Enter name")
age =int(input("enter age"))
s1 =Student(n,age)
# s2 =Student('John',20)
s1.display_info()
# s2.display_info()
    
    



        