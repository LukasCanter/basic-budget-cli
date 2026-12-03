import db

menu_choices = ["Add Deposit", "Show Current Balance", "Exit"]

def display_menu():
    for number, label in enumerate(menu_choices, start=1):
        print(f"{number}. {label}")

def input_menu_choice():
    display_menu()
    choice = input("Choose an option: ")

    while True:
        try:
            choice = int(choice)
        except:
            choice = input("Invalid choice, try again: ")
            continue
        if choice not in range(1, len(menu_choices) + 1):
            choice = input("Invalid choice, try again: ")
            continue
        break

    return choice

def deposit(conn):
    amount = int(input("Amount in cents: "))
    db.add_deposit(conn, amount)
    print("Deposit added")

def balance(conn):
    total = db.get_balance_in_cents(conn)

    if total <= 0:
        return print("No balance")
    
    print("Balance: " + f"${(total / 100):.2f}")

def main():
    conn = db.create_connection()

    while True:
        choice = input_menu_choice()
        match choice:
            case 1:
                deposit(conn)
            case 2:
                balance(conn)
            case 3:
                break
    

main()
