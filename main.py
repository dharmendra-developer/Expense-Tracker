# Expense Tracker Project

expenses = [] # List of all expenses is form of dictionary


print("welcome to expense tracker: ")


while True:
    print("********** MENU ***********")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")
    
    
    choice = int(input(" Please Enter your choice (1-4): "))
    
    
    # Add Expense
    
    if(choice == 1):
        date = input("Enter the date (DD-MM-YYYY): ")
        category = input("Enter the category (e.g., Food, Transport, Entertainment, Books , Makeup ): ")
        amount = int(float(input("Enter the amount: ")))
        description = input("Enter the description (optional): ")
        
        expense = {
            
            
            "date": date,
            "category": category,
            "amount": amount,
            "description": description
        }
        
        expenses.append(expense)
        print(" \n Expense added successfully!")
        
        
    # View All Expenses
    
    
#     if(len(expenses) == 0):
#             print(" \n No expenses  (added) to display.")
            
# else:
#     print(" \n All Expenses:")
#     count = 1
#     for expense in expenses:
#         print(f" Expenses 01 {count} ---> {expense['date']}, {expense['category']}, {expense['amount']}, {expense['description']} ")
        
#         count += 1
    elif(choice == 2):
        if not expenses:
            print(" \n No expenses to display.")
        else:
            print(" \n All Expenses:")
            for i, expense in enumerate(expenses, start=1):
                print(f" \n {i}. Date: {expense['date']}, Category: {expense['category']}, Amount: {expense['amount']}, Description: {expense['description']}")
                
                
    # View Total Expenses
    elif(choice == 3):
        total_expenses = sum(expense['amount'] for expense in expenses)
        print(f" \n Total Expenses: {total_expenses}")
        
        
        
    # Exit
    elif(choice == 4):
        print(" \n Exiting the Expense Tracker. Goodbye!")
        break
    
    
    # Invalid Choice
    else:
        print(" \n Invalid choice. Please enter a number between 1 and 4.")
