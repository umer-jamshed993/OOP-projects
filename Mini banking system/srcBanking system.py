from __future__ import annotations
from datetime import date
from typing import Dict, List, Tuple

Txn = Tuple[str, str, float, float]   # (date, type, amount, balance_after)


class Account:

    def __init__(self, account_id: str, owner: str):
        self.account_id = account_id
        self.owner = owner
        self.__balance: float = 0.0
        self._history: List[Txn] = []

    def _record(self, typ: str, amount: float) -> None:
        txn = (date.today().isoformat(), typ, amount, self.__balance)
        self._history.append(txn)

    def deposit(self, amount: float) -> None:

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        new_balance = self.get_balance() + amount
        self._set_balance(new_balance)
        self._record("DEPOSIT", amount)

    def get_balance(self) -> float:
        return self.__balance

    def _set_balance(self, new_balance: float) -> None:
        self.__balance = new_balance

    def withdraw(self, amount: float) -> None:
        raise NotImplementedError("Use subclass withdraw implementation")

    def transfer(self, to: "Account", amount: float) -> None:

        if self.account_id == to.account_id:
            raise ValueError("Cannot transfer to same account")

        if amount <= 0:
            raise ValueError("Transfer amount must be positive")

        # atomic transfer
        self.withdraw(amount)
        to.deposit(amount)

        self._record("TRANSFER_OUT", amount)
        to._record("TRANSFER_IN", amount)

    def statement(self) -> List[Txn]:
        return list(self._history)


class SavingsAccount(Account):

    def withdraw(self, amount: float) -> None:

        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")

        if self.get_balance() - amount < 0:
            raise ValueError("Savings account cannot overdraft")

        new_balance = self.get_balance() - amount
        self._set_balance(new_balance)

        self._record("WITHDRAW", amount)


class CurrentAccount(Account):

    def __init__(self, account_id: str, owner: str, overdraft_limit: float = 5000.0):
        super().__init__(account_id, owner)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:

        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")

        new_balance = self.get_balance() - amount

        if new_balance < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        self._set_balance(new_balance)

        self._record("WITHDRAW", amount)


class Bank:

    def __init__(self):
        self.accounts: Dict[str, Account] = {}

    def open_account(self, account: Account) -> None:

        if account.account_id in self.accounts:
            raise ValueError("Account ID already exists")

        self.accounts[account.account_id] = account

    def get_account(self, account_id: str) -> Account:

        if account_id not in self.accounts:
            raise KeyError("Account not found")

        return self.accounts[account_id]

    def transfer(self, from_id: str, to_id: str, amount: float) -> None:

        acc1 = self.get_account(from_id)
        acc2 = self.get_account(to_id)

        acc1.transfer(acc2, amount)