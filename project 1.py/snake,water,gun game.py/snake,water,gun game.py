'''
snake = 1
water = 0
gun = -1
'''
import random
computer = random.choice([-1,0,1])
youstr = input("enter your choice: ")
youdict = {"s" : 1, "w" : 0, "g" : -1}
reversdict = {1:"snake", 0:"water", -1:"gun"}
you = youdict[youstr]
print(f"you choose {reversdict[you]}\ncomputer choose {reversdict[computer]}")

if(computer == you ):
    print("its a draw!")
else:
    if(computer==1 and you == 0):
        print("you lose!")
    elif(computer==1 and you==-1):
        print("you win!")
    elif(computer==0 and you==1):
        print("you win!")
    elif(computer==0 and you==-1):
        print("you lose!")
    elif(computer==-1 and you==1):
        print("you lose!")
    elif(computer==-1 and you == 0):
        print("you win!")
    else:
        print("something went wrong")

          