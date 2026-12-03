credentials = [
    {"username": "name", "password":"password"}
]

def add_credintials(username,password):
    for credential in credentials:
        add_credintials = credentials.append({"username":username,"password":password})
        print("User Name updated")
        return add_credintials

def show_credintials():
    if not credentials:
        print("No credintials to show")
        return

    for credential in credentials:
        print(f"{credential["username"]}: {credential["password"]}")

def validate_credintials(name, passwords):
    for credential in credentials:
        if(credential["username"] == name and credential["password"] == passwords):
            print("sucessfully longin!!")
            return True

    print("Invalid username or password!!")
    return False


while True:
    print("Enter the menu \n")
    print("1. for add the name")
    print("2. to show the data")
    print("3. e to exit")
    choice = input("Enter the value").strip().lower()
    if(choice == "1"):
        username = input("Enter the username").strip()
        password = input("Enter the password")
        
        if(username == "" or len(password) < 8):
            print("Username can't be empty!!")
        else:
            add_credintials(username, password)

    elif(choice == "2"):
            show_credintials()

    elif(choice == "3"):
        name = input("Enter the username: ")
        passwords = input("Enter the passwords: ")
        validate_credintials(name, passwords)
    elif choice == "e":
        print("Good Bye!!")
        break



