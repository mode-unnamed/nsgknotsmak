class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            print('сумма пополнения не должна быть меньше 0')
            return
        self.balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            print('нету такой суммы на счету')
            return
        if amount > self.balance:
            print('недостаточно средств')
            return
        self.balance -= amount
    def get_balance(self):
        return self.balance
account = BankAccount('халяльный', 100)
account.deposit(50)
account.withdraw(200)
account.withdraw(30)
print(account.get_balance())