import random
choices = ["rock", "paper", "scissors"]
user = input("Enter your choice (stone/paper/scissors): ").strip().lower()
computer = random.choice(choices)
print("Computer chose:", computer)
if user == computer:
    print("It's a tie!")
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("You win!")
elif user in choices:
    print("Computer wins!")
else:
    print("Invalid input! Please choose stone, paper, or scissors.")