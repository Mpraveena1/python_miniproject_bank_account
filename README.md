

#  Bank Account System (Python OOP)

A simple **Banking System

# Features

  - **BankAccount (Base Class)**
    - Deposit and Withdraw functionality.
  - **SavingsAccount (Subclass)**
    - Add 5% interest to the current balance.
  - **CurrentAccount (Subclass)**
    - Allows overdraft up to a default limit of 5000.
  - Demonstrates polymorphism by overriding the `withdraw()` method.

# Classes Overview

   - `BankAccount`: Base class with common features.
   - `SavingsAccount`: Inherits from `BankAccount` and adds interest.
   - `CurrentAccount`: Inherits from `BankAccount` and supports overdraft.

## output

## Savings Account
Deposited: 500, Balance: 1500
Interest added: 75.0, Balance: 1575.0
Withdrew: 300, Balance: 1275.0

## Current Account
Deposited: 1000, Balance: 3000
Withdrew: 2500, Balance: 500
Withdrawal denied! Overdraft limit exceeded.
