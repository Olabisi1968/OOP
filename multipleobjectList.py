class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"name: {self.name} and age: {self.age}")
students=[]
while True:

    n = input("Enter name")
    age =int(input("enter age"))
    s1 =Student(n,age)
    students.append(s1)
    flag = input("press 0 for exit")
    if(flag=="0"):
        break# s2 =Student('John',20)

for s in students:
    s.display_info()
    
# s2.display_info()
#  take one more attribute marks 
# also take input for this 

# create a method which will show  msg like "john" youa are "pass/"fail

#count no of students
#no of pass students
#no of fail students