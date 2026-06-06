# Write a program find out whether a file is identical & matches then content of
# another file.

with open("file.txt") as f:
    content1 =  f.read()

with open("poem.txt") as f:
    content2 =  f.read()

if(content1 == content2):
    print("Yes these fils are identical")

else:
    print("No there are not identical")