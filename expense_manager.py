expenses = []

while True:
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense | 2. View & Summary | 3. Exit")
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        category = input("Enter category (e.g., Food, Travel): ").strip()
        try:
            amount = float(input("Enter amount (Rs): "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            expenses.append({"category": category, "amount": amount})
            print("Expense added!")
        except ValueError:
            print("Invalid amount! Please enter numbers only.")

    elif choice == "2":
        if not expenses:
            print("No expenses recorded yet.")
        else:
            total = 0
            print("\n--- Recorded Expenses ---")
            for e in expenses:
                print(f"- {e['category']}: Rs {e['amount']:.2f}")
                total += e["amount"]
            print(f"Total Spent: Rs {total:.2f}")

    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
        