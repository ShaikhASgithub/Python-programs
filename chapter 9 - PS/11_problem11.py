# Write a python program to rename a file
# to file to "renamed_by_python.txt"

with open("old.txt", "r") as f:
    content =  f.read()

with open("rename_by_python.txt", "w") as f:
    f.write(content)