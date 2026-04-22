import utils

def bank_stmnt():
    if len(utils.Bank_statement)==0:
        print("-----No Transaction Recorded------")
    else:
        print("----Transaction Record of Your HDFC Account-----")
        print(utils.Bank_statement)