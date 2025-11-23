import random
# characters
letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"
symbols = "!@#$%^&*()"

# getting information and checking if valid
# checking if count is int and positive
while True:
    count = input("enter password count: ")
    try:
        nun = int(count)
        if nun <= 0:
            print("must be a positive interger")
        else:
            break
    except ValueError:
        print("must be an interger")
# checking if requireall is y or n
requireall = input("require all type? (y/n): ")
while True:
    if requireall != "y" and requireall != "n":
        print("error, type again")
        requireall = input("require all type? (y/n): ")
    else:
        break
# checking if passlen is valid
while True:
    passlen = input("enter password length(>=4): ")
    try:
        num = int(passlen)
        if num >= 4 and requireall == 'y':
            print("your password length:", passlen)
            break
        elif requireall == 'n' and num != 0:
            print("your password length:", passlen)
            break
        else:
            print("password length invalid")
    except ValueError:
        print("password length invalid")

# generating password based on input
for j in range(int(count)):
    password = ""
    if requireall == "y":
        password += random.choice(letters)
        password += random.choice(numbers)
        password += random.choice(symbols)
        password += random.choice(letters.upper())
        for i in range(int(passlen)-4):
            password += random.choice(letters + numbers + symbols + letters.upper())
    elif requireall == "n":
        for i in range(int(passlen)):
            password += random.choice(letters + numbers + symbols + letters.upper())
    print("your password:", password)

