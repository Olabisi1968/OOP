# create a class with name calculator
#initialize two variables a,b on object creation 
# create methods for sum,substraction,division, multiplication
# create a program which will show promp:
#enter a :
#enter b :
#press 1 for addition 
#press 2 for substraction 
#press 3 for multiplication
#press 4 for division
#press  0 for restart
#press other key to exit 

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            return "Division by zero not allowed"
        return self.a / self.b


while True:
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))

    calc = Calculator(a, b)

    print("\nPress 1 for addition")
    print("Press 2 for subtraction")
    print("Press 3 for multiplication")
    print("Press 4 for division")
    print("Press 0 for restart")
    print("Press any other key to exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Result:", calc.add())
    elif choice == "2":
        print("Result:", calc.subtract())
    elif choice == "3":
        print("Result:", calc.multiply())
    elif choice == "4":
        print("Result:", calc.divide())
    elif choice == "0":
        continue
    else:
        print("Exit")
        break

    

   