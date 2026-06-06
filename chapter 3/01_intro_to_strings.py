
name = "harry"
name = '''Harry'''
name = 'harry'

#string is immutable
# STRING SLICING
# A string in python can be sliced for getting a part of the strings
# cosider the following string
#============================
   
    #  name =  " H      a     r     r      y " => length =5
    #            0      1     2     3      4
    #          (-5)   (-4)  (-3)   (-2)   (-1)

#============================

#syntax sl = name [ind_start:ind_end]

name = "harry"
nameshort = name[0:3] # start from index 0 all the way till 3 (exluding 3)
print(nameshort)
character1 = name[1]
print(character1)
character2 = name[1:3]
print(character2)