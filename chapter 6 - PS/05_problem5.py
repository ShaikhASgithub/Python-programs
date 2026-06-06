# Write a program which finds out wheather a given name is present in a list or not

list = ["Harry", "Rohan", "Shubham", "Divya"]

name = input("Enter your name: ")

if( name in list ):
    print("Name is present")
else:
    print("Name is not present")