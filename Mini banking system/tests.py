import unittest
from src.bank_system import Bank, SavingsAccount, CurrentAccount


class TestBank(unittest.TestCase):

    def setUp(self):

        self.bank = Bank()

        self.s1 = SavingsAccount("S1", "Ali")
        self.c1 = CurrentAccount("C1", "Ahmed", 1000)

        self.bank.open_account(self.s1)
        self.bank.open_account(self.c1)

    def test_deposit(self):

        self.s1.deposit(1000)

        self.assertEqual(self.s1.get_balance(), 1000)

    def test_savings_overdraft(self):

        self.s1.deposit(500)

        with self.assertRaises(ValueError):
            self.s1.withdraw(600)

    def test_current_overdraft_allowed(self):

        self.c1.withdraw(500)

        self.assertEqual(self.c1.get_balance(), -500)

    def test_overdraft_exceeded(self):

        with self.assertRaises(ValueError):
            self.c1.withdraw(2000)

    def test_transfer(self):

        self.s1.deposit(1000)

        self.bank.transfer("S1", "C1", 500)

        self.assertEqual(self.s1.get_balance(), 500)

    def test_transfer_atomic(self):

        with self.assertRaises(ValueError):
            self.bank.transfer("S1", "C1", 500)

    def test_account_unique(self):

        with self.assertRaises(ValueError):
            self.bank.open_account(self.s1)

    def test_statement_record(self):

        self.s1.deposit(100)

        self.assertEqual(len(self.s1.statement()), 1)

    def test_multiple_transactions(self):

        self.s1.deposit(100)
        self.s1.deposit(200)

        self.assertEqual(len(self.s1.statement()), 2)

    def test_get_account(self):

        acc = self.bank.get_account("S1")

        self.assertEqual(acc.owner, "Ali")


if __name__ == "__main__":
    unittest.main()