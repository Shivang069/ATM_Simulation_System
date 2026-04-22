import utils

def deposit():
    deposit_amount = abs(int(input("Enter The Amount To be Deposited :: ")))
    print(deposit_amount,"Has been Deposited")
    utils.Balance+=deposit_amount
    utils.Bank_statement.append(f'Deposited Amount : {deposit_amount}, Balance : {utils.Balance}')
    