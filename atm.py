class Transaction:
    def __init__(self, transaction_type, amount, balance):
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance = balance
        self.next = None

class TransactionHistory:
    def __init__(self):
        self.head = None
        self.balance = 0.0

    # Add transaction and update balance
    def add_transaction(self, transaction_type, amount):
        if transaction_type == "Deposit":
            self.balance += amount
        elif transaction_type == "Withdrawal":
            if amount > self.balance:
                print("❌ Insufficient balance. Transaction failed.")
                return
            self.balance -= amount

        new_node = Transaction(transaction_type, amount, self.balance)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print(f"✅ {transaction_type} of Rs.{amount} recorded.")
        print(f"💰 Current Balance: Rs.{self.balance}")

    # Show transaction history
    def show_history(self):
        if not self.head:
            print("No Transactions Found.")
            return

        print("\n--- 🧾 Transaction History ---")
        current = self.head
        count = 1
        while current:
            print(f"{count}. {current.transaction_type} of Rs.{current.amount} | Balance: Rs.{current.balance}")
            current = current.next
            count += 1
        print(f"🔎 Final Balance: Rs.{self.balance}")

# Main Program
hist = TransactionHistory()

while True:
    print("\n--------🏦 ATM Transaction Menu--------")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Transaction History")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        hist.add_transaction("Deposit", amount)
    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        hist.add_transaction("Withdrawal", amount)
    elif choice == "3":
        hist.show_history()
    elif choice == "4":
        print("👋 Exiting... Thank you for using ATM!")
        break
    else:
        print("❗ Invalid choice. Please select 1 / 2 / 3 / 4")
