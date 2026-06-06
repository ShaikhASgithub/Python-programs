from functools import reduce

# Map applies a function to all the items in an input_list.
l = [1, 2, 3, 4, 5]

square = lambda x: x*x

sqList =  map(square,l)
print(list(sqList))

# Filter
# Filter creates an iterator from elements of an iterable for which a function returns True.
def even(n):
    if(n%2==0):
        return True
    return False
onlyEven= filter(even,l)
print(list(onlyEven))


#Reduce Example
def sum(a,b):
    return a+b

mul = lambda x,y:x*y

print(reduce(sum,l))
print(reduce(mul,l))
