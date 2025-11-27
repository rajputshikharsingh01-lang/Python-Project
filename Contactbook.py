contacts = {}

while True:
    print("\n1. Add Contact\n2. View\n3. Search\n4. Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone

    elif ch == 2:
        for n, p in contacts.items():
            print(n, ":", p)

    elif ch == 3:
        n = input("Enter name: ")
        print("Phone:", contacts.get(n, "Not Found"))

    else:
        break