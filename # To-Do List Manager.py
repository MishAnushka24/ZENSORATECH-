# To-Do List Manager

my_tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        my_tasks.append(task)
        print("Task added")

    elif choice == "2":
        if len(my_tasks) == 0:
            print("No tasks found")
        else:
            for i in range(len(my_tasks)):
                print(i + 1, "-", my_tasks[i])

    elif choice == "3":
        num = int(input("Enter task number to remove: "))
        if num > 0 and num <= len(my_tasks):
            my_tasks.pop(num - 1)
            print("Task removed")
        else:
            print("Invalid number")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")