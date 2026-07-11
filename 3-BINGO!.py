# global variables and imports

from random import randint

MAX_NUMBER = 20
MIN_NUMBER = 1


# Start
def start():
    print("Welcome to BINGO!")
    player_name = input("Please enter your name: ")
    print(
        f"Hi {player_name}\nPlease choose a number between {MIN_NUMBER} - {MAX_NUMBER}"
    )


# get random number
def random_num():
    return randint(MIN_NUMBER, MAX_NUMBER)


# get user number
def user_num():
    try:
        guess_num = int(input("Please enter your guess: "))
    except ValueError:
        print("Please enter a valid number")
        return None
    else:
        return guess_num


# check
def check_num(user_num, random_num):
    return user_num == random_num


# main
def main():
    guesses_count = 0
    rand_int = random_num()
    start()
    while True:
        user_int = user_num()
        if user_int == None:
            continue
        if check_num(user_int, rand_int):
            print("Your guess was right\nGG!")
            guesses_count += 1
            break
        else:
            print("Wrong!")
            guesses_count += 1

    print(f"You have guessed the correct number in {guesses_count} guesses.")


# RUN
if __name__ == "__main__":
    main()


# Make the program better:
#   add different difficulty to the game: Easy, Normal, Hard
#   make a record list (with json) --> Player 1 = 1 guess , player 2 = 2 guess , ...
