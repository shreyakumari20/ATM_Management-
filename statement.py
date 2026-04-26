transactions = []

def add_transaction(record):
    transactions.append(record)

def show_statement():
    print("\n--- Transaction History ---")
    if not transactions:
        print("No transactions yet")
    else:
        for t in transactions:
            print(t)