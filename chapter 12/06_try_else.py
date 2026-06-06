# SOMETIMES WE WANT TI RUN A IECE OF CODE WHEN TRY WAS SUCCESSFUL
try:
    a = int(input("hey number:"))
    print(a)

except Exception as e:
    print(e)

else:
    print("i am inside else")
