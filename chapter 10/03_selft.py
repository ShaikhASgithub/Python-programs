class Employee:
    language = "python"
    salary = 120000

    def getinfo(self):
        print(f"The language is {self.language}. The  salary is {self.salary}")

   # sometimes we need a function that does not use the
   # self pararmeter. we can define a static method like this:
    @staticmethod 
    def greet():
        print("Good morning")


harry = Employee()

harry.language = "javascript"

harry.greet()
harry.getinfo() 