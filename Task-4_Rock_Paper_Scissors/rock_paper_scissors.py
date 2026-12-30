# Program : Rock-Paper-Scissors
# Description : A simple Rock-Paper-Scissors game against the computer.

import random

# Define the play function
def play():
    # Computer choice
    computer = ["Rock","Paper","Scissors"]
    computer_choice = random.choice(computer)

    # User choice
    print("1. Rock\n2. Paper\n3. Scissors")
    try:
        choice=int(input("Enter your choice: "))
        if 1<= choice <=3:
            user_choice = computer[choice-1]
            print("Your choice : ",user_choice)
            print("Computer choice : ",computer_choice)
            if user_choice==computer_choice:
                print("\nIt's a tie! Play again.")
            elif (user_choice == "Rock" and computer_choice=="Scissors") or (user_choice == "Paper" and computer_choice=="Rock") or(user_choice=="Scissors" and computer_choice=="Paper"):
                print("\nCongratulations! You won.")
            else:
                print("\nYou lose. Better luck next time!")
        else:
            print("\nError: Please select a choice between 1 and 3.")
    except ValueError:
        print("\nError : Please enter a valid number.")

while True:
    print("\n_____________________________________________________\n")
    print("               ROCK-PAPER-SCISSORS                    ")
    print("______________________________________________________\n")

    #f Call the play function
    play()
    # Ask to play again
    again = input("Do you want to play again (yes/no):").lower()
    while again not in ["yes","no"]:
        print("\nPlease select a valid choice!")
        again = input("Do you want to play again (yes/no):").lower()
    if again=="yes":
        continue
    elif again== "no":
        print("\n----------------Thank you for playing.----------------")
        print("-------------------Have a nice day!--------------------")
        break
            
   