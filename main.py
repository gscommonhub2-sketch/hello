from expense import add_expense, get_all_expenses

def main():
    """Main function to run the expense management CLI."""
    while True:
        print("\nExpense Management Menu:")
        print("1. Add a new expense")
        print("2. View all expenses")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            description = input("Enter expense description: ")
            amount_str = input("Enter expense amount: ")
            try:
                amount = float(amount_str)
                add_expense(description, amount)
                print("Expense added successfully!")
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == "2":
            expenses = get_all_expenses()
            if not expenses:
                print("No expenses found.")
            else:
                print("\nAll Expenses:")
                for i, expense in enumerate(expenses, 1):
                    print(f"{i}. {expense['description']}: ${expense['amount']:.2f}")
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()