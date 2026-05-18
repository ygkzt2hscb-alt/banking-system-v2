#banking system V2
import json
import os

USER_FILE = "banking_v2.json"


def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}


def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)


user = load_users()

def not_already_got_account():
    while True:
        ask = input("Do you already have an account? (yes/no) ").lower().strip()
        if ask == "yes":
            return False
        elif ask == "no":
            return True
        else:
            print("Please answer with either yes or no.")

def create_account():
    while True:
        permission = input("Would you like to open an account? (yes/no) ").strip().lower()
        if permission == "yes":
            break
        elif permission == "no":
            print("Alright, goodbye.")
            quit()
        else:
            print("Please answer with either yes or no.")
    while True:        
        username = input("Please create a username. ")
        username = username.replace(" ", "")
        if len(username) < 3:
            print("Please create a username with at least 3 letters or numbers.")
        elif username in user:
            print("This username has already been taken, please create another one.")
        else:
            while True:
                password = input(f"Please create a password, {username}. ")
                if len(password) < 6:
                    print("Please enter a password with at least 6 digits.")
                else:
                    print("Account successfully created.")
                    break
            user[username] = {
                "Username": username,
                "Password": password,
                "Balance": 0,
                "Transactions": []
            }
        save_users(user)
        return username

def login():
    while True:
        login = input("Would you like to login? (yes/no) ").strip().lower()
        if login == "no":
            print("Alright, maybe next time. ")
            quit()
        elif login == "yes":
            username = input("Please enter your username. ").replace(" ", "")
            password = input("Please enter your password. ")

            if username in user and user[username]["Password"] == password:
                print(f"Welcome, {username}.")
                return username
            else:
                print("Incorrect password or username.")
        else:
            print("Please answer with either yes or no. ")

def user_menu(username):
    while True:
        print(f"\nWelcome {username}")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View transaction history")
        print("5. Logout")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            print(f"Your balance: ${user[username]['Balance']}")
        elif choice == "2":
            amount = int(input("Deposit amount: $"))
            user[username]['Balance'] += amount
            user[username]['Transactions'].append(f"Deposited: ${amount}")
            save_users(user)
            print(f"${amount} deposited. New balance: ${user[username]['Balance']}")
        elif choice == "3":
            amount = int(input("Withdraw amount: $"))
            if amount > user[username]['Balance']:
                print("Insufficient funds.")
            else:
                user[username]['Balance'] -= amount
                user[username]['Transactions'].append(f"Withdrew: ${amount}")
                save_users(user)
                print(f"${amount} withdrawn. New balance: ${user[username]['Balance']}")
        elif choice == "4":
            print("\nTransaction history:")
            if not user[username]['Transactions']:
                print("No transactions yet.")
            else:
                for transaction in user[username]['Transactions']:
                    print(transaction)
        elif choice == "5":
            print("Logged out successfully.")
            break
        else:
            print("Please choose 1-5.") 


if not_already_got_account():
    create_account()
logged_in_user = login()
user_menu(logged_in_user)


