# A spam comment is defined as a text containing the following keywords:
# "Make a lot of money" , "buy now", "subscribe this", "click this", "write a program",to detect these spams

p1 = "Make a lot of money" 
p2 = "buy now" 
p3 = "subscribe this"
p4 = "click this"
p5 = "write a program"

message = input("Enter your comment: ")

if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message) or (p5 in message)):
    print("Comment is a scam")
else:
    print("comment is not a spam")