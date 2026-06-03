from auth import create_account, login
from storage import load_accounts
from menu import bank_menu
from menu import admin_menu

def main():
    accounts = load_accounts()
    while True:
        print("""\n===WELCOME===
              1.Create new account
              2.Already have an account,Login
              3.Exit
              """)
        choice = input("What would you like to do today: ")
        if choice == '1':
           create_account(accounts)
        elif choice == '2':
            user = login(accounts)
            if user:
               name, role = user
               if role == "admin":
                  admin_menu(accounts, name)
               else:
                   bank_menu(accounts, name)
        elif choice == '3':
            print("Thank you for Banking with us, Have a great day.!")
            break
        else:
            print("Invalid input. Please choose 1, 2, or 3.")
            

if __name__ == "__main__":
    main() 