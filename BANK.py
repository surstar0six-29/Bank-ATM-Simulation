account = {
    "name": "User",
    "pin": "1234",
    "balance": 5000,
    "transactions": []
}

def check_pin():
    pin = input("Enter PIN: ")
    return pin == account["pin"]

def show_menu():
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")

def check_balance():
    print("Current Balance: ₹", account["balance"])

def deposit():
    amount = int(input("Enter deposit amount: ₹"))
    account["balance"] += amount
    account["transactions"].append(f"Deposited ₹{amount}")
    print("Deposit successful")

def withdraw():
    amount = int(input("Enter withdrawal amount: ₹"))
    if amount <= account["balance"]:
        account["balance"] -= amount
        account["transactions"].append(f"Withdrawn ₹{amount}")
        print("Please collect your cash")
    else:
        print("Insufficient balance")

def transaction_history():
    print("\nTransaction History:")
    if not account["transactions"]:
        print("No transactions")
    else:
        for t in account["transactions"]:
            print("-", t)

# Main Program
print("Welcome to Bank ATM")

if check_pin():
    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            transaction_history()
        elif choice == "5":
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")
else:
    print("Incorrect PIN. Access denied.")