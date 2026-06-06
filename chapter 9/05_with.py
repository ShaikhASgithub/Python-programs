f =  open("file.txt")

print(f.read())
f.close()

# THe same can be written using with statement like this:

with open("file.text") as f:
    print(f.read())

# You dont have to explicityly close the file