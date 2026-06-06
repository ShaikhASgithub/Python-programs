# A class method is a method which is bound to the 
# class and the object of the class.OverflowError

# @classmethod decorator is used to create a class method

class Employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e =  Employee()
e. a = 45

e.show()