marks = {
    "Harry": 100, # Key : value
    "Shubam": 56,
    "rohan" : 23,
       0: "Harry"
}

d = {} # empty disctionary

# items() returns a list of (keys, vvalue) tuples.
print(marks.items())
print()

# keys()  Returns a list containing dictionarys keys.
print(marks.keys())
print()
print(marks.values())
print()

# update({"friends:"}) Uodates the dictionary wih supplied key-value paris
marks.update({"Harry": 99, "Renuka": 100})
print(marks)

#get("name") returns the value of the specified keys( and value us returned)
print(marks.get("Harry")) 

 
# this is differnt  to see what is the difference
print(marks["Harry"])