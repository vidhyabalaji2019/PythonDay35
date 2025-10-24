# Global variable to track total transactions
total_transactions = 0


class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        global total_transactions
        if amount > 0:
            self.balance += amount
            total_transactions += 1
            print(f"{self.name} deposited ₹{amount}. New balance: ₹{self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        global total_transactions

        # Inner function to check if withdrawal is possible
        def can_withdraw():
            return self.balance >= amount

        # Lambda for transaction fee (2%)
        transaction_fee = (lambda amt: amt * 0.02)(amount)

        if can_withdraw():
            total_deduction = amount + transaction_fee
            if total_deduction <= self.balance:
                self.balance -= total_deduction
                total_transactions += 1
                print(f"{self.name} withdrew ₹{amount} (Fee: ₹{transaction_fee:.2f}). New balance: ₹{self.balance:.2f}")
            else:
                print("Insufficient balance after applying transaction fee.")
        else:
            print("Withdrawal denied: Insufficient funds.")

    def get_balance(self):
        print(f"{self.name}'s current balance: ₹{self.balance:.2f}")
        return self.balance


# --- First-Class Function Example ---
def apply_interest(balance, interest_function):
    """Applies a given interest function to the balance."""
    return interest_function(balance)


# --------------------------
# Main Program Execution
# --------------------------
print("🏦 Welcome to Indian Bank!\n")

# Creating account objects
acc1 = BankAccount("Alice", 5000)
acc2 = BankAccount("Bob", 3000)

# Performing some transactions
acc1.deposit(2000)
acc2.withdraw(1000)
acc1.withdraw(1500)

# Checking balances
acc1.get_balance()
acc2.get_balance()

# Applying interest using a first-class function
interest_rate = lambda bal: bal * 0.05  # 5% interest
new_balance = apply_interest(acc1.get_balance(), interest_rate)
print(f"\nAfter 5% interest, Alice’s new balance would be: ₹{new_balance:.2f}")

# Display global total transactions
print(f"\nTotal Transactions Made: {total_transactions}")
