f = open("file.txt")

lines =  f.readlines()

print(lines, type(lines))

f.close()


# MODES OF OPENING A FILE

# 1)  r ==> open for reading
# 2)  w ==> open for writing
# 3)  a ==> open for appeneding
# 4)  + ==> open for updating
# 5)  rb ==> will open for read in binary mode
# 6)  rt ==> will open for read in text mode
