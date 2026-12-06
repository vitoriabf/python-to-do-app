"""
todo.py - Vitoria Fontoura

This is a simple To-Do list application in Python.
"""
def main():
    menu = """
    ToDo List - Choose an option:
    1. View tasks
    2. Add a task
    3. Modifying Task
    4. Exit
    """

    todo_items = {}


    while True:
        print(menu)
        user_input = input("> ").strip()

        # Handle menu choices

        # View tasks
        if user_input == '1':

            if not todo_items:
                print("No tasks available.")

            else:
                for idx, (task, done) in enumerate(todo_items.items(), start=1):
                    print (todo_items)
                    status = "(DONE)" if done else ""
                    print(f"{idx}. {task} {status}")


        # Adding tasks      
        elif user_input == '2':
            task_name = input("Enter a task description: ")
            if task_name in todo_items:
                print("This task already exists.")
            else: 
                todo_items[task_name] = False
                print(f"Task '{task_name}' added.")


        #Modifying Tasks
        elif user_input == '3':
            task_choice = print("Select the task number to modify it, or type 'm' to return to the main menu.")
            task_choice = input("> ").strip()

            if task_choice.lower() == 'm':
                continue

            elif task_choice.isdigit() and 1 <= int(task_choice) <= len(todo_items):

                task_index = int(task_choice) - 1
                task_name = list(todo_items.keys())[task_index]

                print("1. Mark as Done\n2. Delete Task\n3. Returning to the main menu")
                action = input("> ").strip()

                if action == '1':
                    todo_items[task_name] = True
                    print(f"Task '{task_name}' marked as done.")
                elif action == '2':
                    del todo_items[task_name]
                    print(f"Task '{task_name}' deleted.")
                elif action == '3':
                    continue
                else:
                    print(f"There is no option number '{action}'. Returning to the main menu")
            else:
                print("Invalid task selection. Returning to the main menu")


        #Exit
        elif user_input == '4':
            print("Exiting...")
            break
        else:
            print("Option does not exist, try again.")


if __name__ == "__main__":
    main()