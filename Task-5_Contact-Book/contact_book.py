# Program : Contact Book
# Description : A simple contact management system to store and manage contacts.

class ContactBook:
    def __init__(self):
        self.contact_details=[]

    # Method to add contact
    def add_contact(self):
        contact_name=input("Enter contact name: ")
    # Phone number validation
        while True:
            contact_number=input("Enter contact number: ")
            if contact_number.isdigit() and len(contact_number)==10:
                break
            else:
                print("Invalid number! Enter a 10-digit number.")

        # Email validation
        while True:
            email_contact=input("Enter email: ")
            if "@" in email_contact and "." in email_contact and " " not in email_contact:
                break
            else:
                print("Invalid email! Please enter a valid email.")
        address=input("Enter residencial address of the contact: ")
        contact={"contact_name" : contact_name, "contact_number":contact_number,"address":address,"email_contact":email_contact}
        self.contact_details.append(contact)
        print("Contact added successfully.")

    # Method to view contact
    def view_contact(self):
        if self.contact_details:
            print("\n-----------YOUR CONTACTS-----------")
            for i,item in enumerate(self.contact_details,start=1):
                print(f"{i}. Name : ",item["contact_name"])
                print("   Contact number : ",item["contact_number"])
                print("   Email : ",item["email_contact"])
                print("   Address : ",item["address"])
                print("-----------------------------------\n")
        else:
            print("\nNo Contact available.")

    # Method to update contact
    def update_contact(self):
        if self.contact_details:
            self.view_contact()
            try:
                by_name=input("\nEnter contact name: ")
                found=False
                for i,item in enumerate(self.contact_details):
                    if by_name == item["contact_name"]:
                        print("1. Contact name\n2. Contact number\n3. Email\n4. Address ")
                        update_choice=int(input("Which field do you want to update? "))
                        if update_choice == 1:
                            new_name=input("Enter new contact name: ")
                            item["contact_name"]=new_name
                        elif update_choice == 2:
                            # Phone number validation
                            while True:
                                new_number=input("Enter new contact number: ")
                                if new_number.isdigit() and len(new_number)==10:
                                    item["contact_number"]=new_number
                                    break
                                else:
                                    print("Invalid number! Enter a 10-digit number.")
                        elif update_choice == 3:
                            # Email validation
                            while True:
                                new_email=input("Enter new email: ")
                                if "@" in new_email and "." in new_email and " " not in new_email:
                                    item["email_contact"]=new_email
                                    break
                                else:
                                    print("Invalid email! Please enter a valid email.")
                        elif update_choice == 4:
                            new_address=input("Enter new address: ")
                            item["address"]=new_address
                        else:
                            print("\n\nPlease select a valid field to update.")
                            break
                        print("Contact updated successfully.")
                        found = True
                        break
                if not found:
                        print("\nContact not found.")
            except ValueError:
                print("\nInvalid input! Please enter a valid choice.")
        else:
            print("\nYour contact list is empty.")

    # Method to search contact
    def search_contact(self):
        if self.contact_details:
            print("\n1. Search by name\n2. Search by phone number")
            try:
                choice=int(input("Enter your choice:"))
                if choice == 1:
                    by_name=input("\nEnter contact name: ")
                elif choice == 2:
                    by_number=input("Enter contact number: ")
                else:
                    print("\nPlease select a valid choice.")
                    return
                found=False
                for i,item in enumerate(self.contact_details,start=1):
                    if choice ==1 and by_name.lower() == item["contact_name"].lower():
                        found=True
                    elif choice==2 and by_number == item["contact_number"]:
                        found=True
                    if found:
                        print("Contact found successfully.")
                        print(f"{i}. Name : ",item["contact_name"])
                        print("   Contact number : ",item["contact_number"])
                        print("   Email : ",item["email_contact"])
                        print("   Address : ",item["address"])
                        break
                if not found:
                    print("\nContact not found.")
            except ValueError:
                print("\nInvalid input! Please enter a valid choice.")
        else:
            print("\nYour contact list is empty.")

    # Method to delete contact
    def delete_contact(self):
        if self.contact_details:
            self.view_contact()
            try:
                by_name=input("\nEnter contact name: ")
                found=False
                for i,item in enumerate(self.contact_details):
                    if by_name == item["contact_name"]:
                        self.contact_details.pop(i)
                        print("Contact deleted successfully.")
                        found = True
                        break
                if not found:
                    print("\nContact not found.")
            except ValueError:
                print("\nInvalid input! Please enter a valid choice.")
        else:
            print("\nYour contact list is empty.")

    # Define main method
    def main(self):
        print("\n____________________________________________________\n")
        print("                     CONTACT BOOK                         ")
        print("____________________________________________________\n")
        while True:
            print("\n------------MAIN MENU------------")
            print("1. Add contact\n2. View Contact\n3. Update contact\n4. Search contact\n5. Delete contact\n6. Exit")
            
            try:
                choice = int(input("Enter your choice: "))
                if choice == 6:
                    break
                if 1<= choice <=5:
                    match choice:
                        case 1:
                            self.add_contact()
                        case 2:
                            self.view_contact()
                        case 3:
                            self.update_contact()
                        case 4:
                            self.search_contact()
                        case 5:
                            self.delete_contact()
                else:
                    print("\nPlease select a valid operation.")
            except ValueError:
                print("Invalid input!")
        print("\n----------Thank you for using Contact Book.--------------")
        print("--------------------Have a nice day!--------------------")

# Create an object to the class
conbook=ContactBook()
conbook.main()
