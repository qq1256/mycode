class BankAccount:
    def __init__(self, name, balance=0):
        self.__name = name
        self.__balance = balance
        self.__history = []

    def deposit(self, amount):
        if amount <= 0:
            print("No")
            return
        self.__balance += amount
        self.__history.append(f"存入了{amount}元")

    def withdraw(self, amount):
        if amount <= 0:
            print("No")
            return
        if amount > self.__balance:
            print("You have no enough money")
            return
        self.__balance -= amount
        self.__history.append(f"取出了{amount}元")

    def get_balance(self):
        return self.__balance

    def get_history(self):
        return self.__history

    def __str__(self):
        return f"{self.__name}的账户，余额：{self.__balance}元"