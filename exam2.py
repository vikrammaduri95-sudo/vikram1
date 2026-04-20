import mysql.connector
db=mysql.connector.connect(
host="localhost",
user="root",
password="Test@1234",
database="bank_db"
)

cursor=db.cursor()

class Accounts:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

 #accounts=[]

def create_account():
    name = input ("Enter the name :")   
    balance = float(input ("Enter initial balance :"))
    # account.append(Account(name,balance))
    sql="insert into accounts (name,balance) values(%s,%s)"
    values=(name,balance)

    cursor.execute(sql,values)
    db.commit()



    print("Your account created sucessfully ! ")
   

def find_account(name,balance):
    sql="insert into accounts (name,balance) values(%s,%s)"
    values=(name,balance)

    cursor.execute(sql,values)
    db.commit()
    # for acc in accounts:
    #     if acc.name==name:
    #         return acc
    #     return None

def deposit():
    name=input("Enter your name :")
    balance = float(input("Enter the balance : "))
    acc=find_account(name,balance)

    sql="insert into accounts (name,balance) values(%s,%s)"
    values=(name,acc)

    cursor.execute(sql,values)
    db.commit()


    if acc:
        amount=float(input("Enter amout to deposite : "))
        acc.balance+=amount
        print("Deposited ! Your new balance is :",acc.balance)
    else:
        print("Account not found ?")

def withdraw():
    name=input("Enter your name :")
    acc=find_account(name)
      

    if acc:
        amount=float(input("Enter amout to be withdraw ?"))
        if acc.balance>=amount: 
            acc.balance-=amount
            print("Done Withdraw ! Your new balance is :",acc.balance)
        else:
            print("Insuficiant Balance ?")
    else:
         print("Account not found ?")

def view_accounts():
    print("===================")
    print("Name   -    Balance")
    print("===================")
    for acc in Accounts:
        print(acc.name," - ",acc.balance)
    print("===================")


while True:
    print("\n1.Create Account\n2.Deposite\n3.Withdraw\n4.View\n5.Exit")
    choice=input("Enter your Choice ? ")

    if choice=="1":
        create_account()
    elif choice=="2":
        deposit()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        view_accounts()
    elif choice=="5":
        break
    else:
        print("Enter only 1/2/3/4 or 5 for exit")