from utils import balance, transaction
import datetime as dt

def withdraw(amount):
    global balance
    if amount > balance[0]:
        print('Oof, your bank account is as empty as my soul. Transaction failed.')

    else:
        balance[0] -= amount
        transaction[dt.datetime.now()] = f'-{amount}'
        print(f"Treat yourself! You've got {amount} less now. Current balance: {balance}")