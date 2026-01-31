# libraries and global variables
import random

choices = ("R", "P", "S") #We use tople for this bcs tople is not changeable and we don't want to change this variable
user1 = "Player 1"
user2 = "Player 2"
user1_choice = None
user2_choice = None

# Check choices function
def check_choices(user1_choice, user2_choice):
    '''
    This function is gonna check the choices.
    
    :param user1_choice: There should be 1 real player for this game and this is his choice
    :param user2_choice: If there be a second player this is his choice
    :param computer_choice: If the game doesn't have second player then 
    computer is gonna play beside him and this is computer choice
    '''
    winner = None

    if user1_choice == user2_choice:
        winner = None
        print(f"DRAW")
    elif user1_choice == "R" and user2_choice == "S":
        winner = user1
        print(f"{winner} has won the game")
    elif user1_choice == "P" and user2_choice == "R":
        winner = user1
        print(f"{winner} has won the game")
    elif user1_choice == "S" and user2_choice == "P":
        winner = user1
        print(f"{winner} has won the game")

    else:
        winner = user2
        print(f"{winner} has won the game")

# Game Start
user1 = input("Player 1, Please enter your name: ")
scndplyr = input("Do you want to play with your friend? (Y/N)")
user2 = None
if scndplyr == "Y":
    user2 = input("Player 2, Please enter your name: ")
else:
    user2 = "Computer"

while True:
    
    user1_choice = input(f"{user1}, Please choose your move\nR for Rock\nP for Paper\nS for scissor\n")
    if scndplyr == "Y":
        user2_choice = input(f"{user2}, Please choose your move\nR for Rock\nP for Paper\nS for scissor\n")
    else:
        user2_choice = random.choice(choices)
    
    entry = None

    check_choices(user1_choice, user2_choice)

    if user1_choice == "R":
        user1_choice = "✊"
    elif user1_choice == "S":
        user1_choice = "✌️"
    elif user1_choice == "P":
        user1_choice = "✋"
    if user2_choice == "R":
        user2_choice = "✊"
    elif user2_choice == "S":
        user2_choice = "✌️"
    elif user2_choice == "P":
        user2_choice = "✋"

    print(f"{user1} choice was {user1_choice}\n{user2} choice was {user2_choice}")

    entry = input("Do you want to play one more game? (Y/N)")

    if entry == "Y":
        print("Let's play one more game")
        continue
    else:
        print("See you later!")
        break
    


# Future Changes:
#   Emojies should be better
#   Users shouldn't see their choices