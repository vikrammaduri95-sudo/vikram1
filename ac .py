class Bank:
    def __init__(self, name,Pan,Loc,balance):
        self.name = name
        self.Pan = Pan
        self.Balance = balance
        self.Loc = Loc

Account=[]

def open():
    Name=input("Enter Your Name: ")
    Pan=input("Enter Your Pan Card Number:")
    Loc=input("Enter Your Location:")
    # Account.append(Bank(Name,Pan,Loc,balance))
    balance=float(input("Enter the opening Deposit Amount: "))
    Account.append(Bank(Name,Pan,Loc,balance))
    print(Name,"Your Account Opened Successfully")

def view():
   name=input("Enter Your Name: ")
   pan=input("Enter Your Pan Card Number:")
   for i in Account:    
        if i.name ==name and i.Pan == pan:
            print("Name:",i.name)
            print("Pan Card Number:",i.Pan)
            print("Location:",i.Loc)
            print("Balance:",i.Balance)
        else:
            print("Account Not Found")

def deposite():
   name=input("Enter Your Name: ")
   pan=input("Enter Your Pan Card Number:")
   for i in Account:
        if i.name ==name and i.Pan == pan:
            amount=float(input("Enter the Deposite Amount: "))
            i.Balance+=amount
            print(amount,"Credited. Your Current Balance is",i.Balance)
        else:
            print("Account Not Found")

def withdraw():
    name=input("Enter Your Name: ")
    pan=input("Enter Your Pan Card Number:")
    for i in Account:
        if i.name ==name and i.Pan == pan:
            amount=float(input("Enter the Withdraw Amount: "))
            if amount>i.Balance:
                print("Insufficient Balance")
            else:
                i.Balance-=amount
                print(amount,"Debited. Your Current Balance is",i.Balance)
        else:
            print("Account Not Found")
    
def fd():
    name=input("Enter Your Name: ")
    for i in Account:
        if i.name ==name:
            amount=float(input("Enter the FD Amount: "))
            print("Your FD of",amount,"is Created Successfully")
        else:
            print("Account Not Found")

def interest():
    name=input("Enter Your Name: ")
    for i in Account:
        if i.name ==name:
            amount=float(input("Enter the Amount: "))
            # rate=float(input("Enter the Interest Rate:"))
            time=float(input("Enter the Time in Years:"))
            interest=amount*5*time/12/100
            print("Your Interest is",interest)
        else:
            print("Account Not Found")
while True:
    print("1. Open Account")
    print("2. View Account")
    print("3. Deposite")
    print("4. Withdraw")
    print("5. Fixed Deposit")
    print("6. Interest Calculation")
    print("7. Exit")
    choice=int(input("Enter Your Choice: "))
    if choice==1:
        open()
    elif choice==2:
        view()
    elif choice==3:
        deposite()
    elif choice==4:
        withdraw()
    elif choice==5:
        fd()
    elif choice==6:
        interest()
    elif choice==7:
        break
    else:
        print("Invalid Choice")