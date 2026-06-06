class Employee:
    language = "python"
    salary = 120000

    def __init__(self, name, salary, language): # dunder method which is automatically called (starts with double underscore)
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getinfo(self):
        print(f"The language is {self.language}. The  salary is {self.salary}")

   # sometimes we need a function that does not use the
   # self pararmeter. we can define a static method like this:
    @staticmethod 
    def greet():
        print("Good morning")


harry = Employee("harry", 13000000, "Jacascript")

# harry.name = "javascript"
print(harry.name, harry.salary, harry.language)
# harry.greet()
# harry.getinfo() 