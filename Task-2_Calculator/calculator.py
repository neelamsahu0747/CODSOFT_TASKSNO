# Program : Calculator
# Description : A simple calculator that performs arithmetic operations
# such as addition, subtraction, multiplication, division,
# modulus, floor division and exponentiation.

#Define addition function
def add(num1,num2):
    return num1+num2

#Define subtraction function
def subtract(num1,num2):
    return num1-num2

#Define multiplication function
def multiply(num1,num2):
    return num1*num2

#Define division function
def divide(num1,num2):
    return num1/num2
        
#Define modulus function
def mod(num1,num2):
    return num1%num2
    
#Define floor division function
def floor_division(num1,num2):
    return num1//num2
  
# Define Exponentiation function
def exponent(num1,num2):
    return num1**num2
    
print("\n__________________________________________________\n")
print("                SIMPLE CALCULATOR                 ")
print("__________________________________________________\n")

while True:
    # Display the main menu
    print("\n---------MAIN MENU------------")
    print("1. Addition(+)\n2. Subtraction(-)\n3. Multiplication(*)\n4. Division(/)")
    print("5. Modulus(%)\n6. Floor division(//)\n7. Exponentiation(**)\n8. Exit")
    
    try:
        choice=int(input("\nEnter your choice: "))
        if choice ==8:
            break
        if 1<= choice <=7:
            first_number=float(input("\nEnter first number: "))
            second_number=float(input("Enter second number: "))
            match choice:
                case 1:
                    result=add(first_number,second_number)
                    print("Result = ",result)
                case 2:
                    result=subtract(first_number,second_number)
                    print("Result = ",result)
                case 3:
                    result=multiply(first_number,second_number)
                    print("Result = ",result)
                case 4:
                    if second_number != 0:
                        result=divide(first_number,second_number)
                        print("Result = ",result)
                    else:
                        print("\nError! Division by zero is not allowed.")
                case 5:
                    if second_number != 0:
                        result=mod(first_number,second_number)
                        print("Result = ",result)
                    else:
                        print("\nError! Modulus by zero is not allowed.")
                case 6:
                    if second_number != 0:
                        result=floor_division(first_number,second_number)
                        print("Result = ",result)
                    else:
                        print("\nError! Floor division by zero is not allowed.")
                case 7:
                    result=exponent(first_number,second_number)
                    print("Result = ",result)
        else:
            print("\nInvalid choice!")
    except ValueError:
        print("\nInvalid input! Please enter valid numbers. ")
        
print("\n---------Thank you for using Simple Calculator-----------")
print("--------------------Have a great day!---------------------")
            
                    
                    