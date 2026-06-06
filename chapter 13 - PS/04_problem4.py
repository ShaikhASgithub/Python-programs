# Write a program to filter a list of number which are divisible by 5
def divible5(n):
    if(n%5 == 0):
        return True
    return False

a = [1,2,43534,6544,32235,65,645,76,453]

f = list(filter(divible5,a))
print(f)