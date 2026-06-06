
# A class is a blueprint for creating aobject
# An object is an instantiation of a class. When class is defined 
# a template is defined. Memory is allocated only after object instantiation
# Objet of a given class invoke the method available to it without revealing the 
# implementation detailed to the user => "ABSTRACTION & ENCAPSULATION"
 
class Employee:
    language = "py"
    salary = 1200000
 
harry = Employee()
harry.name = "Harry" #The is an instance attribute
print(harry.name,harry.salary, harry.language )

# Here name is instance attibute and salary and language are class
# attributes as they directly belong to the class
