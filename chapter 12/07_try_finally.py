# IT works and works everytime 
# Good to use inside function 
# when specific code wants to be executed
def main():
    try:
        a = int(input("hey number:"))
        print(a)
        return

    except Exception as e:
        print(e)
        return

    finally:
         print("i am inside of fianlly")

main()
