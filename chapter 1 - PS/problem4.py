# Write a python program to print the contents
# of a directory using the os module. Search online
# for the function which does that.


import os

# Specify the directory (use '.' for the current directory)
directory = '/xampp'

# List all files and folders
contents = os.listdir(directory)

# Print the contents
print("Contents of the directory:", directory)
for item in contents:
    print(item)
