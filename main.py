
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Гроші додано!")
        else:
            print("Неправильна сума!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Гроші знято!")
        else:
            print("Недостатньо коштів!")


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)
        print("Рахунок створено!")

    def show_accounts(self):
        for account in self.accounts:
            print(account.owner, "-", account.balance, "грн")


bank = Bank()

account1 = BankAccount("Олег", 1000)
account2 = BankAccount("Іван", 500)

bank.add_account(account1)
bank.add_account(account2)

account1.deposit(200)
account2.withdraw(100)

print("\nРахунки:")
bank.show_accounts()
