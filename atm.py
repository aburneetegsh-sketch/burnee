# Simple ATM System

balance = 1000
history = []

def show_balance():
    print(f"Your balance is: {balance}₮")

def deposit(amount):
    global balance
    balance += amount
    history.append(f"Deposited: {amount}₮")
    print(f"{amount}₮ deposited successfully!")

def withdraw(amount):
    global balance
    if amount > balance:
        print("Not enough balance!")
    else:
        balance -= amount
        history.append(f"Withdrawn: {amount}₮")
        print(f"{amount}₮ withdrawn successfully!")

def show_history():
    print("\n=== Transaction History ===")
    
    if len(history) == 0:
        print("No transactions yet!")
    else:
        for item in history:
            print(item)

while True:
    print("\n=== ATM MENU ===")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("5. Transaction Historyyyy")

    choice = input("Choose option: ")

    if choice == "1":
        show_balance()

    elif choice == "2":
        amount = int(input("Enter deposit amount: "))
        deposit(amount)

    elif choice == "3":
        amount = int(input("Enter withdraw amount: "))
        withdraw(amount)

    elif choice == "4":
        print("Goodbye!")
        break

    elif choice == "5":
        show_history()

    else:
        print("Invalid option!")