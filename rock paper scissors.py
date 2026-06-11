rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
response = [rock, paper, scissors]

# User input
print("Hey lets play a game! Rock, Paper, Scissors? OK let's go!")
user = input("Rock, Paper, Scissor's, GO...").lower()

# Computer input
import random
game = random.choice(response)
print(f"I'm gonna go for:\n\n {game}")

# Outcome
if user == "rock" or user == "paper" or user == "scissors":
    if user == "rock":
        if game == rock:
            print("It's a draw!")
        elif game == paper:
            print("You lose, haha silly!")
        elif game == scissors:
            print("You've won! How did you do that? Cheater!")
        else:
            print("I think we've broken the game, maybe we should try again?")

    elif user == "paper":
        if game == paper:
            print("Well thats boring, its a draw")
        elif game == scissors:
            print("Looks like I won this time, good game though!")
        elif game == rock:
            print("oh, you beat me. Nevermind, I always lose...")
        else:
            print("Ooops, looks like the game didn't work this time? Maybe try again.")

    elif user == "scissors":
        if game == scissors:
            print("Oh yay! A draw. Now we both get to be happy")
        elif game == rock:
            print("Womp womp womp, looks like I win. I won, you smell! HA!!!")
        elif game == paper:
            print("Oh well done! Looks like it's your lucky day! :)")
        else:
            print("Fuck, not sure about that, think the game broke! What did you do? Maybe try again?!")
    else:
        print("Ooooh dear, looks like we broke it again! Try again.")
else:
    print("I'm sorry but thats cheating try again! Only Rock, Paper or Scissors this time!")