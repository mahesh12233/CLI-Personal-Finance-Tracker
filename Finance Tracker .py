from datetime import datetime
import os

FILE_NAME = "transactions.csv"
BACKUP_FILE = "transactions_backup.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        f.write("Date,Type,Category,Amount,Note\n")


def show_transactions():
    print("\n===== TRANSACTION HISTORY =====")

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    if len(lines) <= 1:
        print("No transactions found.")
        return

    print(f"{'No.':<5} {'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<10} {'Note'}")
    print("-" * 80)

    for i, line in enumerate(lines[1:], start=1):
        parts = line.strip().split(",")

        while len(parts) < 5:
            parts.append("")

        date, t_type, category, amount, note = parts[:5]

        print(
            f"{i:<5} {date:<12} {t_type:<10} {category:<15} ₹{amount:<9} {note}"
        )


def create_backup():
    with open(FILE_NAME, "r") as source:
        data = source.read()

    with open(BACKUP_FILE, "w") as backup:
        backup.write(data)


def add_transaction():

    today = datetime.now().strftime("%Y-%m-%d")

    date_input = input(
        f"Press Enter for today's date ({today}) or enter another date (YYYY-MM-DD): "
    )

    if date_input == "":
        date = today
    else:
        date = date_input

    # Transaction Type
    while True:
        t_type = input("Income or Expense? ").lower()

        if t_type in ["income", "expense"]:
            break

        print("Please enter income or expense.")

    # Categories
    if t_type == "income":
        categories = [
            "Salary",
            "Freelance",
            "Business",
            "Investment",
            "Gift",
            "Other"
        ]
    else:
        categories = [
            "Food",
            "Transport",
            "Rent",
            "Shopping",
            "Entertainment",
            "Medical",
            "Education",
            "Bills",
            "Other"
        ]

    print("\nSelect Category:")

    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    while True:
        try:
            choice = int(input("Enter category number: "))

            if 1 <= choice <= len(categories):
                category = categories[choice - 1]
                break

            print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")

    # Amount
    while True:
        try:
            amount = float(input("Amount: ₹"))

            if amount > 0:
                break

            print("Amount must be positive.")

        except ValueError:
            print("Please enter a valid amount.")

    # Note (if you want to add)
    note = input("Add a note (press Enter to skip): ")

    # Save transaction
    with open(FILE_NAME, "a") as f:
        f.write(f"{date},{t_type},{category},{amount},{note}\n")

    print("\nTransaction Saved Successfully!")
    print("-" * 40)
    print(f"Date     : {date}")
    print(f"Type     : {t_type.capitalize()}")
    print(f"Category : {category}")
    print(f"Amount   : ₹{amount:.2f}")

    if note:
        print(f"Note     : {note}")

    print("-" * 40)

    show_transactions()


def delete_transaction():

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    if len(lines) <= 1:
        print("No transactions to delete.")
        return

    create_backup()

    show_transactions()

    try:
        choices = input(
            "\nEnter transaction numbers to delete (e.g. 2,4,5): "
        )

        numbers = [int(x.strip()) for x in choices.split(",")]
        numbers = sorted(set(numbers), reverse=True)

        for num in numbers:

            if num < 1 or num > len(lines) - 1:
                print(f"Transaction {num} does not exist.")
                continue

            lines.pop(num)

        with open(FILE_NAME, "w") as f:
            f.writelines(lines)

        print("\nSelected transactions deleted successfully!")

    except ValueError:
        print("Please enter valid numbers separated by commas.")


def delete_all_transactions():

    create_backup()

    confirm = input(
        "Type DELETE to permanently remove all transactions: "
    )

    if confirm == "DELETE":

        with open(FILE_NAME, "w") as f:
            f.write("Date,Type,Category,Amount,Note\n")

        print("\nAll transactions deleted successfully!")

    else:
        print("\nOperation cancelled.")


def undo_last_deletion():

    if not os.path.exists(BACKUP_FILE):
        print("No deletion to undo.")
        return

    with open(BACKUP_FILE, "r") as backup:
        data = backup.read()

    with open(FILE_NAME, "w") as current:
        current.write(data)

    print("\nLast deletion has been undone successfully!")


# Main Menu
while True:

    print("\n===== FINANCE TRACKER =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Delete Transaction(s)")
    print("4. Delete All Transactions")
    print("5. Undo Last Deletion")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        show_transactions()

    elif choice == "3":
        delete_transaction()

    elif choice == "4":
        delete_all_transactions()

    elif choice == "5":
        undo_last_deletion()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")