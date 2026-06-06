# The fame() function in a progrma lets a user play a game and 
# returns the score as an integer. You need to read file "Hi-socre.txt"
# which is either blank or contains the previous Hi-score . You need to write 
# a program to udate the Hi-score wherever the game() function braks the Hi-score
import random

def game():
    print("You are playing the game")
    score = random.randint(1,62)
    #fetch the hiscore
    with open("hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore !=""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    print(f"Your score: {score}")
    if(score>hiscore):
        # write the hiscore to the file
        with open("hiscore.txt","w") as f:
            f.write(str(score))

    return  score

game()
