todo_list = []

def show():
    print("\n")
    print("Welcome to TodoList")
    print("ToDoList Menu")
    print("\n")
    print("1.AddTask")
    print("2.ViewTask")
    print("3.RemoveTask")
    print("4.Exit")

def addTask():
    print("\n")
    new_task = input("Add Your Task : ")
    todo_list.append(new_task)
    print("Your Task added Successfully")

def viewTask():
    if not todo_list:
        print("No Task in your List")
    else:
        print("\n")
        print("Your Tasks : ")
        for i,task in enumerate(todo_list,1):
            print(f" {i} . {task} ")

def removeTask():
    viewTask()
    try:
        print("\n")
        task_num = int(input("Enter the task number to remove : "))
        removed = todo_list.pop(task_num-1)
        print(f" Removed Task : {removed} ")

    except (ValueError,IndexError):
        print("Invalid Task Number")

while True:
    show()
    print("\n")
    choice = input("Choose a Option(1-4) : ")
    if choice == '1':
        addTask()

    elif choice == '2':
        viewTask()

    elif choice == '3':
        removeTask()

    elif choice == '4':
        print("Have a Good Day🎉")
        break

    else:
        print("Invalid Choice.Try Again")
