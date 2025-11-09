import random

letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"
symbols = "!@#$%^&*()"

passlen = int(input("enter password length(>=4): "))
count = int(input("enter password count: "))
requireall = input("require all type? (y/n): ")
if requireall != "y" and requireall != "n":
    print("error, type again")
    requireall = input("require all type? (y/n): ")
print("your password length:", passlen)
for j in range(count):
    password = ""
    if requireall == "y":
        password += random.choice(letters)
        password += random.choice(numbers)
        password += random.choice(symbols)
        password += random.choice(letters.upper())
        for i in range(passlen-4):
            password += random.choice(letters + numbers + symbols + letters.upper())
    elif requireall == "n":
        for i in range(passlen):
            password += random.choice(letters + numbers + symbols + letters.upper())
    print("your password:", password)


