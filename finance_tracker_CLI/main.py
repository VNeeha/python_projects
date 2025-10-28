# local modules
from finance_tracker.actions.user_actions import *
from finance_tracker.actions.transaction_actions import *
from finance_tracker.models.user import *

# loading existing users into the application
Users.load_users()
while True:
    choice=int(input('''

Press:
    1:Sign up
    2:login
    3:To exit
Enter choice:'''))
    if choice==1:
        print('\n')
        signup()
        
    elif choice==2:
        print('\n')
        user_name=login()
        print('\n')
        if user_name:
            print(f'Login succesful {user_name}.')
            while True:
                logged_in_choice=int(input(
'''

Press:
    1:Add transaction
    2:Financial report
    3.logout
    4:To exit
Enter choice:'''))


                if logged_in_choice==1:
                    print('\n')
                    new_transaction()
                    
                elif logged_in_choice==2:
                    print('\n')
                    financial_report()
                    
                elif logged_in_choice==3:
                    print('\n')
                    user_name=None
                    print('Logged out')
                    break
                elif logged_in_choice==4:
                    Users.save_users()
                    print('Exiting application...')
                    sys.exit(0)
                else:
                    print('\n')
                    print('Invalid choice! Try again..')
                    
        else:
            print('\n')
            print('Invalid username or password')
    elif choice==3:
        Users.save_users()
        print('Exiting application...')
        sys.exit(0)
    else:
        print('\n')
        print('Invalid choice! Try again..')
        



