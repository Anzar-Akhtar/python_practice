
accounts = []


# CREATE ACCOUNT
def create_acc():
    print("\n==== CREATE ACCOUNT ====\n")

    acc_no = int(input("Enter Your Account No.: "))

    # Check duplicate account number
    for account in accounts:
        if account["acc_no"] == acc_no:
            print("Account Already Exists!")
            return

    name = input("Enter Your Name: ")

    if not name.strip() or name.isdigit():
        print("Invalid Name!")
        return

    age = int(input("Enter Your Age: "))

    if age <= 0:
        print("Invalid Age!")
        return

    acc_type = input("Enter Account Type (Saving/Current): ")

    if acc_type.lower() not in ["saving", "current"]:
        print("Invalid Account Type!")
        return

    balance = float(input("Enter Balance: "))

    if balance < 0:
        print("Balance Cannot Be Negative!")
        return

    account = {
        "acc_no": acc_no,
        "name": name,
        "age": age,
        "acc_type": acc_type.capitalize(),
        "balance": balance
    }

    accounts.append(account)

    print("\n==== ACCOUNT ADDED SUCCESSFULLY ====\n")


# VIEW ALL ACCOUNTS
def view_all_acc():
    print("\n==== VIEW ALL ACCOUNTS ====\n")

    if len(accounts) == 0:
        print("No Accounts Available!")

    else:
        for account in accounts:
            print("--------------------------")
            print("Account No.:", account["acc_no"])
            print("Name:", account["name"])
            print("Age:", account["age"])
            print("Account Type:", account["acc_type"])
            print("Balance:", account["balance"])


# SEARCH ACCOUNT
def search_acc():
    print("\n==== SEARCH YOUR ACCOUNT ====\n")

    if len(accounts) == 0:
        print("No Accounts Available!")
        return

    search_acc_no = int(input("Enter Your Account No.: "))

    for account in accounts:
        if search_acc_no == account["acc_no"]:

            print("\nAccount Found!")
            print("Account No.:", account["acc_no"])
            print("Name:", account["name"])
            print("Age:", account["age"])
            print("Account Type:", account["acc_type"])
            print("Balance:", account["balance"])

            return

    print("Account Not Found!")


# DEPOSIT MONEY
def deposit_money():
    print("\n==== DEPOSIT MONEY ====\n")

    if len(accounts) == 0:
        print("No Account Available!")
        return

    acc_no = int(input("Enter Your Account No.: "))

    for account in accounts:
        if acc_no == account["acc_no"]:

            mon_dep = float(input("Enter Money to Deposit: "))

            if mon_dep <= 0:
                print("Deposit Amount Must Be Greater Than Zero!")

            else:
                account["balance"] += mon_dep

                print("\n==== MONEY DEPOSITED SUCCESSFULLY ====\n")
                print("Updated Balance:", account["balance"])

            return

    print("Account Not Found!")


# WITHDRAW MONEY
def withdrawl_money():
    print("\n==== WITHDRAW MONEY ====\n")

    if len(accounts) == 0:
        print("No Account Available!")
        return

    acc_no = int(input("Enter Your Account No.: "))

    for account in accounts:
        if acc_no == account["acc_no"]:

            with_mon = float(input("Enter Amount to Withdraw: "))

            if with_mon <= 0:
                print("Withdrawal Amount Must Be Greater Than Zero!")

            elif with_mon > account["balance"]:
                print("Insufficient Balance!")

            else:
                account["balance"] -= with_mon

                print("\n==== AMOUNT WITHDRAWN SUCCESSFULLY ====\n")
                print("Remaining Balance:", account["balance"])

            return

    print("Account Not Found!")


# CHECK BALANCE
def check_bal():
    print("\n==== CHECK BALANCE ====\n")

    if len(accounts) == 0:
        print("No Account Available!")
        return

    search_bal = int(input("Enter Your Account No.: "))

    for account in accounts:
        if search_bal == account["acc_no"]:

            print("\nAccount No.:", account["acc_no"])
            print("Account Holder:", account["name"])
            print("Your Account Balance:", account["balance"])

            return

    print("Account Not Found!")


# UPDATE ACCOUNT
def update_acc():
    print("\n==== UPDATE ACCOUNT ====\n")

    if len(accounts) == 0:
        print("No Account Available!")
        return

    acc_no = int(input("Enter Your Account No.: "))

    for account in accounts:
        if acc_no == account["acc_no"]:

            new_name = input("Enter Your New Name: ")

            if not new_name.strip() or new_name.isdigit():
                print("Invalid Name!")
                return

            new_age = int(input("Enter Your New Age: "))

            if new_age <= 0:
                print("Invalid Age!")
                return

            new_acc_type = input("Enter New Account Type (Saving/Current): ")

            if new_acc_type.lower() not in ["saving", "current"]:
                print("Invalid Account Type!")
                return

            account["name"] = new_name
            account["age"] = new_age
            account["acc_type"] = new_acc_type.capitalize()

            print("\n==== ACCOUNT UPDATED SUCCESSFULLY ====\n")

            print("Account No.:", account["acc_no"])
            print("Updated Name:", account["name"])
            print("Updated Age:", account["age"])
            print("Updated Account Type:", account["acc_type"])
            print("Balance:", account["balance"])

            return

    print("Account Not Found!")


# DELETE ACCOUNT
def delete_acc():
    print("\n==== DELETE ACCOUNT ====\n")

    if len(accounts) == 0:
        print("No Accounts Available!")
        return

    acc_no = int(input("Enter Your Account No. to Delete: "))

    for account in accounts:
        if acc_no == account["acc_no"]:

            accounts.remove(account)

            print("\n==== ACCOUNT DELETED SUCCESSFULLY! ====\n")
            return

    print("Account Not Found!")


# MAIN MENU
while True:

    print("\n==== BANK ACCOUNT MANAGEMENT SYSTEM ====\n")

    print("1. Create Account")
    print("2. View All Accounts")
    print("3. Search Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Check Balance")
    print("7. Update Account")
    print("8. Delete Account")
    print("9. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        create_acc()

    elif choice == "2":
        view_all_acc()

    elif choice == "3":
        search_acc()

    elif choice == "4":
        deposit_money()

    elif choice == "5":
        withdrawl_money()

    elif choice == "6":
        check_bal()

    elif choice == "7":
        update_acc()

    elif choice == "8":
        delete_acc()

    elif choice == "9":
        print("\nThank You For Using Bank Management System!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")
