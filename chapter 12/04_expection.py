try:
    a = int(input("hey number:"))
    print(a)

except ValueError as v:
    print("heey")
    print(v)

except Exception as e:
    print(e)

print("Thank You")
