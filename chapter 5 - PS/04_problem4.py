# what will be the length of the following
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?

s = set()
s.add(20)
s.add(20.0)
s.add('20')

print(len(s))

# The answer will be 2 instead of 2 because 
# 2 == 2.0 becomes True in python
# both values are equal no dataype is ignored