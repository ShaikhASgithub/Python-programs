# Write a program to find out whether a given post is talking about "Harry" or not.

post = input("Enter the post : ")

# lower will make the Captial words to lower and will check

if("Harry".lower() in post.lower()):
    print("This is a post talking about Harry")
else:
    print("This post not talking about Harry")