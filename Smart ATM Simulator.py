print("*" * 50)
print("Smart ATM Simulator")
print("*" * 50)

PIN = 1234
balance = 150000

try:
    PinInput = int(input("Please! Enter the PIN Number: "))

    if PinInput == PIN:
        try:
            SelectionProcess = int(input("\n1. Cash Withdrawal\n2. Balance Check\nPlease! Choose: "))
        except ValueError:
            print("Please enter numbers only.")    
        if SelectionProcess == 1:
            Withdraw = int(input("\nPlease! Enter the Number you want to withdraw: "))
            if Withdraw > balance:
                print("Sorry, your balance is insufficient.")
            elif (0 < Withdraw <= balance):
                print("=" * 50)
                print(f"\tHas been withdrawn {Withdraw} USD")
                balance -= Withdraw
                print(f"\tThe remaining balance is {balance} USD")
                print("=" * 50)
            else:
                print("You have entered a wrong amount")
        elif SelectionProcess == 2:
            print("=" * 50)
            print(f"Your current balance is {balance} USD")
            print("=" * 50)
    else:
        print("Incorrect PIN; the transaction was declined.")
except ValueError:
    print("Please enter numbers only.") 
