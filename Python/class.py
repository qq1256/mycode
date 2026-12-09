class BankAccount:
    def __init__(self, name, balance = 0):
        self.__name = name
        self.__balance = balance
        self.__history = []
    def deposit(self, amount):
        self.type = 0
        self.amount = amount
        if amount > 0:
            self.__balance += amount
            BankAccount.get_history(self)
        else:
            print("No")
    def withdraw(self, amount):
        self.type = 1
        self.amount = amount
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            BankAccount.get_history(self)
        elif amount > self.__balance:
            print("You have no enough money")
        else:
            print("No")
    def get_balance(self):
        return self.__balance
    def get_history(self):
        if self.type == 0:
            self.__history.append(f"存入了{self.amount}")
        elif self.type == 1:
            self.__history.append(f"取出了{self.amount}")
        return self.__history
    
    def __str__(self):
        return f"{self.__name}的账户，余额：{self.__balance}元"


my_account = BankAccount("B")
my_account.deposit(100)
print(my_account.get_balance())
my_account.deposit(-10)
my_account.withdraw(50)
print(my_account.get_balance())
my_account.withdraw(10000)
print(my_account.get_balance())
my_account.withdraw(-10)
print(my_account.get_balance())
my_account.withdraw(40)
print(my_account.get_balance())

print(my_account)
a = my_account.get_history()
print(a)