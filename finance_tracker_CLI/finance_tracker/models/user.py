# core modules
import json
# local modules
from finance_tracker.utils.path_utils import *


class Users:
    users=[]
    current_user={}

    def __init__(self,user_name,password,current_savings):
        self.new_user={
            'user_name':  user_name, 
            'password':password,
            'total_savings':current_savings,
            'categories':{}
        }
        Users.users.append(self.new_user)
    
    def __str__(self):
        return f"username:{self.new_user['user_name']}"

    def __repr__(self):
        pass       
    
    @classmethod
    def load_users(cls):
        if not os.path.exists(USERS_DATA_PATH):
            cls.users = []
            return 
        with open(USERS_DATA_PATH,'r') as f:
            try:
                cls.users = json.load(f)
            except json.JSONDecodeError:
                # File exists but is empty or invalid JSON
                cls.users = []

    @classmethod
    def save_users(cls):
        with open(USERS_DATA_PATH,'w') as f:
            json.dump(cls.users,f,indent=4)

    @classmethod
    def validate_user(cls,user_name,password):
        valid_user=False
        for user in cls.users:
            try:
                if user['user_name']==user_name and user['password']==password:
                    valid_user=True
                    cls.current_user=user
                    break
            except KeyError as e:
                valid_user=False
        if valid_user:
            return cls.current_user['user_name']
        else: 
            return None

    @staticmethod
    def update_users(user):
        if user['user_name']==Users.current_user['user_name']:
            return Users.current_user
        else:
            return user
       
    @classmethod
    def add_transaction(cls,amount,type,category):
        try:
            if type=='income':
                # updating total savings
                cls.current_user['total_savings']+=amount
                # updating that particular category
                if category in list(cls.current_user['categories'].keys()):
                    cls.current_user['categories'][category]+=amount
                else:
                    cls.current_user['categories'][category]=amount
            else:
                # validating current savings
                if cls.current_user['total_savings']<=0:
                    raise ValueError('You current savings is null. Cant deduct from null balance')
                # updating total savings
                cls.current_user['total_savings']-=amount
                # updating that particular category
                if category in list(cls.current_user['categories'].keys()):
                    cls.current_user['categories'][category]-=amount
                else:
                    cls.current_user['categories'][category]=amount
            cls.users=list(map(cls.update_users,cls.users))
        except KeyError:
            print('User is not logged in')
            return None
        except ValueError as e:
            print(e)
            return None
        except Exception as e:
            print('Unexpected error occurred',e)
            return None
        else:
            return cls.current_user['total_savings']
        
            
        
    @classmethod
    def get_financial_report(cls):
        try:
            return [cls.current_user['total_savings'],cls.current_user['categories']]
        except KeyError as e:
            print('User is not logged in')
            return None
        else:
            return 1
