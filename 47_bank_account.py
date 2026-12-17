# Bank Account

class Account:
    def __init__(self): self.__balance=0
    def deposit(self,amount):
        if amount>0: self.__balance+=amount
    def balance(self): return self.__balance
a=Account()
a.deposit(100)
print(a.balance())
