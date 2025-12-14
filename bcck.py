import random
# characters
letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"
symbols = "!@#$%^&*()"

while True:
    char = ""
    charinclude = input("include letters? (y/n): ")
    while True:
        if charinclude != 'y' and charinclude != 'n':
            print('must be y or n, type again')
            charinclude = input("include letters? (y/n): ")
        elif charinclude == 'y':
            char += letters
            break
        else:
            break

    charinclude = input("include capital letters? (y/n): ")    
    while True:
        if charinclude != 'y' and charinclude != 'n':
            print('must be y or n, type again')
            charinclude = input("include capital letters? (y/n): ")
        elif charinclude == 'y':
            char += letters.upper()
            break
        else:
            break

    charinclude = input("include numbers? (y/n): ")    
    while True:
        if charinclude != 'y' and charinclude != 'n':
            print('must be y or n, type again')
            charinclude = input("include numbers? (y/n): ")
        elif charinclude == 'y':
            char += numbers
            break
        else:
            break

    asksymbols = ''
        
    if len(char) < 1:
        char += symbols
        asksymbols = 'no'

    if asksymbols != 'no':
        charinclude = input("include symbols? (y/n): ")
    while True:
        if asksymbols == 'no':
            break
        if charinclude != 'y' and charinclude != 'n':
            print('must be y or n, type again')
            charinclude = input("include symbols? (y/n): ")
        elif charinclude == 'y':
            char += symbols
            break
        else:
            break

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
    if char == (letters + letters.upper() + numbers + symbols):
        requireall = input("require all type? (y/n): ")
        while True:
            if requireall != "y" and requireall != "n":
                print("error, type again")
                requireall = input("require all type? (y/n): ")
            else:
                break
    else:
        requireall = 'n'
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
                password += random.choice(char)
        elif requireall == "n":
            for i in range(int(passlen)):
                password += random.choice(char)
        print("your password:", password)

    if int(passlen) >= 8 and char == (letters + letters.upper() + numbers + symbols):
        print("password is strong")
    else:
        print("maybe try a longer password and stronger structures, password is kinda weak")

    con = input("continue? (y/n): ")
    while True:
        if con != 'y' and con != 'n':
            print('must be y or n, type again')
            con = input("continue? (y/n): ")
        else:
            break

    if con == 'n':
        break
