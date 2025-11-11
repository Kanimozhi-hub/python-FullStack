class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print(f"My current balance is Rs.{self.balance}")
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposit is successful")
            self.check_balance()
        else:
            print("deposit amount must be greater than zero.")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount is must be greater than zero.")

        elif amount > self.balance:
            print("Insufficient balance")

        else:
            self.balance -= amount
            print(f"Rs.{amount} withdrawn successfully.")
            self.check_balance()

my_account = ATM(50000)

my_account.check_balance()
my_account.deposit(10000)
my_account.check_balance()
my_account.withdraw(20000)
my_account.check_balance()
my_account.withdraw(45000)
