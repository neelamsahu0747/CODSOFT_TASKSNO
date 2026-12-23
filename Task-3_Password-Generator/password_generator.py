# Program : Password generator
# Description : Generates random passwords based on
# user-selected length and complexity.

import string
import secrets

# Define the easy password function
def easy():
    characters = string.ascii_lowercase
    return characters 

# Define the medium password functions
def medium():
    characters = string.ascii_letters+string.digits
    return characters

# Define the strong password function
def strong():
    characters = string.ascii_letters + string.digits + string.punctuation
    return characters

#Display the main menu
print("\n_____________________________________________________\n")
print("                 PASSWORD GENERATOR                   ")
print("_____________________________________________________\n")
while True:
    password =""
    print("\n----------MAIN MENU-----------")
    print("1. Easy\n2. Medium\n3. Strong\n4. Exit")
    try:
        choice=int(input("Enter your choice: "))
        if choice == 4:
            break
        if 1<= choice <=3:
            length=int(input("Enter password length: "))
            if length <=0:
                print("Password length must be greater than zero!")
                continue
            if choice == 2 and length < 3 or choice == 3 and length < 4:
                print("Password length is too short for selected complexity!")
                continue
            match choice:
                case 1:
                    character = easy()
                case 2:
                    character = medium()
                case 3:
                    character = strong()
            for i in range (length):
                password += secrets.choice(character)
            print("\nGenerated Password:",password)
        else:
            print("Please select a valid choice!")
    except ValueError:
        print("Error! Invalid input.")
print("\n-----------Thank you for using Password Generator.------------")
print("----------------------Have a nice day!------------------------")



