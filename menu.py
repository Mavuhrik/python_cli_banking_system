
from transactions import deposit, transfer, show_history 
from storage import save_accounts 
from utils import time_stamp
def bank_menu(accounts, name):
    while True:
        print(f"""
              ===WELCOME BACK {name}===
              1.Make Deposit
              2.Check Balance
              3.Transfer
              4.Transaction History
              5.Logout
              """)
        try:
            activity = int(input("What would you like to do today: "))
        except ValueError:
            print("invalid input.Numbers only")
            continue
        if activity not in (1, 2, 3, 4, 5):
            print("invalid input.Choose from option 1 to 5 (numbers only) ")
            continue

        if activity == 1:
            deposit(accounts, name)
            continue

        elif activity == 2:
            print(f"Balance: ${accounts[name]['balance']:.2f}")
            continue
        
        elif activity == 3:
            transfer(accounts, name)
            continue

        elif activity == 4:
            show_history(accounts, name)
            continue
        
        elif activity == 5:
            print("Logout successful")
        break

def admin_menu(accounts, name):
    while True:
        print(f"""
                ====WELCOME ADMIN====
              1.View all Accounts 
              2.Unlock User Account
              3.Delete User Account
              4.View history of operations performed
              5.Logout
              """)
        choice = input("What would you like to do today: ")

        if choice == "1":
            for i, (current_name, data) in enumerate(accounts.items(), start=1):
                print(f"{i}.{current_name} - {data['balance']}")
                continue
        elif choice == "2":
            username = input("Enter Locked account name: ").lower()
            if username not in accounts:
                print("Account name not found")
                continue
            if username in accounts:
                accounts[username]["locked"] = False
                accounts[username]["failed_attempts"] = 0

            timestamp = time_stamp()
            accounts[name]["history"].append({"timestamp":timestamp,"OPERATION_TYPE" : "Unlocked", "username": username}) 
            save_accounts(accounts)
            print("Account unlocked successfully") 

        elif choice == "3":
            username = input("Enter account name: ")
            if username not in accounts:
                print("Account not found")
                continue
            if username in accounts:
               del accounts[username]
            timestamp = time_stamp()
            accounts[name]["history"].append({"timestamp":timestamp, "OPERATION_TYPE": "Deleted", "username": username})
            save_accounts(accounts)
            print("Account deleted successfully")
            continue

        elif choice == "4":
            if accounts[name]["history"]:
                print("\n===Operation history===")
                for i, operation in enumerate(accounts[name]["history"], start=1):
                    print(f"{i}.{operation['timestamp']} - {operation['OPERATION_TYPE']} {operation.get('username', '')} account")
            else:
                print("No operations performed yet.")
                continue    
            
        elif choice == "5":
            print("Logout successful. Goodbye Admin")
            break

