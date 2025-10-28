# core modules
# import sys

# # local modules
# from .utils.path_utils import BASE_DIR

# # path pointers
# sys.path.append(BASE_DIR)

# local module
from finance_tracker.models.user import Users


def signup():
    user_name=input('Enter username:')
    password=input('Enter password:')
    current_savings=int(input('Enter current savings in rupees(Rs.):'))
    new_user=Users(user_name,password,current_savings)
    print('\n')
    print('Sign up successful. Please login with your account')

def login():
    user_name=input('Enter username:')
    password=input('Enter password:')
    return Users.validate_user(user_name,password)