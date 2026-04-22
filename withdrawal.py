import utils

def withdrawal():
    amount = int(input("Enter the Withdrawal Amount :: "))
    if amount <= utils.Balance:
        print("=======Withdrawal Successfull collect your Cash=======")
        utils.Balance-=amount
        utils.Bank_statement.append(f'Withdrawal : {amount}, Balance : {utils.Balance}')
    elif amount > utils.Balance:
        print("----Not Sufficient Amount-------")
        print("TRY AGAIN")
    
    
    
    
