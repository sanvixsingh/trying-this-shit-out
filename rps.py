import random
from termcolor import colored
import time
# colors: red, green, yellow, blue, magenta, cyan, white
# attrs : bold, dark, underline, reverse


def rgb(r, g, b, *args):
    text = " ".join(map(str, args))
    return f"\033[38;2;{r};{g};{b}m{text}\033[0m"


comp_input = ["rock", "paper", "scissors"]
print(rgb(255, 192, 203, "---------------Rock, Paper, Scissors------------------\n"))

print(rgb(230, 230, 250, "Rules: \n\nfor Rock, type 'r'; for Paper, type 'p' and for Scissors, type 's'.\nto exit the game, type 'stop'.\n\n"))


comp_score = []
user_score = []

while True:
    time.sleep(0.5)
    users = input(rgb(176, 224, 230, "Enter your input:"))
    comp = random.choice(comp_input)
    if users == 'r' and comp == 'rock':
        time.sleep(1)

        print(rgb(230, 230, 250, "your input: rocks"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "same input.try again.\n\n"))

        continue
    elif users == 'p' and comp == 'paper':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: paper"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "same input.try again.\n\n"))
        # time.sleep(0.5)
        continue
    elif users == 's' and comp == 'scissors':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: scissors"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "same input.try again.\n\n"))
        # time.sleep(0.5)
        continue

    elif users == 'r' and comp == 'paper':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: rock"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "paper covers rock. you lost!\n"))
        comp_score.append(1)
        # time.sleep(0.5)

    elif users == 'p' and comp == 'rocks':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: paper"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "paper covers rock. you won!\n"))
        user_score.append(1)
        # time.sleep(0.5)

    elif users == 'r' and comp == 'scissors':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: rock"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "rock breaks scissors. you won!\n"))
        user_score.append(1)
        # time.sleep(0.5)

    elif users == 's' and comp == 'rocks':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: scissors"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "rock breaks scissors. you lost!\n"))
        comp_score.append(1)
        # time.sleep(0.5)

    elif users == 'p' and comp == 'scissors':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: paper"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "scissors cuts paper. you lost!\n"))
        comp_score.append(1)
        # time.sleep(0.5)

    elif users == 's' and comp == 'paper':
        time.sleep(1)
        print(rgb(230, 230, 250, "your input: scissors"))
        print(rgb(230, 230, 250, "computer's input:", comp, "\n"))
        print(rgb(240, 255, 240, "scissors cuts paper. you won!\n"))
        user_score.append(1)
        # time.sleep(0.5)

    elif users == 'stop':
        time.sleep(1)
        print(rgb(230, 230, 250, "fun playing with you! Bye!!!!\n\n"))
        # time.sleep(0.5)
        break
print(rgb(230, 230, 250, "Computer's score:", len(comp_score)))
print(rgb(230, 230, 250, "User's score:", len(user_score)))
print("\n\n")
if len(user_score) > len(comp_score):
    print(rgb(255, 179, 71, "You won!!!!!!"))
elif len(user_score) == len(comp_score):
    print(rgb(255, 179, 71, "Tie -_-"))
else:
    print(rgb(255, 179, 71, "You lost :("))
