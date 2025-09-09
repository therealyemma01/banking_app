#This is a banking program that has a deposit, withdrawal and displaying balance

def show_balance(balance):
    print(f'Your balance is ${balance:.2f}')


def deposit():
    amount = float(input("Enter the amount to be deposited: "))
    if amount < 0:
        print("You cannot make a negative deposit")
        return 0
    else:
        return amount


def withdraw(balance):
    amount = float(input("Enter the amount to be withdrawn: "))

    if amount > balance:
        print("You do not have enough funds to withdraw")
        return 0
    elif amount < 0:
        print("The amount must be greater than 0")
        return 0
    else:
        return amount


def main():
    balance = 0
    isrunning = True

    while isrunning:
        print("\nBanking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            show_balance(balance)

        elif choice == "2":
            balance += deposit()

        elif choice == "3":
            balance -= withdraw(balance)

        elif choice == "4":
            print("Thank you! Have a nice day")
            isrunning = False

        else:
            print("This is an invalid choice")


if __name__ == "__main__":
    main()