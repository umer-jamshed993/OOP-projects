import unittest
from src.cart_system import *


class TestCart(unittest.TestCase):

    def setUp(self):

        self.p1 = Product("1", "Laptop", 1000)

        self.p2 = Product("2", "Mouse", 100)

        self.cart = ShoppingCart(NoDiscount())


    def test_add_item(self):

        self.cart.add(self.p1, 1)

        self.assertEqual(self.cart.subtotal(), 1000)


    def test_add_multiple_qty(self):

        self.cart.add(self.p2, 2)

        self.assertEqual(self.cart.subtotal(), 200)


    def test_remove_item(self):

        self.cart.add(self.p1)

        self.cart.remove("1")

        self.assertEqual(self.cart.subtotal(), 0)


    def test_percentage_discount(self):

        cart = ShoppingCart(PercentageDiscount(10))

        cart.add(self.p1)

        self.assertEqual(cart.total(), 900)


    def test_no_discount(self):

        cart = ShoppingCart(NoDiscount())

        cart.add(self.p1)

        self.assertEqual(cart.total(), 1000)


    def test_invalid_qty(self):

        with self.assertRaises(ValueError):

            self.cart.add(self.p1, 0)


    def test_invalid_price(self):

        with self.assertRaises(ValueError):

            Product("3", "Test", -10)


    def test_invalid_percent(self):

        with self.assertRaises(ValueError):

            PercentageDiscount(200)


if __name__ == "__main__":
    unittest.main()