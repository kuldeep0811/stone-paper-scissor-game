import random

print("Welcome to Stone Paper Scissor Game!")

options = ["stone", "paper", "scissor"]

while True:
    user = input("Enter your choice (stone/paper/scissor): ").lower()
    
    if user not in options:
        print("Invalid choice! Try again.\n")
        continue
    
    computer = random.choice(options)
    print(f"Computer chooses: {computer}")

    if user == computer:
        print("Result: It's a Tie!")
    
    elif (user == "stone" and computer == "scissor") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissor" and computer == "paper"):
        print("Result: You Win! 🎉")
    else:
        print("Result: You Lose 😢")

    # ask to play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
