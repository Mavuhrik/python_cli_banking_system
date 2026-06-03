from utils import time_stamp
from storage import save_accounts

def deposit(accounts, name):
    while True:
        try:
            amount = float(input("How much would you like to deposit? "))
        except ValueError:
            print("Enter a valid amount")
            continue
        if amount > 0:
           timestamp = time_stamp()
           accounts[name]["balance"] += amount
           accounts[name]["history"].append({"timestamp": timestamp, "type" : "DEPOSIT", "amount" : amount})
           print(f" You successfully deposited ${amount:.2f}")
           save_accounts(accounts)
           break
        else:
            print("Deposit amount must be greater than 0")
            continue

def transfer(accounts, name):
    while True:
        try:
            user_input = (input("How much would you like to transfer: "))
            amount = float(user_input)
        except ValueError:
            print(f"{user_input} is not a valid amount.")
            continue   

        if amount <= 0:
            print("Amount is too low,Transfer must be greater than 0")
            continue

        if accounts[name]["balance"] < amount:
            print("Insufficient funds")
            return

        receiver_name = input("Enter the name of the receiver: ")
        if receiver_name not in accounts:
            print("Account not found")
            return
        if receiver_name == name:
            print("You cannot transfer to yourself")
            continue
        timestamp = time_stamp()
        receiver_account = accounts[receiver_name]
        accounts[name]['balance'] -= amount
        receiver_account["balance"] += amount
        accounts[name]["history"].append({"timestamp": timestamp, "type" : "TRANSFER_SENT", "amount" : amount, "to" : receiver_name})
        receiver_account["history"].append({"timestamp": timestamp, "type" : "TRANSFER_RECEIVED", "amount" : amount, "from" : name})
        save_accounts(accounts)
        print("Transfer Successful")
        break  

def show_history(accounts, name):
    if accounts[name]["history"]:
        print("\n===Transaction history===")
        for i, transaction in enumerate(accounts[name]["history"], start=1):
            if transaction["type"] == "DEPOSIT":
                print(f"{i}.{transaction['timestamp']} - Deposited ${transaction['amount']:.2f}")
            elif transaction["type"] == "TRANSFER_SENT":
                print(f"{i}.{transaction['timestamp']} - Transferred ${transaction['amount']:.2f} to {transaction.get('to', 'Unknown')}")
            elif transaction["type"] == "TRANSFER_RECEIVED":
                print(f"{i}.{transaction['timestamp']} - Received ${transaction['amount']:.2f} from {transaction.get('from', 'Unknown')}")
    else:
        print("No Transaction Yet")