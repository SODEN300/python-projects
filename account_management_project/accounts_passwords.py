usernames = []
passwords = []

def password_auth():
    x = input("Please enter your username: ")
    while x not in usernames:
        print("That username does not exist.")
        x = input("Please enter your username: ")
    for index, username in enumerate(usernames):
        if username == x:
            pass_spot = index
            break
    required_pass = passwords[pass_spot]
    y = input("Please enter the password: ")
    pass_attempts = 1
    while pass_attempts < 4:
        if y != required_pass:
            pass_attempts +=1
            print("Sorry, that is the wrong password. Please enter the correct password.")
            if pass_attempts < 4:
                y = input("Please enter the password: ")
        else:
            print("That was the correct password.")
            break
    else:
        print("You entered the wrong password 3 times. Please contact your admin to reset your password.")        

if len(usernames) == 0:
    print("Welcome to Northstars IT Solutions and thank you for picking us for your IT needs!")
    print("Time to set up your first account!")
    first_user = input("Enter the username of your first account: ")
    usernames.append(first_user)
    first_pass = input("Enter the password of your first account: ")
    passwords.append(first_pass)

if len(usernames) == 1:
    print("Thank you for registering your first account.")