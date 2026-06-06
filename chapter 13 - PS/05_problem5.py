# Write a program to find the maximum of the 
# number in a list using the reduce function

from functools import reduce

l = [111,2,54,655,22,54,75,76,77]

def greater(a,b):
    if(a>b):
        return a
    return b

print(reduce(greater,l))