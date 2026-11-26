"""
Multi-Gateway Payment Processing Engine
Assignment 1 - OOP in Python

Flow:  CLI -> AggregatorFactory -> Aggregator -> PaymentMethod factory -> PaymentMethod
"""

from abc import ABC, abstractmethod
from typing import Dict, Type


# ---------------------------------------------------------------------------
# Task 1: Payment methods
# ---------------------------------------------------------------------------

class PaymentMethod(ABC):
    """Base class every payment method has to follow."""

    @abstractmethod
    def get_details(self) -> str:
        pass

    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass


class _CardMixin:
    """Small helper so card classes don't repeat the validation code."""

    @staticmethod
    def _clean_card(card_number: str) -> str:
        digits = str(card_number).replace(" ", "").replace("-", "")
        if not digits.isdigit() or not (13 <= len(digits) <= 19):
            raise ValueError("Card number must be 13-19 digits.")
        return digits

    @staticmethod
    def _mask(digits: str) -> str:
        return "**** **** **** " + digits[-4:]


class _UPIMixin:
    @staticmethod
    def _check_upi(upi_id: str) -> str:
        upi_id = str(upi_id).strip()
        # basic shape check, something like name@bank
        if upi_id.count("@") != 1 or upi_id.startswith("@") or upi_id.endswith("@"):
            raise ValueError("UPI ID must look like name@bank.")
        return upi_id


class RazorpayCardPayment(_CardMixin, PaymentMethod):
    def __init__(self, card_number: str, **kwargs):
        self.card_number = self._clean_card(card_number)

    def get_details(self) -> str:
        return f"Razorpay Card ({self._mask(self.card_number)})"

    def pay(self, amount: float) -> bool:
        print(f"  [Razorpay] Charging Rs.{amount:.2f} to {self._mask(self.card_number)}")
        return amount > 0


class RazorpayUPIPayment(_UPIMixin, PaymentMethod):
    def __init__(self, upi_id: str, **kwargs):
        self.upi_id = self._check_upi(upi_id)

    def get_details(self) -> str:
        return f"Razorpay UPI ({self.upi_id})"

    def pay(self, amount: float) -> bool:
        print(f"  [Razorpay] Collect request of Rs.{amount:.2f} sent to {self.upi_id}")
        return amount > 0


class StripeCardPayment(_CardMixin, PaymentMethod):
    def __init__(self, card_number: str, **kwargs):
        self.card_number = self._clean_card(card_number)

    def get_details(self) -> str:
        return f"Stripe Card ({self._mask(self.card_number)})"

    def pay(self, amount: float) -> bool:
        print(f"  [Stripe] Charging {amount:.2f} to {self._mask(self.card_number)}")
        return amount > 0


class StripeUPIPayment(_UPIMixin, PaymentMethod):
    def __init__(self, upi_id: str, **kwargs):
        self.upi_id = self._check_upi(upi_id)

    def get_details(self) -> str:
        return f"Stripe UPI ({self.upi_id})"

    def pay(self, amount: float) -> bool:
        print(f"  [Stripe] UPI payment of {amount:.2f} requested from {self.upi_id}")
        return amount > 0


# ---------------------------------------------------------------------------
# Task 2: Payment method factories
# ---------------------------------------------------------------------------

class FactoryPaymentMethod(ABC):
    """Each gateway gets its own subclass with its own `factory` dict."""

    factory: Dict[str, Type[PaymentMethod]] = {}

    @classmethod
    def get_payment_object(cls, method_type: str, **kwargs) -> PaymentMethod:
        method_type = method_type.strip().lower()
        if method_type not in cls.factory:
            raise ValueError(
                f"Unsupported payment method '{method_type}'. "
                f"Available: {', '.join(cls.factory) or 'none'}"
            )
        return cls.factory[method_type](**kwargs)


class RazorpayFactory(FactoryPaymentMethod):
    factory = {
        "card": RazorpayCardPayment,
        "upi": RazorpayUPIPayment,
    }


class StripeFactory(FactoryPaymentMethod):
    factory = {
        "card": StripeCardPayment,
        "upi": StripeUPIPayment,
    }


# ---------------------------------------------------------------------------
# Task 3: Aggregators
# ---------------------------------------------------------------------------

class Aggregator(ABC):
    name: str
    processing_fee: float          # percentage, e.g. 2.0 means 2%
    payment_factory: Type[FactoryPaymentMethod]

    def call_get_payment_object(self, method_type: str, amount: float, **kwargs) -> bool:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        # kwargs (card_number / upi_id ...) go straight to the payment class
        payment = self.payment_factory.get_payment_object(method_type, **kwargs)

        fee = amount * self.processing_fee / 100
        total = amount + fee
        print(f"  Using {self.name} -> {payment.get_details()}")
        print(f"  Amount: {amount:.2f} | Fee ({self.processing_fee}%): {fee:.2f} | Total: {total:.2f}")
        return payment.pay(total)


class RazorpayAggregator(Aggregator):
    def __init__(self, processing_fee: float = 2.0):
        self.name = "Razorpay"
        self.processing_fee = processing_fee
        self.payment_factory = RazorpayFactory


class StripeAggregator(Aggregator):
    def __init__(self, processing_fee: float = 2.9):
        self.name = "Stripe"
        self.processing_fee = processing_fee
        self.payment_factory = StripeFactory


# ---------------------------------------------------------------------------
# Task 4: Aggregator factory
# ---------------------------------------------------------------------------

class AggregatorFactory:
    factory: Dict[str, Type[Aggregator]] = {
        "stripe": StripeAggregator,
        "razorpay": RazorpayAggregator,
    }

    @classmethod
    def register(cls, name: str, aggregator_cls: Type[Aggregator]) -> None:
        """Add a new gateway (e.g. PayPal) without touching the code above."""
        cls.factory[name.strip().lower()] = aggregator_cls

    @classmethod
    def get_aggregator_object(cls, aggregator_name: str) -> Aggregator:
        key = aggregator_name.strip().lower()
        if key not in cls.factory:
            raise ValueError(
                f"Unknown aggregator '{aggregator_name}'. "
                f"Available: {', '.join(cls.factory)}"
            )
        return cls.factory[key]()


# ---------------------------------------------------------------------------
# Task 5: CLI
# ---------------------------------------------------------------------------

def ask_choice(prompt: str, options, retries: int = 3) -> str:
    """Keep asking until the user picks something valid (or runs out of tries)."""
    for _ in range(retries):
        value = input(f"{prompt} ({'/'.join(options)}): ").strip().lower()
        if value in options:
            return value
        print(f"  '{value}' is not a valid choice, try again.")
    raise ValueError(f"Too many invalid attempts for: {prompt}")


def ask_amount() -> float:
    for _ in range(3):
        raw = input("Enter amount: ").strip()
        try:
            amount = float(raw)
            if amount > 0:
                return amount
            print("  Amount must be positive.")
        except ValueError:
            print("  Please enter a number, e.g. 499.50")
    raise ValueError("Too many invalid amount attempts.")


def main():
    print("=== Multi-Gateway Payment Engine ===")
    try:
        gateway = ask_choice("Select aggregator", list(AggregatorFactory.factory))
        aggregator = AggregatorFactory.get_aggregator_object(gateway)

        method = ask_choice("Select method", ["card", "upi"])

        if method == "card":
            details = {"card_number": input("Enter card number: ")}
        else:
            details = {"upi_id": input("Enter UPI ID: ")}

        amount = ask_amount()

        print("\nProcessing...")
        ok = aggregator.call_get_payment_object(method, amount, **details)
        print("\nPayment SUCCESSFUL" if ok else "\nPayment FAILED")

    except ValueError as err:
        print(f"\nError: {err}")
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")


if __name__ == "__main__":
    main()
