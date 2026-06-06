
class Employee:
    company = "ITC"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.salary}")
    
# class Programmer:
#     company = "ITC Infotech"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.language} language")

class Programmer(Employee):
    company = "ITC infotech"
    def showLanguage(self):
            print(f"The name is {self.name} and he is good with {self.language} language")


a =  Employee()
b = Programmer()

print(a.company, b.company)

# TYPE OF INHERITANCE
# 1) Single Inheritance
# 2) Multiple Inheritance
# 3) Multilevel Inheritance