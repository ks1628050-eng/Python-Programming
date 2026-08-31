import random


def game():
    print("you are playing a game...")
    score = random.randint(1,62)

    # fetch the highscore

    with open("file.i/o practice/highscore.txt") as f:
        highscore = f.read()

        if (highscore!=""):
             highscore = int(highscore)
        else:
           highscore = 0
    
        print(f"your score {score}")
        if (score>highscore):
           #write this highscore to file

           with open("file.i/o practice/highscore.txt","w") as f:
               f.write(str(score))
    
        return score
    
game()
       

