class A:
    def __init__(self):
        print("constructor of class A")
class B(A):
    def __init__(self):
        super().__init__()
        print("constructor of class B")

obja = A()
objb = B()
objb1 = B()
obja1 = A()
# create a class with name person
#create a subclass studentand inherit it from person
#create a subclas teacher and inherit it from person
# creata their constructor with simple msg , then create their objs 
# and show the output