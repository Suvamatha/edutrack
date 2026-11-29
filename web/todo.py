
tasks =[]

def add_tasks (title):
    tasks.append({"title":title,"done":False})
    print("Task added")

def show_tasks():
    if not tasks:
        print("No tasks yet")
        return
    number = 1
    for task in tasks:
        title = task["title"]
        if task["done"] == True:
            mark = "x"
        else:
            mark = " "
        print(f"{number}.[{mark}]{title}")
        number = number + 1

def delete_tasks(number):
    if number >= 1 and number <= len(tasks):
        removed = tasks.pop(number - 1)
        print("task removed!!", removed["title"])
    else:
        print("no tasks to delete")



def mark_tasks(number):
    if(number >= 1 and number <= len(tasks)):
        tasks[number - 1]["done"] = True          
        print("Marked done!!")
    else:
        print("No such task to marked")


def main():
    while True:
        choice = input(
                "\n--- To-Do List ---\n"
            "1. Add task\n"
            "2. Show tasks\n"
            "3. Mark task done\n"
            "4. Delete task\n"
            "e. Exit\n"
            "Enter your choice: "
        ).strip().lower()

        if(choice == "e"):
            print("Good Bye")
            break
    
        elif choice == "1":
            title = input("Task tile: ").strip()
            if title == "":
                print("Tiltle can't be empty")
            else:
                add_tasks(title)
        
        elif choice =="2":
            show_tasks()

        elif choice == "3":
            try:
                number = int(input("Enter the number to marks the tasks"))
                mark_tasks(number)
            except ValueError:
                print("enter the whole number")

        elif choice == "4":
            try:
                number = int(input("enter the task numnber to be deleted"))
                delete_tasks(number)
            except ValueError:
                print("enter the whole number")

        else:
            print("Invalid choice")

main()
