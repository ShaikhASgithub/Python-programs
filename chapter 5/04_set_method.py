
s = {1,5,32,54,5,5,5,"Harry"}

# Properties of sets
# unordered
# unidexed
# There is no way to change items in sets
# sets cannot contian duplicate values.

print(s,type(s))

# add --> adding element
s.add(566)
print(s, type(s))


# Operations on set

# len()
print(len(s))

# remove()
s.remove(1)
print(s,type(s))

#pop() --> not good because removing random element


# clear() --> making set empty