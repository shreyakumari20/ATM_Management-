from account import get_balance
from transaction import deposit, withdraw
from statement import show_statement

pin = "1234"

user_pin = input("Enter PIN: ")

if user_pin != pin:
    print("Wrong PIN!")
else:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance:", get_balance())

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            show_statement()

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")