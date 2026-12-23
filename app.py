from datetime import datetime
from src.database import create_database, add_transaction, TransactionType, Category
from src.analyze import report_transaction

def get_user_choice(options):
    for index, option in enumerate(options, 1):
        print(f"{index}. {option.value}")
    
    while True:
        try:
            choice = int(input("Select an option (number): "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            else:
                print("Invalid number. Try again.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    create_database()
    
    while True:
        print("\n" + "="*30)
        print("  PERSONAL FINANCE TRACKER")
        print("="*30)
        print("1. Add a new transaction")
        print("2. View financial report")
        print("3. Exit")
        print("="*30)
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == "1":
            print("\n--- Add New Transaction ---")
            
            today = datetime.now().strftime('%Y-%m-%d')
            while True:
                date_input = input(f"Enter date (YYYY-MM-DD) [Default: {today}]: ")
                if not date_input:
                    date = today
                    break
                try:
                    datetime.strptime(date_input, '%Y-%m-%d')
                    date = date_input
                    break
                except ValueError:
                    print("Invalid date format! Please use YYYY-MM-DD (e.g., 2023-10-25).")

            print("\nType of transaction:")
            t_type = get_user_choice([TransactionType.INCOME, TransactionType.EXPENSE])

            if t_type == TransactionType.EXPENSE:
                print("\nCategory:")
                category = get_user_choice(list(Category))
                category_value = category.value
            else:
                category_value = "Salary"
            
            while True:
                try:
                    amount = float(input("\nEnter amount: "))
                    if amount > 0:
                        break
                    else:
                        print("Amount must be greater than zero.")
                except ValueError:
                    print("Invalid amount. Please enter a number.")
            
            description = input("Description (optional): ")
            
            add_transaction(
                type=t_type.value,
                date=date,
                category=category_value,
                amount=amount,
                description=description
            )
            print("\nTransaction added successfully!")
            
        elif choice == "2":
            print("\n--- Financial Report ---")
            report_transaction()
            
        elif choice == "3":
            print("\nGoodbye! Keep tracking your finances!")
            break
            
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()