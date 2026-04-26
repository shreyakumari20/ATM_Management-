from account import get_balance, update_balance
from statement import add_transaction

def deposit():
    amount = int(input("Enter amount to deposit: "))
    bal = get_balance()
    bal += amount
    update_balance(bal)
    add_transaction("Deposited: " + str(amount))
    print("Deposit successful!")

def withdraw():
    amount = int(input("Enter amount to withdraw: "))
    bal = get_balance()

    if amount > bal:
        print("Insufficient balance!")
    else:
        bal -= amount
        update_balance(bal)
        add_transaction("Withdrawn: " + str(amount))
        print("Please collect your cash")