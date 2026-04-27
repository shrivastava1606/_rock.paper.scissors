from user import user_choice
from computer_choice import get_computer_choice

choices = ["rock", "paper", "scissors"]

def menu():
    print("\n--- MENU ---")
    print("1. Play Game")
    print("2. Quit")

def play_game():
    user = get_user_choice(choices)

    if user is None:
        return

    computer_choice = get_computer_choice(choices)
    print("Computer:", computer_choice)

    if user == computer_choice:
        print("Result: Tie")
    elif (user == "rock" and computer_choice == "scissors") or \
         (user == "paper" and computer_choice == "rock") or \
         (user == "scissors" and computer_choice == "paper"):
        print("YOU WIN")
    else:
        print("COMPUTER WINS")


while True:
    menu()
    choice = input("Enter your choice: ").lower()

    if choice == "1":
        play_game()
    elif choice == "2":
        print("Exiting game...")
        break
    else:
        print("Invalid choice")