a = (1, 45, 343, 34343, False, 45,"Rohan", "Shivam")
print(a)

# count ()
no = a.count(45)
print(no)


# index ()
i = a.index(45) # it wont search  further if i encounter at first
print(i)

#concatenated
tuple1 = (1,2,3)
tuple2 = (4,5,6)
concatinated = tuple1+tuple2
print(concatinated)

#repeated 
my_tuple = (1,2,3)
repeated = my_tuple * 3
print(repeated)

#in --> to check if an item exist in the tuple or not
my_tuple = (1,2,3)
print(2 in my_tuple)
print(4 in my_tuple)

#unpacking 
my_tuple = (1,2,3)
a,b,c = my_tuple
print(a,b,c)