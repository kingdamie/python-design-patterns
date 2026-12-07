from abc import ABC, abstractmethod


# the interface our code expects
class PaymentService(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


# old class, we should not change it
class BankService:
    def make_payment(self, amount):
        return f"Processing payment of ${amount} through BankService"


# the adapter: has pay() and calls make_payment() inside
class BankServiceAdapter(PaymentService):
    def __init__(self, bank_service):
        self.bank_service = bank_service

    def pay(self, amount):
        return self.bank_service.make_payment(amount)


# our code only knows about pay()
def process_payment(payment_service, amount):
    return payment_service.pay(amount)


def demo():
    print("--- Without adapter ---")
    try:
        process_payment(BankService(), 100)
    except AttributeError as err:
        print("Error:", err)

    print("\n--- With adapter ---")
    adapter = BankServiceAdapter(BankService())
    print(process_payment(adapter, 100))


if __name__ == "__main__":
    demo()
