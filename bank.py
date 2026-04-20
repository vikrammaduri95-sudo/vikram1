class bank:
    def __init__(self,name,amount):
        self.name=name
        self.amount=amount

Accounts=[]
def open_ac():
    Name1=input("Enter your name")
    amt=float(input("Enter Opening amount"))
    Accounts.append(bank(Name1,amt))
    print(Name1,"Your Account Opened Successfully")

def deposite():
    vikram=input("Enter Your Name")
    for i in Accounts:
        if i.name==vikram:
            depo=float(input("Enter Deposite Amount"))
            i.amount+=depo
            print(depo,"Credited into Your Bank Account","Total Avaliable =",i.amount)
def withdraw():
    vinay=input("Enter Your Name")
    for i in Accounts:
        if i.name==vinay:
            debit=float(input("Enter Withdrawal Amount"))
            if debit<=i.amount or i.amount >=0:
                print("You cant withdraw Amount")
        else:
            i.amount-=debit
            print(debit,"From Your Bank Account",i.amount ,"avaliable")
            

def view():
    check=input("Enter Your name")
    for i in Accounts:
        if i.name==check:
            print(i.name,"-",i.amount)
while True:
    print("\n1.Create Account\n2.Deposite\n3.Withdraw\n4.Check \n5.exit")
    choice=input("Enter YOur Option")
    if choice=="1":
        open_ac()
    elif choice=="2":
        deposite()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        view()
    elif choice=="5":
        print("Thank You For Using Our Service")
        break   
    else:
        print("Invalid Option")
        
        


        