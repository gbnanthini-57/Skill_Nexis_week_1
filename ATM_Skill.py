"""Mini Project (W1): Simple ATM Simulator
- PIN-based login
- Check balance, deposit, withdraw
- One function for each operation
"""

CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3
balance = 5000.0


def login():
    """Ask for PIN. Allow up to MAX_ATTEMPTS tries."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        pin = input("Enter your 4-digit PIN: ")
        if pin == CORRECT_PIN:
            print("Login successful!")
            return True
        remaining = MAX_ATTEMPTS - attempt
        if remaining > 0:
            print(f"Wrong PIN. {remaining} attempt(s) left.")
    print("Too many wrong attempts. Card blocked.")
    return False


def check_balance():
    print(f"Your current balance is: Rs. {balance:.2f}")


def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    if amount <= 0:
        print("Invalid amount. Enter a positive value.")
    else:
        balance += amount
        print(f"Rs. {amount:.2f} deposited successfully.")
        check_balance()


def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Invalid amount. Enter a positive value.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print(f"Rs. {amount:.2f} withdrawn successfully.")
        check_balance()


def show_menu():
    print("\n====== ATM MENU ======")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


def main():
    print("===== Welcome to Simple ATM =====")
    if not login():
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
