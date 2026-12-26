#importing the Json module to store and retrieve the data
import json
#importing datetime module to work with dates and time
from datetime import datetime
print("===========PERSONAL EXPENSE TRACKER===========")
income=0
expenses=0
#retrive or reading data from the file using "Json.load"
def load_transactions():
    try:
        with open("transactions.json","r") as json_file:
            transactions=json.load(json_file)
            return transactions
   #handling errors when the file is not found and the data is stored 
# in a empty transactions list and that is be created when the file is not found
    except FileNotFoundError:
        transactions=[]
        return []
transactions=load_transactions()
#this function saves the complete transaction after addind and writing  json file using "Json.dump" 
def save_transactions(transactions):
    with open("transactions.json","w") as json_file:
        json.dump(transactions,json_file)
while True:
    print("..........Menu........\n" \
"1.ADD INCOME\n" 
"2.ADD EXPENSE\n" \
"3.VIEW TRANSACTIONS\n" \
"4.CALCULATE BALANCE\n" \
"5.DELETE TRANSACTIONS\n" \
"6.MONTHLY TRANSACTION SUMMARY\n" \
"7.EXIT")
    #if the user enter a text instead of number we use exception handling
    try:
        choice=int(input("Enter yor choice...."))
    except ValueError:
        print("Enter a valid number:")
        continue
    if choice == 1:
        print("ADD INCOME:")
        while True:
            name=input("income source=").strip() #strip() function is used to remove spaces
            if not name.strip():
                print("ENTER VALID INCOME SOURCE...")
            else:
                break
        while True:
            #handles non numeric input from the user
            try:
                amount=float(input("Enter Amount="))
                if amount > 0: 
                    break
                else:
                    print("Amount should be greater than zero...")
            except ValueError:
                print("Enter valid amount")
                #creating income dictionary and adding it to the list in Json file
        transactions.append({
            "type":"income",
            "name":name,
            "amount":amount, "date & time":datetime.now().strftime("%d-%m-%y %H:%M:%S")
        })
    elif choice == 2:
        print("ADD EXPENSE:")
        while True:
            name=input("Enter your Expenses  name =").strip()
            if not name.strip():
                print("ENTER VALID EXPENSE NAME...")
            else:
                break
        print(".....CATEGORY MENU....\n" \
        "1.FOOD\n" \
        "2.TRAVEL\n" \
        "3.SHOPPING\n" \
        "4.BILLS\n" \
        "5.EDUCATION\n" \
        "6.ENTERTAINMENT\n" \
        "7.OTHERS\n")
        while True:
            #HANDLING THE USER INPUT WHEN INPUT IS NON NUMERIC
            try:
                category_choice=int(input("...SELECT CATEGORY..."))
            except ValueError:
                print("Enter a Number:")
                continue
            if category_choice==1:
                category="food"
                break
            elif category_choice==2:
                category="travel"
                break
            elif category_choice==3:
                category="shopping"
                break
            elif category_choice==4:
                category="bills"
                break
            elif category_choice==5:
                category="education"
                break
            elif category_choice==6:
                category="entertainment"
                break
            elif category_choice==7:
                category="other"
                break    
            else:
                print("invaid choice.....")
                continue
            #TAKING THE EXPENSE AMOUNT AND VALIDATE IT
        while True:
            try:
                amount=float(input("Enter expense amount="))
                if amount > 0:
                
                    break
                else:
                    print("Amount should be greater than zero....")
            except ValueError:
                print("Enter valid amount:")
                #CREATING EXPENSE DICTIONARY  AND ADDING IT TO THE LIST IN jSON FILE
        transactions.append({
            "type":"expense","name":name,"amount":amount,"category":category,
            "date & time":datetime.now().strftime("%d-%m-%y %H:%M:%S")
        })
    elif choice==3 :
        print("VIEW TRANSACTIONS:")
 # CHECKING THE TRANSACTION IS EMPTY OR NOT
        if not transactions:
            print("NO TRANSACTIONS FOUND")
        else:
            for transaction in transactions:
                print('-----------------------------')
                print("Type:",transaction["type"])
                print("Name:",transaction["name"])
                print("Category:",transaction.get("category","not specified"))
                print("Amount:",transaction["amount"])
                print("date and time:",transaction["date & time"])
    elif choice==4:
        print("CALCULATE BALANCE:")
        total_income=0
        total_expenses=0
        for i in transactions:
            if i["type"]=="income" : # IF TRANSACTION TYPE IS INCOME THEN AMOUNT ADDED TO TOTAL INCOME
               total_income+=i["amount"]
            elif i["type"]=="expense": # IF THE TRANSACTION TYPE IS EXPENSE THEN AMOUNT ADDED TOTAL EXPENSE
                total_expenses+=i["amount"]
        print("TOTAL INCOME=",total_income)
        print("TOTAL EXPENSES=",total_expenses)
        balance=total_income-total_expenses   # CALCULATING BALANCE TOTAL INCOME - TOTAL EXPENSE
        print("Current balance =",balance)
    
    elif choice==5:
        print("DELETE TRANSACTIONS:")
        if not transactions: #CHECKING THE TRANSACTION IS EMPTY OR NOT
            print("NO TRANSACTIONS ARE FOUND")
        else:
       #DISPLAYING TRANSACTIONS WITH NUMBERS STARTING FROM 1     
            for number,transaction in enumerate(transactions,start=1):
                print(number,"=",transaction["name"],"-->",transaction["type"],"-->",transaction["amount"])
            try: #ASKING WHICH TRANSACTION USER WANTS TO DELETE
                user_number=int(input("...ENTER THE TRANSACTION NUMBER TO DELETE THE TRANSACTION..."))
                if user_number>=1 and user_number <=len(transactions): #CHECKING USER_NUMBER TRANSACTION IS EXIST OR NOT
                    deleted_transaction=transactions.pop(user_number-1)
                # DISPLAYING THE DELETED TRANSACTION
                    print(deleted_transaction["type"],"-->",deleted_transaction["name"], "of",deleted_transaction["amount"],"DELETED SUCESSFULLY")
                    #SAVING THE UPDATED TRANSACTION LIST IN  JSON FILE
                    save_transactions(transactions)
                else:
                    print("invalid transaction number...")
            except ValueError:
                print("Invalid input....")
    elif choice==6: # MONTHLY TRANSACTION SUMMARY
        months={
            "january":1,
            "february":2,
            "march":3,
            "april":4,
            "may":5,
            "june":6,
            "july":7,
            "august":8,
            "september":9,
            "october":10,
            "november":11,
            "december":12,
        }
        while True: # ASKING FOR  A VALID MONTH NAME FROM THE USER 
            try:
                user_month=input("ENTER MONTH ...").strip().lower()
                month_number=(months[user_month])
                break
            # HANDLES THE MONTH NAME UNTIL IT CORRECT
            except KeyError:
                print("ENTER MONTH NAME CORRECTLY...")
        while True:
            current_year=datetime.now().year
        # IT TAKES ONLY CURRENT YEAR NOT A PREVIOUS YEAR AND NOT A FUTURE YEAR   AND HANDLES NON NUMERIC INPUT
            try:
                user_year=int(input("ENTER THE YEAR="))
                if user_year>0 and user_year<=current_year:
                    break
                else:
                    print("INVALID NUMBER...")  
            except ValueError:
                print("ENTER THE YEAR CORRECTLY")
            
        monthly_expenses=0
        monthly_income=0
        category_expenses={}
        for transaction in transactions:
            transaction_date=datetime.strptime(transaction["date & time"],"%d-%m-%y %H:%M:%S")
            if transaction_date.month==month_number and transaction_date.year==user_year:
                if transaction["type"]=="expense":
                    monthly_expenses+=transaction["amount"]
                    category=transaction.get("category","Not specified")
                 # CREATING CATEGORY IF IT IS NOT EXIT ALREADY
                    if category not in category_expenses:       
                        category_expenses[category]=0
                    category_expenses[category]+=transaction["amount"] # ADDING CURRENT EXPENSES TO CATEGORY TOTAL
                elif transaction["type"]=="income":
                    monthly_income+=transaction["amount"] # CALCULATING MONTHLY INCOME AFTER ALL TRANSACTIONS
        monthly_savings=monthly_income-monthly_expenses
        # DISPLAYING MONTHLY EXPENSE TOTAL
        print(f"your {user_month} {user_year} expenses transactions are RS.{monthly_expenses}")
        if not category_expenses:
            print("No expenses found...")
        else:
            #DISPLAYING CATEGORY WISE EXPENSE TOTAL
            for category,amount in category_expenses.items():
                        print(category,"=",amount)
        #DISPLAYING MONTHLY INCOME..
        print(f"your {user_month} {user_year} income transactions are RS.{monthly_income}")
        #DISPLAYING MONTHLY SAVINGS
        print(f"your monthly savings are RS.{monthly_savings}")
    elif choice==7:
            print("EXIT")
            break
    else :
            print("INVALID CHOICE....")
    if choice == 1 or choice == 2:
            save_transactions(transactions)



        