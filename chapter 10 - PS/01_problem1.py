
# create a class "Programmer" for storing information of few programmer
# working at microsoft
class Programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("Harry",120000,245041)
print(p.name,p.salary,p.pin,p.company)
r = Programmer("Rohan",120000,245041)
print(r.name,r.salary,r.pin,r.company)