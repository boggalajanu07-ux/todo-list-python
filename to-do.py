tasks = []

while True:
    print("\n1. Add")
    print("2. View")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")

    elif choice == '2':
        print("\nTasks:")
        for t in tasks:
            print("-", t)

    elif choice == '3':
        break

    else:
        print("Invalid choice")