class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, name, balance=0):

        if account_number in self.accounts:
            print("❌ Account number already exists.")
            return

        if balance < 0:
            print("❌ Initial balance cannot be negative.")
            return

        self.accounts[account_number] = {
            "account_number": account_number,
            "name": name,
            "balance": balance
        }

        print("✅ Account created successfully.")

    def deposit(self, account_number, amount):

        if account_number not in self.accounts:
            print("❌ Account not found.")
            return

        if amount <= 0:
            print("❌ Deposit amount must be positive.")
            return

        self.accounts[account_number]["balance"] += amount

        print("✅ Amount deposited successfully.")

    def withdraw(self, account_number, amount):

        if account_number not in self.accounts:
            print("❌ Account not found.")
            return

        if amount <= 0:
            print("❌ Withdrawal amount must be positive.")
            return

        balance = self.accounts[account_number]["balance"]

        if amount > balance:
            print("❌ Insufficient balance.")
            return

        self.accounts[account_number]["balance"] -= amount

        print("✅ Amount withdrawn successfully.")

    def check_balance(self, account_number):

        if account_number not in self.accounts:
            print("❌ Account not found.")
            return

        account = self.accounts[account_number]

        print("\n----- Account Details -----")
        print(f"Account Number: {account['account_number']}")
        print(f"Name: {account['name']}")
        print(f"Balance: ₹{account['balance']}")

    def transfer_money(
        self,
        sender_account,
        receiver_account,
        amount
    ):

        if sender_account not in self.accounts:
            print("❌ Sender account not found.")
            return

        if receiver_account not in self.accounts:
            print("❌ Receiver account not found.")
            return

        if sender_account == receiver_account:
            print(
                "❌ Sender and receiver cannot "
                "be the same account."
            )
            return

        if amount <= 0:
            print("❌ Transfer amount must be positive.")
            return

        sender_balance = self.accounts[
            sender_account
        ]["balance"]

        if amount > sender_balance:
            print("❌ Insufficient balance for transfer.")
            return

        self.accounts[sender_account]["balance"] -= amount
        self.accounts[receiver_account]["balance"] += amount

        print("✅ Money transferred successfully.")

    def show_all_accounts(self):

        if not self.accounts:
            print("❌ No accounts available.")
            return

        print("\n----- All Accounts -----")

        for account in self.accounts.values():
            print(
                f"Account: {account['account_number']} | "
                f"Name: {account['name']} | "
                f"Balance: ₹{account['balance']}"
            )

    def total_money(self):

        total = sum(
            account["balance"]
            for account in self.accounts.values()
        )

        print(f"\n🏦 Total Money in Bank: ₹{total}")

    def richest_customer(self):

        if not self.accounts:
            print("❌ No accounts available.")
            return

        richest = max(
            self.accounts.values(),
            key=lambda account: account["balance"]
        )

        print(
            f"👑 Richest Customer: {richest['name']} "
            f"(₹{richest['balance']})"
        )


def get_amount(message):
    """
    Safely accepts numeric input for money-related operations.
    """

    while True:

        try:
            amount = float(input(message))

            return amount

        except ValueError:
            print(
                "❌ Invalid input. "
                "Please enter a numeric amount."
            )


def main():

    bank = Bank()

    while True:

        print("\n========== 🏦 BANKING APPLICATION ==========")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transfer Money")
        print("6. Show All Accounts")
        print("7. Exit")
        print("============================================")

        choice = input("Enter your choice: ").strip()

        # -----------------------------------------
        # Create Account
        # -----------------------------------------

        if choice == "1":

            account_number = input(
                "Enter account number: "
            ).strip()

            name = input(
                "Enter customer name: "
            ).strip()

            if not account_number:
                print("❌ Account number cannot be empty.")
                continue

            if not name:
                print("❌ Customer name cannot be empty.")
                continue

            balance = get_amount(
                "Enter initial balance: ₹"
            )

            bank.create_account(
                account_number,
                name,
                balance
            )

        # -----------------------------------------
        # Deposit
        # -----------------------------------------

        elif choice == "2":

            account_number = input(
                "Enter account number: "
            ).strip()

            amount = get_amount(
                "Enter deposit amount: ₹"
            )

            bank.deposit(
                account_number,
                amount
            )

        # -----------------------------------------
        # Withdraw
        # -----------------------------------------

        elif choice == "3":

            account_number = input(
                "Enter account number: "
            ).strip()

            amount = get_amount(
                "Enter withdrawal amount: ₹"
            )

            bank.withdraw(
                account_number,
                amount
            )

        # -----------------------------------------
        # Check Balance
        # -----------------------------------------

        elif choice == "4":

            account_number = input(
                "Enter account number: "
            ).strip()

            bank.check_balance(
                account_number
            )

        # -----------------------------------------
        # Transfer Money
        # -----------------------------------------

        elif choice == "5":

            sender = input(
                "Enter sender account number: "
            ).strip()

            receiver = input(
                "Enter receiver account number: "
            ).strip()

            amount = get_amount(
                "Enter transfer amount: ₹"
            )

            bank.transfer_money(
                sender,
                receiver,
                amount
            )

        # -----------------------------------------
        # Show All Accounts
        # -----------------------------------------

        elif choice == "6":

            bank.show_all_accounts()
            bank.total_money()
            bank.richest_customer()

        # -----------------------------------------
        # Exit
        # -----------------------------------------

        elif choice == "7":

            print(
                "\n👋 Thank you for using "
                "the Banking Application!"
            )

            break

        # -----------------------------------------
        # Invalid Menu Choice
        # -----------------------------------------

        else:

            print(
                "❌ Invalid choice. "
                "Please select a number from 1 to 7."
            )


if __name__ == "__main__":
    main()