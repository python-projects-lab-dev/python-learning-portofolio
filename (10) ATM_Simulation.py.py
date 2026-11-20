user = {'name':'konstantinos_Asimakos','pin':1234,'balance':3300}

def validate_pin(pin):
    if pin == user['pin']:
        return True
    else:
        return False

def pin_attempts(): 
    tries = 0
    while tries < 3:
        pin = int(input('Please enter your PIN :'))
        if validate_pin (pin):
            print('pin ok')
            return True            
        else:
            print('lncorrect PIN')
            tries = tries+1
    print('No more attempts.Your card has been locked')            
    return False

def validate_amount(amount):
    if amount <= user['balance']:
        return True
    else:
        return False

def withdrawal():
    while True:
        amount = int(input('Enter the withdrawal amount :'))
        if validate_amount(amount) :
            user ['balance'] = user ['balance'] - amount
            print(f"Your selected a withdrawal amount {amount}$")
            print(f"Your new balance is:{user['balance']}")
            print('')
            break
        else:
            print('Your balance is insufficient for this withdrawal')
                        
def deposit():
    while True:
        amount=int(input('Enter the deposit amount:'))
        if amount > 0:
            user['balance']=user['balance']+amount
            print(f"Your selected a deposit of {amount}$")
            print(f"Your new balance is :{user['balance']}$")
            print('')
            break
        else:
            print('The amount entered cannot be desposited')

def check_balance():
    print(f"Your current balance is : {user['balance']}")

def main_menu():
    print(f"Welcome Mr{user['name']}")
    print('Please select one of the following options')
    print("1 - Withdrawal")
    print("2 - Desposit") 
    print("3 - Balance inquiry")
    print("4 - Exit")
    
    query = int(input("Please select one of the 4 options: "))

    if query==1:
        withdrawal()
    elif query==2:
        deposit()
    elif query==3:
        check_balance()
    elif query==4:
        print('You selected Exit')
    else:
        print("\nPlease select an option from the main menu\n")
    
def start_menu():
    print("======Welcome to the bank ATM=====\n")
    if pin_attempts():
        main_menu()

start_menu()
