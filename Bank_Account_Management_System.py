class Bank_account:
    def __init__(self, name, address, mobile, email, balance):
        self.name = name
        self.address = address
        self.mobile = mobile
        self.email = email
        self.balance = float(balance)


Account = []


def create():
    name = input("Enter your Name: ")
    address = input("Enter your Address: ")
    mobile = input("Enter your Mobile: ")
    email = input("Enter your Email: ")
    balance = input("Enter your Balance: ")

    Account.append(Bank_account(name, address, mobile, email, balance))
    print("Account Details added Successfully")


def view_account():
    name = input("Enter account holder name: ").strip().lower()

    for i in Account:
        if i.name == name.lower():
            print(i.name, "-", i.address, "-", i.mobile, "-", i.email, "-", i.balance)
            break 
    else:
        print("Account Not Found")


def update_account():
    name = input("Enter account holder name to update: ").strip().lower()

    for i in Account:
        if i.name.strip().lower() == name:
            print("Enter new details:")

            new_address = input("New Address: ")
            new_mobile = input("New Mobile: ")
            new_email = input("New Email: ")

            if new_address:
                i.address = new_address

            if new_mobile:
                i.mobile = new_mobile

            if new_email:
                i.email = new_email

            print("Account Updated Successfully")
            break

    else:
        print("Account Not Found")


def interst():
    name = input("Enter Your Name: ").strip().lower()

    for i in Account:
        if i.name.strip().lower() == name:
            print("Your Balance is", i.balance)

            interest = i.balance * 0.05
            print("Your Interest is", interest)

            total = i.balance + interest
            print("Total Amount is", total)
            break

    else:
        print("Account Not Found")


def delete_account():
    name = input("Enter account holder name: ").strip().lower()

    for i in Account:
        if i.name.strip().lower() == name:
            Account.remove(i)
            print("Account Deleted Successfully")
            break

    else:
        print("Account Not Found")


while True:
    print("\n1.Create Account")
    print("2.View Account")
    print("3.Update Account")
    print("4.Delete Account")
    print("5.Find Interest")
    print("6.Exit")

    choice = input("Enter Your Option: ")

    if choice == "1":
        create()

    elif choice == "2":
        view_account()

    elif choice == "3":
        update_account()

    elif choice == "4":
        delete_account()

    elif choice == "5":
        interst()

    elif choice == "6":
        break

    else:
        print("Enter Valid Option")