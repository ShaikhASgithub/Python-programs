friends = ["Apple", "Orange", 5, 345.06, False, "Akansh", "Rohan"]
print(friends)

#append
friends.append("harry") # append means adding at the end
print(friends)

#sort()
l1 = [1,34,56,7,7,11]
l1.sort()
print(l1)


#reverse()
l2 = [1,34,56,7,7,11]
l2.sort()
l2.reverse()
print(l2)


#insert() adding at any index
l3 = [1,34,56,7,7,11]
print(l3)
l3.insert(3, 3333) # synatax insert(index , value)
print(l3)


# pop() deleting a value at any index
l4 = [1,34,56,7,7,11]
print(l4)
    # l4.pop() if index not specified then last element get delete
l4.pop(3)
print(l4)

# remove() # remvoing particular item 
l5 = [1,34,56,7,7,11]
print(l5)
l5.remove(56)
print(l5)

