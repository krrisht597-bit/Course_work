class bankaccountexception(Exception):
    pass

def withdraw(amount):
    balance = 1000
    if amount > balance:
        raise bankaccountexception("Insufficient funds")
    else:
        balance -= amount
        return balance

print("withdrawal amount ")
try:
    new_balance = withdraw(10000)
    print("New balance:", new_balance)
except bankaccountexception as e:
    print("Error:", e)