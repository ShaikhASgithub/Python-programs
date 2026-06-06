# Operators in python cab be overloaded using dunder methods.

# These merhods are called when a given operator is used on the objects.

# Operaators in python can be overloaded using the following methods
# 1) p1 + p2 " p1.__add__(p2)"
# 2) p1 - p2 " p1.__sub__(p2)"
# 3) p1 * p2 " p1.__mul__(p2)"
# 4) p1 / p2 " p1.__truediv__(p2)"
# 5) p1 / p2 " p1.__floordiv__(p2)"


class Number:
   def __init__(self, n):
      self.n = n

   def __add__(self, num):
       return self.n + num.n

n = Number(1)
m = Number(2)

print(n + m)


# __str__() used to set what gets displayed upon
#             calling str(obj)

# __len__() used to set what fets displyed upon 
#             calling .__len__() or len(obj)