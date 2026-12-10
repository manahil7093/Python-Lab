from tabulate import tabulate
def main():
 
 transaction=[]
 transaction_type=("income","expense")
 category={"food","grocery","bills","travel","study_expense","salary","project","pocket money","other"}
 option=""
 while option!="0":
  print("")
  print(" MAIN MENU:")
  print("Enter 1 to add transaction details")
  print("Enter 2 to see transaction history")
  print("Enter 3 to check Balance")
  print("Enter 4 to see total income")
  print("Enter 5 to see total expense")
  print("Enter 6 to check expense by category")
  print("Enter 7 to view transaction history by type")
  print("Enter 0 to exit")

  option= (input("Enter option  "))
  match option:

   case"1":
    print("")
    print("Add Transaction:")   
    record=add_transaction(category,transaction_type)
    transaction.append(record)
   
   case "2":
    print("")
    print("Transaction History:")
    show_transaction(transaction)

   case "3":
    print("")
    total_expense, total_income , balance = cal_balance(transaction)
    print("Current Reamaining Balance:",balance)

   case "4":
    print("")
    total_expense, total_income , balance = cal_balance(transaction)
    print("Total income:", total_income)

   case "5":
    print("")
    total_expense, total_income , balance = cal_balance(transaction)
    print("Total expense :",total_expense)

   case "6":
    print("")
    print("categories :" , category)
    cat = input("Enter the category:   ")
    while cat not in category:
     print("Invalid Entry")
     cat=input("Enter the category:   ")
    expense = cat_expense(cat,transaction)
    print("Expense for", cat , ": ",expense)

   case "7":
    print("")
    typ = input("Enter type ( income / expense)")
    while typ not in transaction_type:
     print("INVALID ENTRY")
     typ = input("Enter type ( income / expense)")
    print("Transaction History of" , typ , ' : ')
    typ_transaction = type_transaction(typ,transaction) 
     




   
def add_transaction(category,transaction_type):
 
 record={}
 amount=int(input("Enter the amount: "))

 type= input("Enter the Type (income/expense)   ")
 while type not in transaction_type:
  print(" Invalid Entry !")
  type= input("Enter the Type (input/expense)   ")

 desp=input("Enter any description  ")
 print("Categories", category)
 cate=input("Enter category from above category ")
 if cate == "other":
    detail= input("Enter details of category")
 else:   
  while cate not in category:
   print("Invalid Entry") 
  
   
   cate=input("Enter category    ")

 record.update({"amount":amount, "type":type , "desp":desp,"category":cate})
 return(record)
 

def show_transaction(transaction):
 if not transaction:
  print("NO TRANSACTION")
  return
 print(tabulate(transaction, headers="keys", tablefmt="rounded_grid"))

def cal_balance(transaction):
 balance=0
 for record in transaction:
     if record["type"]=="income":
      balance=balance + record["amount"]
     elif record["type"]=="expense":
      balance = balance - record["amount"]
 

 total_income = 0
 for record in transaction:
    if record["type"]=="income":
     total_income = total_income + record["amount"]

    
 total_expense=0
 for record in transaction:
  if record["type"]=="expense":
     total_expense = total_expense + record["amount"]
 return total_expense, total_income , balance

def cat_expense(cat,transaction):
 expense=0
 for record in transaction:
  if record["category"]==cat and record["type"]=="expense":
    expense = expense + record["amount"]
 return expense
    
def type_transaction(typ,transaction):
 for record in transaction:
  if record["type"]==typ:
   print(record)
   

 
main()