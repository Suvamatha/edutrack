import json

USERS_FILE = "users.json"
ACCOUNT_FILE = "account.json"
credentials = []

def load_data(filename):
    try:
        with open(filename,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

def save_data(data,filename):
    with open(filename,"w")as file:
        json.dump(data,file,indent=4)

user = load_data(USERS_FILE)
account = load_data(ACCOUNT_FILE)



credentials = load_users()

def signup(username, password):
    credentials.append({
        "username": username,
        "password": password,
    })

    account.append({
        "username": username,
        "balance":0
    })
    save_data(user, USERS_FILE)
    save_data(account,ACCOUNT_FILE)


def add_balance(credential, amount):
    credential["balance"] += amount
    print("Money deposited successfully!")


def withdraw_blnc(credential, amount):
    if amount > credential["balance"]:
        print("Insufficient balance!")
        return

    credential["balance"] -= amount
    print("Money withdrawn successfully!")


def atm_menu(credential):
    while True:
        choice = input(
            "\n--- Welcome to ATM ---\n"
            "1. Check balance\n"
            "2. Add balance\n"
            "3. Withdraw\n"
            "e. Exit\n"
            "Enter your choice: "
        ).strip().lower()

        if choice == "e":
            print("Exiting ATM...")
            break

        elif choice == "1":
            print("Balance:", credential["balance"])

        elif choice == "2":
            try:
                value = int(input("Enter amount to deposit: "))

                if value <= 0:
                    print("Amount must be greater than zero!")
                    continue

                add_balance(credential, value)

            except ValueError:
                print("Please enter a valid number!")

        elif choice == "3":
            try:
                value = int(input("Enter withdrawal amount: "))

                if value <= 0:
                    print("Amount must be greater than zero!")
                    continue

                withdraw_blnc(credential, value)

            except ValueError:
                print("Please enter a valid number!")

        else:
            print("Invalid choice!")


def login(username, password):
    for credential in credentials:
        if (username == credential["username"]
                and password == credential["password"]):

            print("Login successful!")
            atm_menu(credential)
            return

    print("Invalid username or password!")


def main():
    while True:
        choice = input(
            "\n---- Welcome to ATM ----\n"
            "1. Sign up\n"
            "2. Login\n"
            "e. Exit\n"
            "Enter your choice: "
        ).strip().lower()

        if choice == "e":
            print("Good Bye!")
            break

        elif choice == "1":
            username = input("Enter username: ").strip()

            if not username:
                print("Username can't be empty!")
                continue

            if username.isdigit():
                print("Username can't contain only numbers!")
                continue

            password = input("Enter password: ").strip()

            if len(password) < 8:
                print("Password must be at least 8 characters!")
                continue

            confirm_password = input("Confirm password: ").strip()

            if password != confirm_password:
                print("Passwords do not match!")
                continue

            signup(username, password)
            print("Signup successful!")

        elif choice == "2":
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()

            login(username, password)

        else:
            print("Invalid choice!")


main()
