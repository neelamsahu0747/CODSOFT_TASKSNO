# Program: To Do List
# Description: Allows user to add, display, update, delete,
# and track daily tasks

# Define a class
class ToDo:
    def __init__(self):
        self.tasks=[]
    
    # Add task
    def add_task(self):
        task=input("\nEnter your task: ")
        task_details={"task" : task,"status": "Pending"}
        self.tasks.append(task_details)
        print("Task added successfully!")

    # Display task details
    def view_task(self):
        if self.tasks:
            print("\n----------YOUR TASKS-----------")
            for i,item in enumerate(self.tasks,start=1):   
               print(i,". ",item["task"]," - ",item["status"]) 
        else:
            print("\nNo tasks available.")       

    # Update task
    def update_task(self):
        if self.tasks:
            self.view_task()
            try:
                task_number=int(input("\nEnter task number to be updated: ")) 
                if 1 <= task_number <= len(self.tasks):
                    new_task=input("Enter updated task: ")
                    self.tasks[task_number-1]["task"]=new_task
                    print("Task updated successfully!")
                else:
                    print("\nInvalid task number.")
            except ValueError:
                print("\nPlease enter a valid number.")
        else:
            print("\nNo tasks available.")       

        
    # Delete task
    def delete_task(self):
        if self.tasks:
            self.view_task()
            try:
                task_number=int(input("\nEnter task number to be deleted: ")) 
                if 1 <= task_number <= len(self.tasks):
                    self.tasks.pop(task_number-1)
                    print("Task deleted successfully!")
                else:
                    print("\nInvalid task number.")
            except ValueError:
                print("\nPlease enter a valid number.")      
        else:
            print("\nNo tasks available.")   

    # Mark task as completed
    def mark_task(self):
        if self.tasks:
            self.view_task()
            try:
                task_number=int(input("\nEnter task number to be marked as completed: ")) 
                if 1 <= task_number <= len(self.tasks):
                    self.tasks[task_number-1]["status"]="Completed"
                    print("Task marked as completed.")
                else:
                    print("\nInvalid task number.")
            except ValueError:
                print("\nPlease enter a valid number.")
        else:
            print("\nNo tasks available.")  
            
    #Display the main menu
    def main(self):
        print("\n_______________________________________________________")
        print("\n                       TO-DO LIST                      ")
        print("_______________________________________________________\n")

        while True:
            print("\n--------MAIN MENU--------")
            print("1. Add task\n2. View task\n3. Update task\n4. Delete task")
            print("5. Mark task as completed\n6. Exit")
            try:
                choice=int(input("\nEnter your choice: "))
                if 1<= choice <=6:
                    match choice:
                        case 1:
                            self.add_task()
                        case 2:
                            self.view_task()
                        case 3:
                            self.update_task()
                        case 4:
                            self.delete_task()
                        case 5:
                            self.mark_task()
                        case 6:
                            print("\n__________Thank you for using To-Do List!___________")
                            break
                else:
                    print("\nPlease Enter a valid choice!")
            except ValueError:
                print("\nEnter a valid integer.")

#Create an object to the class
todo=ToDo()
todo.main()                          