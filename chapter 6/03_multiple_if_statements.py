# Multiple If Satement

age = int(input("Enter your age:  "))

#if statement no: 1
if(age%2 == 0):  
    print("age is even")
#End if statement no: 1

#if statement no: 2
if(age>=18):
    print("adult")
elif(age<0):
    print("not an valid age")
else:
    print("Not and adult")
#End if statement no: 2 

print("End of program")

