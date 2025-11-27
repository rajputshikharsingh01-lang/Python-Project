import string

password = input("Enter password: ")

length = len(password) >= 8
upper = any(c.isupper() for c in password)
lower = any(c.islower() for c in password)
digit = any(c.isdigit() for c in password)
special = any(c in string.punctuation for c in password)

if length and upper and lower and digit and special:
    print("Strong Password ✔")
else:
    print("Weak Password ❌")