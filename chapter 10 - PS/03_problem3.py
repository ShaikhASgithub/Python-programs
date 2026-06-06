#  Create a class with attribute a; create an object
# fromo it and set 'a' directly using object.a=0 Does this 
# change the class attribute

class Demo:
    a = 4

o = Demo() 
print(o.a)
o.a = 0
print(o.a)