
class Employee:
    a = 1

class Programmer(Employee):
    b = 2

class Manager(Programmer):
    c = 3

o = Employee()
print(o.a)

o = Programmer()
print(o.a)
print(o.b)

o = Manager()
print(o.a)
print(o.b)
print(o.c)