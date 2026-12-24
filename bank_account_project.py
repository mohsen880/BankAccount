# محسن
# فردوسی
class BankAccount:
    

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self._balance = 0
        self._history = []
        self.is_active = True
        self.balance = balance  # اعتبارسنجی از طریق setter
        self.is_active = is_active

    @property
    def balance(self):
        """دریافت موجودی حساب."""
        return self._balance

    @balance.setter
    def balance(self, value):
        """تنظیم موجودی با بررسی منفی نبودن و فعال بودن حساب."""
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        if hasattr(self, "is_active") and not self.is_active:
            raise ValueError("حساب مسدود است")
        self._balance = value

    @property
    def history(self):
        """برگرداندن کپی تاریخچه برای جلوگیری از تغییر بیرونی."""
        return self._history.copy()

    def deposit(self, amount):
        """واریز مبلغ مثبت و ثبت تراکنش موفق."""
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        """برداشت مبلغ مثبت، در صورت کافی بودن موجودی."""
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        """غیرفعال کردن حساب."""
        self.is_active = False

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(
            f"{self.owner} & {other.owner}",
            self.balance + other.balance
        )

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance != 0


def main():
    print("=== ساخت حساب و نمایش اطلاعات ===")
    account = BankAccount("Ali", 5000)
    print(account)
    print("repr:", repr(account))

    print("\n=== واریز، برداشت و تاریخچه ===")
    account.deposit(2000)
    account.withdraw(1000)
    print("History:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("تراکنش اول:", account[0])

    print("\n=== بررسی موجودی منفی ===")
    try:
        account.balance = -500
    except ValueError as error:
        print("خطا:", error)

    print("\n=== حساب دوم و مقایسه ===")
    acc2 = BankAccount("Reza", 3000)
    print("برابری:", account == acc2)
    print("حساب اول کمتر از دوم است؟:", account < acc2)
    print("حساب اول بیشتر از دوم است؟:", account > acc2)

    print("\n=== جمع دو حساب ===")
    acc3 = account + acc2
    print(acc3)
    print("repr حساب جدید:", repr(acc3))

    print("\n=== افزایش موجودی با += ===")
    account += 1000
    print(account)
    print("History:", account.history)

    print("\n=== تبدیل نوع و وضعیت منطقی ===")
    print("موجودی به صورت float:", float(account))
    if account:
        print("حساب فعال است و موجودی دارد.")
    else:
        print("حساب غیرفعال است یا موجودی ندارد.")

    print("\n=== بستن حساب و آزمایش محدودیت ===")
    account.close_account()
    try:
        account.deposit(500)
    except ValueError as error:
        print("خطا پس از بستن حساب:", error)
    print("وضعیت منطقی حساب بسته:", bool(account))


if __name__ == "__main__":
    main()
