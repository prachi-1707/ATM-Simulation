balance=1000
transactions=[]

def display_balance():
    print("Your current balance is=", balance)

def deposit_money():
    global balance
    amount=float(input("Enter amount to deposit in your account:"))
    if amount > 0:
        balance+=amount
        transactions.append(f"Deposit:{amount}")
        print("Amount deposited successfully.")
    else:
        print("INVALID AMOUNT")

def withdraw_money():
    global balance
    amount=float(input("Enter the amount to be withdraw:"))
    if amount <=0:
        print("INVALID AMOUNT")
    elif amount> balance:
        print("Unsufficient balance")
    else:
        print("Please collect your cash")
        print("THANK YOU")
         
def show_statement():
    if len(transactions)==0:
        print("No transaction yet")
    else:
        print("\nTransaction History:")
        for t in transactions:
            print(t)
while True:
    print("MENU")
    print("1.Display Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Statement")
    print("Exit")

    choice=input("Enter your choice")

    if choice=='1':
        display_balance()
    elif choice=='2':
        deposit_money()
    elif choice=='3':
        withdraw_money()
    elif choice=='4':
        show_statement()
    elif choice=='5':
        print("Thank you for using ATM")
        break
    else:
        print("Invalid choice. Please try again")