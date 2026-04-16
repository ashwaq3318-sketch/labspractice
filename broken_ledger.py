from decimal import Decimal, ROUND_HALF_UP

class Ledger:
    def __init__(self):
        self.balance = Decimal('0.00')

    def deposit(self, amount):
        self.balance += Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        print(f"Deposited:  | Balance: ")

    def withdraw(self, amount):
        amount = Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        if amount > self.balance:
            print("Insufficient funds!")
            return
        self.balance -= amount
        print(f"Withdrew:  | Balance: ")

    def get_balance(self):
        return self.balance

if __name__ == "__main__":
    ledger = Ledger()
    ledger.deposit(0.1)
    ledger.deposit(0.2)
    ledger.withdraw(0.3)
    print(f"Final balance: ")
    print("Expected: 0.00")
    if ledger.get_balance() == Decimal('0.00'):
        print("SUCCESS: No pennies lost!")
    else:
        print("FAIL: Floating point error!")
