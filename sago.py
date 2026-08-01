import random
chances = 5
while chances>0:
    you = input("enter your choice 'r','p','s':")
    computer = random.choice(['r','p','s'])
    print(f"your choose is {you}and computer choose is {computer}")
    if(you !='r'and you !='p' and you !='s'):
        print("invalid input")
    if(you ==computer):
        print("its a tie")
    elif(you =='r' and computer =='s' or you =='s'and computer =='p' or you =='p' and computer =='r'):
        print(" CONGRATULATIONS YOU WIN")
    else:
        print("computer wins")
    chances = chances-1
    print(f"you have{chances}chances left")

