# 🏦 Banking Application

## 📌 Overview

A console-based **Banking Application** developed using **Python and Object-Oriented Programming (OOP)**.

The application manages customer accounts, deposits, withdrawals, balance checking, money transfers, account listing, total bank balance, and richest customer identification.

Account details are stored using **Python dictionaries** as required.

---

## 🎯 Project Objectives

The application provides:

* 🆕 Account creation
* 💰 Deposit management
* 💸 Withdrawal management
* 💳 Balance checking
* 🔄 Money transfer between accounts
* 📋 Display of all accounts
* 🏦 Total money stored in the bank
* 👑 Identification of the richest customer
* 🛡️ Input and transaction validation

---

## 🛠️ Tech Stack

| Component                | Technology                  |
| ------------------------ | --------------------------- |
| 🐍 Language              | Python 3                    |
| 🧩 Programming Paradigm  | Object-Oriented Programming |
| 🗃️ Data Storage         | Python Dictionary           |
| 💻 Interface             | Console / CLI               |
| 📦 External Dependencies | None                        |

---

## 🏗️ Class Design

### 🏦 `Bank`

The `Bank` class manages all customer accounts and banking operations.

**Main Attribute:**

```text
accounts
```

Account details are stored in a dictionary using the account number as the key.

### Account Structure

```python
{
    "account_number": "1001",
    "name": "Rahul",
    "balance": 50000
}
```

---

## ⚙️ Core Methods

### 🆕 `create_account()`

Creates a new customer account.

Validations:

* Prevents duplicate account numbers
* Prevents negative initial balance

---

### 💰 `deposit()`

Adds money to an account.

Validation:

```text
Deposit Amount > 0
```

---

### 💸 `withdraw()`

Withdraws money from an account.

Validations:

* Account must exist
* Amount must be positive
* Withdrawal cannot exceed available balance

---

### 💳 `check_balance()`

Displays:

```text
Account Number
Customer Name
Current Balance
```

---

### 🔄 `transfer_money()`

Transfers money between two accounts.

The transaction updates both accounts:

```text
Sender Balance   = Sender Balance - Amount
Receiver Balance = Receiver Balance + Amount
```

Validations include:

* Sender account exists
* Receiver account exists
* Sender and receiver are different
* Transfer amount is positive
* Sender has sufficient balance

---

### 📋 `show_all_accounts()`

Displays all registered accounts with their current balances.

---

### 🏦 `total_money()`

Calculates the total money stored across all customer accounts.

```text
Total Bank Money = Σ Account Balances
```

---

### 👑 `richest_customer()`

Identifies the customer with the highest account balance using Python's `max()` function.

---

## 🖥️ Application Menu

```text
========== BANKING APPLICATION ==========

1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Transfer Money
6. Show All Accounts
7. Exit

=========================================
```

---

## 🔄 Application Flow

```text
🏦 Start Application
        ↓
📋 Display Menu
        ↓
👤 Create Account
        ↓
💰 Deposit / 💸 Withdraw
        ↓
💳 Check Balance
        ↓
🔄 Transfer Money
        ↓
📋 Show All Accounts
        ↓
🏦 Calculate Total Bank Money
        ↓
👑 Find Richest Customer
        ↓
🚪 Exit
```

---

## 🧪 Sample Data

### 👤 Account 1

```text
Account Number: 1001
Name: Rahul
Initial Balance: ₹50,000
```

### 👤 Account 2

```text
Account Number: 1002
Name: Anjali
Initial Balance: ₹30,000
```

### 💰 Transactions

```text
Rahul deposits ₹10,000
Anjali withdraws ₹5,000
Rahul transfers ₹10,000 to Anjali
```

### 📊 Final Result

```text
Rahul  → ₹50,000
Anjali → ₹35,000

Total Money in Bank: ₹85,000

Richest Customer: Rahul
```

---

## 🛡️ Validation & Edge Cases

The application handles common banking edge cases:

| Scenario                   | Validation |
| -------------------------- | ---------- |
| 🔁 Duplicate Account       | Prevented  |
| ❌ Negative Initial Balance | Prevented  |
| ❌ Zero Deposit             | Prevented  |
| ❌ Negative Deposit         | Prevented  |
| ❌ Zero Withdrawal          | Prevented  |
| ❌ Negative Withdrawal      | Prevented  |
| 💸 Withdrawal > Balance    | Prevented  |
| 🔍 Invalid Account         | Handled    |
| 🔄 Same Sender & Receiver  | Prevented  |
| 💰 Transfer > Balance      | Prevented  |
| 🚫 Invalid Menu Option     | Handled    |
| 🏦 Empty Bank              | Handled    |

---

## 🧠 OOP Concepts Demonstrated

* 🧱 Classes & Objects
* 🔧 Constructor (`__init__`)
* 📦 Instance Attributes
* ⚙️ Instance Methods
* 🔒 Encapsulation
* 🤝 Object Interaction
* 🗃️ Dictionary-based Data Management
* 🔁 Control Flow
* 🛡️ Input Validation
* 📌 `if __name__ == "__main__":`

---

## 📂 Project Structure

```text
Banking-Application/
│
├── 🏦 Banking_Application.py
└── 📖 README.md
```

> **Note:** If your actual Python filename is different, update the execution command below to match the submitted filename.

---

## 🚀 How to Run

### 1️⃣ Check Python Installation

```bash
python --version
```

### 2️⃣ Run the Application

```bash
python Banking_Application.py
```

---

## 💻 Example Output

```text
----- All Accounts -----

Account: 1001 | Name: Rahul | Balance: ₹50000.0
Account: 1002 | Name: Anjali | Balance: ₹35000.0

Total Money in Bank: ₹85000.0

Richest Customer: Rahul (₹50000.0)
```

---

## 🔮 Future Enhancements

The application can be extended with:

* 🔐 PIN / Password Authentication
* 🗄️ MySQL Database Integration
* 📜 Transaction History
* 🧾 Account Statements
* 💳 Card Management
* 📱 Mobile / Web Interface
* 🔔 Transaction Notifications
* 📊 Banking Analytics
* 🔒 Secure Authentication



