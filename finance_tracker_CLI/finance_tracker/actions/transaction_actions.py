# core modules
# import sys

# # local modules
# from .utils.path_utils import BASE_DIR

# # path pointers
# sys.path.append(BASE_DIR)

# local modules
from finance_tracker.models.user import *

def new_transaction():
    try:
        amount=int(input('Enter amount:'))
        if amount<=0:
            raise ValueError('Amount cant be 0 or less.')
        type=input('Enter transaction type(income/expense):')
        type=type.lower()
        if type not in ['income','expense']:
            raise ValueError('Invalid transaction type')
        category=input(f'Enter category of {type}:')
        category=category.lower()
        transaction_report=Users.add_transaction(amount,type,category)
        print('\n')
        if transaction_report is not None:
            print(f'Transaction completed')
            print(f'Total savings:{transaction_report}')
        else:
            print('Transaction failed.Try again later...')
    except ValueError as e:
        print(e)

def financial_report():
    finance_report=Users.get_financial_report()
    if finance_report:
        print('Financial report:')
        print(f'Total savings:{finance_report[0]}')
        
        if not finance_report[1]:
            print('No transactions done yet')
        else:
            print('Detailed report:')
            for key,value in finance_report[1].items():
                print(f'\t{key}:{value}')
    else:
        print('Cant get financial report. Try again later')