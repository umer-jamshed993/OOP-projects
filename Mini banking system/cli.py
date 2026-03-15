from src.bank_system import Bank, SavingsAccount, CurrentAccount

bank = Bank()

while True:

    print("\n--- Mini Banking System ---")
    print("1. Open Savings Account")
    print("2. Open Current Account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Transfer")
    print("6. Statement")
    print("7. Exit")

    choice = input("Choose option: ")

    try:

        if choice == "1":

            acc_id = input("Account ID: ")
            owner = input("Owner Name: ")

            acc = SavingsAccount(acc_id, owner)

            bank.open_account(acc)

            print("Savings account created")

        elif choice == "2":

            acc_id = input("Account ID: ")
            owner = input("Owner Name: ")

            acc = CurrentAccount(acc_id, owner)

            bank.open_account(acc)

            print("Current account created")

        elif choice == "3":

            acc_id = input("Account ID: ")
            amount = float(input("Amount: "))

            acc = bank.get_account(acc_id)

            acc.deposit(amount)

            print("Deposit successful")

        elif choice == "4":

            acc_id = input("Account ID: ")
            amount = float(input("Amount: "))

            acc = bank.get_account(acc_id)

            acc.withdraw(amount)

            print("Withdraw successful")

        elif choice == "5":

            a1 = input("From account: ")
            a2 = input("To account: ")

            amount = float(input("Amount: "))

            bank.transfer(a1, a2, amount)

            print("Transfer successful")

        elif choice == "6":

            acc_id = input("Account ID: ")

            acc = bank.get_account(acc_id)

            for t in acc.statement():
                print(t)

        elif choice == "7":

            break

    except Exception as e:
        print("Error:", e)