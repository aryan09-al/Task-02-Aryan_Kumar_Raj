total=0
while True:
    expense=input("Enter The Expense( type quit to stop): ")
    
    if expense.lower() == "quit":
        break

    try:
        expense = int(expense)
        total +=expense
    except ValueError:
        print("Invalid input!=")    

print("total expense:", total )    
