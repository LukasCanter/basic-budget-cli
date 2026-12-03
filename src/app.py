import db
import datetime

menu_choices = ["Add Deposit", "Add Withdrawal", "Add Purchase", "Show Current Balance", "Show Transactions", "Exit"]

def display_menu():
    for number, label in enumerate(menu_choices, start=1):
        print(f"{number}. {label}")

def input_menu_choice():
    display_menu()

    while True:
        choice = input("Choose an option: ")
        try:
            choice = int(choice)
            if choice not in range(1, len(menu_choices) + 1):
                print("Invalid choice")
                continue
        except:
            print("Invalid choice")
            continue

        return choice

def deposit(conn):
    try:
        amount = int(input("Amount in cents: "))
    except ValueError:
        print("Invalid amount. Enter a whole number of cents.")
        return
    
    memo = input("Memo (optional): ").strip()
    if memo:
        db.add_deposit(conn, amount, memo)
    else:
        db.add_deposit(conn, amount)
    
    print(f"Deposit added (+${(amount / 100):.2f})")

def withdrawal(conn):
    try:
        amount = int(input("Amount in cents: "))
    except ValueError:
        print("Invalid amount. Enter a whole number of cents.")
        return

    memo = input("Memo (optional): ").strip()
    if memo:
        db.add_withdrawal(conn, amount, memo)
    else:
        db.add_withdrawal(conn, amount)

    print(f"Withdrawal added (-${(amount / 100):.2f})")

def purchase(conn):
    try:
        amount = int(input("Amount in cents: "))
    except ValueError:
        print("Invalid amount. Enter a whole number of cents.")
        return
        
    memo = input("Memo (optional): ").strip()
    if memo:
        db.add_purchase(conn, amount, memo)
    else:
        db.add_purchase(conn, amount)

    print(f"Purchase added (-${(amount / 100):.2f})")

def balance(conn):
    total = db.get_balance_in_cents(conn)

    if total == 0:
        return print("Total Balance: $0.00")
    
    print("Total Balance (Deposits - (Withdrawals + Purchases)): " + f"${(total / 100):.2f}")

def transactions(conn):
    for t in db.list_all_transactions(conn):
        _, type, amount_cents, time, memo = t
        time = datetime.datetime.strptime(time, "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%y @ %I:%M%p")
        print(f"{type.title()}: {'+' if type=='deposit' else '-'}${amount_cents/100:.2f} ({time}){f' -- {memo}' if memo else ''}")
    balance(conn)


def main():
    conn = db.create_connection()

    while True:
        choice = input_menu_choice()
        print()
        match choice:
            case 1:
                deposit(conn)
            case 2:
                withdrawal(conn)
            case 3:
                purchase(conn)
            case 4:
                balance(conn)
            case 5:
                transactions(conn)
            case 6:
                break
        input("\nPress any key to continue to menu")

main()
