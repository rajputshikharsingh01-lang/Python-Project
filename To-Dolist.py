tasks = []

while True:
    print("\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        t = input("Enter new task: ")
        tasks.append(t)
        print("Task Added!")

    elif ch == 2:
        print("\nYour Tasks:")
        for i, t in enumerate(tasks):
            print(i+1, "-", t)

    elif ch == 3:
        r = int(input("Enter task number to remove: "))
        tasks.pop(r-1)
        print("Task Removed!")

    elif ch == 4:
        break
    else:
        print("Invalid Choice")