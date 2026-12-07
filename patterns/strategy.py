from abc import ABC, abstractmethod


# without strategy: one if/elif for every payment method
class NaivePaymentProcessor:
    def process_payment(self, method, amount):
        if method == "credit_card":
            return f"Processing ${amount} payment using Credit Card."
        elif method == "paypal":
            return f"Processing ${amount} payment using PayPal."
        elif method == "crypto":
            return f"Processing ${amount} payment using Cryptocurrency."
        raise ValueError(f"Unsupported method: {method}")


# with strategy: one class per payment method
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Processing ${amount} payment using Credit Card."


class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Processing ${amount} payment using PayPal."


class CryptoPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Processing ${amount} payment using Cryptocurrency."


# added later without touching PaymentProcessor
class BankTransferPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Processing ${amount} payment using Bank Transfer."


class PaymentProcessor:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        return self.strategy.pay(amount)


def demo():
    print("--- Without strategy ---")
    print(NaivePaymentProcessor().process_payment("credit_card", 100))

    print("\n--- With strategy ---")
    processor = PaymentProcessor(CreditCardPayment())
    print(processor.process_payment(100))

    processor.set_strategy(PayPalPayment())
    print(processor.process_payment(200))

    processor.set_strategy(CryptoPayment())
    print(processor.process_payment(300))

    processor.set_strategy(BankTransferPayment())
    print(processor.process_payment(400))


if __name__ == "__main__":
    demo()
