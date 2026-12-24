class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self._balance = balance
    
    @property
    def balance(self):
        return self._balance
    
    def deposit(self,amount):
        if amount > 0:
            self._balance+=amount
            print("Deposited: ",amount)
        else:
            print("Invalid amount")
    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self._balance:
            print("Insufficient balance")
        else:
            self._balance-=amount
            print("Withdrawn: ",amount)
    def display_balance(self):
        print("Account holder: ",self.name)
        print("Current balance: ",self.balance)

account = BankAccount("Rahul",5000)
account.deposit(2000)
account.withdraw(1000)
account.display_balance()
