from utils import transaction, balance
import deposit
import withdrawl

def main():
    print('Welcome to the Money Hole! Feed me your hard-earned cash.')
    while True:
        print('Select your choice : ')
        print('1. Deposit')
        print('2. Withdraw')
        print('3. Check Balance')
        print('4. Transaction History')
        print('5. Exit')
    
        choice = input('Enter your choice : ')
        if choice.isdigit():
            choice = int(choice)

            if choice == 1:
                amount = int(input('Enter the amount to deposit : '))
                if amount <= 0:
                    print("Nice try! You can't deposit imaginary money.")
                else:
                    deposit.deposit(amount)

            elif choice == 2:
                amount = int(input('Enter the amount to withdraw : '))
                if amount <= 0:
                    print('Negative money? What is this, a black hole?')
                else:
                    withdrawl.withdraw(amount)
        
            elif choice == 3:
                print(f"You have {balance} left. Use it wisely... or don't!")

            elif choice == 4:
                print('Transaction History:')
                for time, amount in transaction.items():
                    print(f'{time}: {amount}')

            elif choice == 5:
                print("Don't spend it all in one place... or do, I'm just a machine. Bye!")
                break

            else:
                print("That's not an option. Are you okay?")
        else:
            print("Letters aren't numbers. Math is hard, I get it.")

main()