# =============================
# BANKING SYSTEM PROJECT
# =============================

import sqlite3
from datetime import datetime

# Database Connection
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_number INTEGER PRIMARY KEY,
    name TEXT,
    pin TEXT,
    balance REAL
)
""")

conn.commit()


# =============================
# CREATE ACCOUNT
# =============================
def create_account():
    print("\n----- CREATE ACCOUNT -----")

    acc_no = int(input("Enter Account Number: "))
    name = input("Enter Name: ")
    pin = input("Create 4-digit PIN: ")
    balance = float(input("Enter Initial Deposit: "))

    cursor.execute(
        "INSERT INTO accounts VALUES (?, ?, ?, ?)",
        (acc_no, name, pin, balance)
    )

    conn.commit()

    print(" Account Created Successfully!")


# =============================
# LOGIN
# =============================
def login():
    print("\n----- LOGIN -----")

    acc_no = int(input("Enter Account Number: "))
    pin = input("Enter PIN: ")

    cursor.execute(
        "SELECT * FROM accounts WHERE account_number=? AND pin=?",
        (acc_no, pin)
    )

    user = cursor.fetchone()

    if user:
        print(f"\n Welcome {user[1]}")
        banking_menu(acc_no)
    else:
        print(" Invalid Account Number or PIN")


# =============================
# DEPOSIT
# =============================
def deposit(acc_no):
    amount = float(input("Enter Amount to Deposit: "))

    cursor.execute(
        "UPDATE accounts SET balance = balance + ? WHERE account_number=?",
        (amount, acc_no)
    )

    conn.commit()

    print(" Amount Deposited Successfully!")


# =============================
# WITHDRAW
# =============================
def withdraw(acc_no):
    amount = float(input("Enter Amount to Withdraw: "))

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_number=?",
        (acc_no,)
    )

    balance = cursor.fetchone()[0]

    if amount > balance:
        print(" Insufficient Balance")
    else:
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_number=?",
            (amount, acc_no)
        )

        conn.commit()

        print("Withdrawal Successful!")


# =============================
# CHECK BALANCE
# =============================
def check_balance(acc_no):
    cursor.execute(
        "SELECT balance FROM accounts WHERE account_number=?",
        (acc_no,)
    )

    balance = cursor.fetchone()[0]

    print(f"💰 Current Balance: ₹{balance}")


# =============================
# ACCOUNT DETAILS
# =============================
def account_details(acc_no):
    cursor.execute(
        "SELECT * FROM accounts WHERE account_number=?",
        (acc_no,)
    )

    user = cursor.fetchone()

    print("\n----- ACCOUNT DETAILS -----")
    print("Account Number :", user[0])
    print("Name           :", user[1])
    print("Balance        :", user[3])


# =============================
# BANKING MENU
# =============================
def banking_menu(acc_no):

    while True:
        print("""
===== BANK MENU =====
1. Deposit
2. Withdraw
3. Check Balance
4. Account Details
5. Logout
""")

        choice = input("Enter Choice: ")

        if choice == "1":
            deposit(acc_no)

        elif choice == "2":
            withdraw(acc_no)

        elif choice == "3":
            check_balance(acc_no)

        elif choice == "4":
            account_details(acc_no)

        elif choice == "5":
            print(" Logged Out")
            break

        else:
            print(" Invalid Choice")


# =============================
# MAIN MENU
# =============================
while True:

    print("""
========= BANKING SYSTEM =========
1. Create Account
2. Login
3. Exit
""")

    choice = input("Enter Choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        login()

    elif choice == "3":
        print(" Thank You for Using Banking System")
        break

    else:
        print(" Invalid Choice")


# Close Database
conn.close()