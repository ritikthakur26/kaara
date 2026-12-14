class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = amount
            print("Amount deposited:", amount)

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


account = BankAccount(10000)

account.deposit(5000)   
account.withdraw(2000)

print("Balance:", account.get_balance())




