from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict


# ===== Strategy Pattern =====

class PricingStrategy(ABC):

    @abstractmethod
    def calculate(self, subtotal: float) -> float:
        pass


class NoDiscount(PricingStrategy):

    def calculate(self, subtotal: float) -> float:
        return subtotal


class PercentageDiscount(PricingStrategy):

    def __init__(self, percent: float):

        if percent < 0 or percent > 100:
            raise ValueError("Percent must be between 0 and 100")

        self.percent = percent

    def calculate(self, subtotal: float) -> float:

        discount = subtotal * (self.percent / 100)

        return subtotal - discount


# ===== Product Classes =====

@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float

    def __post_init__(self):

        if self.price <= 0:
            raise ValueError("Price must be positive")


@dataclass
class CartItem:
    product: Product
    qty: int = 1

    def subtotal(self) -> float:

        if self.qty < 1:
            raise ValueError("Quantity must be >= 1")

        return self.product.price * self.qty


# ===== Shopping Cart =====

class ShoppingCart:

    def __init__(self, strategy: PricingStrategy):

        self._items: Dict[str, CartItem] = {}

        self.strategy = strategy

    def add(self, product: Product, qty: int = 1) -> None:

        if qty < 1:
            raise ValueError("Quantity must be >= 1")

        if product.sku in self._items:

            self._items[product.sku].qty += qty

        else:

            self._items[product.sku] = CartItem(product, qty)

    def remove(self, sku: str) -> None:

        if sku not in self._items:
            raise KeyError("Product not in cart")

        del self._items[sku]

    def subtotal(self) -> float:

        total = 0

        for item in self._items.values():
            total += item.subtotal()

        return total

    def total(self) -> float:

        subtotal = self.subtotal()

        return self.strategy.calculate(subtotal)

    def receipt_lines(self):

        lines = []

        for item in self._items.values():

            lines.append(
                f"{item.product.name} x {item.qty} = {item.subtotal()}"
            )

        lines.append(f"Subtotal: {self.subtotal()}")

        lines.append(f"Strategy: {self.strategy.__class__.__name__}")

        lines.append(f"Total: {self.total()}")

        return lines