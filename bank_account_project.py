class BankAccount:
    def __init__(self, name, money):
        self.name = name
        self.balance = money

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Enter a positive amount.")

        self.balance = self.balance + amount
        print("Money deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Enter a positive amount.")

        if amount > self.balance:
            raise ValueError("Not enough balance.")

        self.balance = self.balance - amount
        print("Money withdrawn successfully.")

    def show_balance(self):
        print("Account owner:", self.name)
        print("Current balance:", self.balance)


if __name__ == "__main__":
    account = BankAccount("Ali", 5000)

    account.show_balance()

    account.deposit(1500)
    account.show_balance()

    account.withdraw(2000)
    account.show_balance()

    try:
        account.withdraw(10000)
    except ValueError as error:
        print("Error:", error)

    try:
        account.balance = -100
    except ValueError as error:
        print("Error:", error)
