from storage import save_accounts

def create_account(accounts):
    
    name = input("Enter your name: ").strip().lower()
    if name in accounts:
        print("An account with this name already exists. Please choose a different name.")
        return
    while True:
        pin = input("create a 4 digit pin: ")
        if not pin.isdigit():
            print("Enter numbers only")
            continue
        if len(pin)!= 4:
            print("Enter your 4 digit pin")
            continue
        break
            
    accounts[name] = {
        "pin": pin,
        "balance": 0,
        "history": [],
        "failed_attempts": 0,
        "locked": False,
        "role" : "user"
    }
    save_accounts(accounts)
    print("Account created successfully")

def login(accounts):
    name = input("Enter your name: ")
    pin = input("Enter your 4 digit pin: ")
    
    if name not in accounts:
        print("Account does not exist")
        return None
    if accounts[name]["locked"]:
        print("Account locked")
        return None
    if accounts[name]["pin"] == pin:
        print("Login successful")
        accounts[name]["failed_attempts"] = 0
        save_accounts(accounts)
        return name, accounts[name]["role"]
    accounts[name]["failed_attempts"] += 1
    remaining_tries = 3 - accounts[name]["failed_attempts"]
    if accounts[name]["failed_attempts"] >= 3:
        accounts[name]["locked"] = True
        save_accounts(accounts)
        print("Account locked due to multiple failed login attempts")
    else:
        print(f"Invalid Credentials. {remaining_tries} remaining attempts before your account gets locked")
        return None