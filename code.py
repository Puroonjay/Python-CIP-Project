import os

def login():
    print("--- Personal Finance Tracker Login ---")
    
    correct_username = "admin"
    correct_password = "password123"
    
    attempts = 3
    while attempts > 0:
        username = input("Enter Username: ")
        password = input("Enter Password: ")
        
        if username == correct_username and password == correct_password:
            print("\n Login successful!\n")
            return True
        else:
            attempts -= 1
            print(f" Incorrect credentials. {attempts} attempts remaining.\n")
            
    print("Too many failed attempts. Access denied.")
    return False

def load_expenses_from_disk(filename):
    """Reads saved expenses from a file and returns them as a list of dictionaries."""
    expenses = []
    
    if os.path.exists(filename):
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    item, amount_str, category = line.split(",")
                    
                    expense_record = {
                        "item": item,
                        "amount": float(amount_str),
                        "category": category
                    }
                    expenses.append(expense_record)
    return expenses

def save_expense_to_disk(filename, item, amount, category):
    with open(filename, "a") as file:
        file.write(f"{item},{amount},{category}\n")

def main():
    if not login():
        return 
        
    filename = "expenses.txt"
    print("--- Welcome to your Personal Finance Tracker ---")
    
    budget = float(input("Set your overall spending budget: $"))
    
    expenses = load_expenses_from_disk(filename)
    if expenses:
        print(f" Loaded {len(expenses)} existing records from disk.")
    
    while True:
        print("\n1. Add Expense")
        print("2. View Summary & Budget Status")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            item = input("What did you buy? ")
            amount = float(input(f"How much did '{item}' cost? $"))
            category = input("Enter category (e.g., Food, Transport): ").strip().capitalize()
            
            expense_record = {
                "item": item,
                "amount": amount,
                "category": category
            }
            expenses.append(expense_record)
            save_expense_to_disk(filename, item, amount, category)
            print(f"Logged and Saved: ${amount:.2f} for {item} ({category})")
            
        elif choice == "2":
            if not expenses:
                print("\nNo expenses recorded yet!")
                print(f"Remaining Budget: ${budget:.2f}")
                continue
                
            print("\n--- Spending Summary ---")
            total_spent = 0
            
            for exp in expenses:
                print(f"- {exp['item']} ({exp['category']}): ${exp['amount']:.2f}")
                total_spent += exp['amount']
            
            remaining = budget - total_spent
            print("-" * 24)
            print(f"Total Spent: ${total_spent:.2f}")
            print(f"Remaining Budget: ${remaining:.2f}")
            
            if remaining < 0:
                print("Alert: You have exceeded your budget limits!")
                
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == '__main__':
    main()