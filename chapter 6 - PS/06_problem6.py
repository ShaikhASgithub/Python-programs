# write a program to claculate the grade of a student from 
# is marks from the following scheme:
# 90-100 => Ex
# 80-90 => A
# 70-80 => B
# 60-70 => C
# 50-60 => D 
# <50   => F 

marks = int(input("Enter marks: "))

if(marks>=90 and marks<=100):
    grade = "Ex"
elif(marks<90 and marks>=80):
    grade = "A"
elif(marks<80 and marks>=70):
    grade = "B"
elif(marks<70 and marks>=60):
    grade = "C"
elif(marks<60 and marks>=50):
    grade = "D"
elif(marks<50):
    grade = "F"

print("Grade = " ,grade)