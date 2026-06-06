# Repeat program 4 for a list of such 
# Words to be censored. 

words = ["Donkey", "Guy"]

with open("file.txt", "r") as f:
    content = f.read()

for word in words: 
    content = content.replace(word, "#" * len(word))

with open("file.txt", "w") as f:
     f.write(content)