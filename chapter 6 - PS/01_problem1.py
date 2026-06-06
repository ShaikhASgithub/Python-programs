# Write a program to find the greatest of four number entered by the user

num1 = int(input("Enter a number 1 : "))
num2 = int(input("Enter a number 2 : "))
num3 = int(input("Enter a number 3 : "))
num4 = int(input("Enter a number 4 : "))

if(num1>num2 and num1>num3 and num1>num4):
    print("Num1 is greastest: ",num1)
elif(num2>num1 and num2>num3 and num2>num4):
    print("Num2 is greastest: ",num2)
elif(num3>num1 and num3>num2 and num3>num4):
    print("Num3 is greastest: ",num3)
elif(num4>num1 and num4>num3 and num4>num3):
    print("Num4 is greastest: ",num4)
elif(num1==num2 and num1==num3 and num1==num4):
    print("all are equal ")
