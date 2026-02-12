# A->m
# B(A)-> override m , call cuper
# c(A) -> override m , call cuper
# D(B,C)->override m , call cuper
class A:
    def m(self):
        return "A"
class B(A):
    def m(self):
        return "B==>" + super().m()

class C(A):
    def m(self):
        return "C==>"+super().m()
class D(B,C):
    def m(self):
        return "D==>"+super().m()

objD = D()
print(objD.m())
print(D.__mro__)