import pytest

from patterns.adapter import BankService, BankServiceAdapter, process_payment
from patterns.observer import Observer, Stock
from patterns.state import NaiveVendingMachine, OutOfStockState, VendingMachine
from patterns.strategy import (
    BankTransferPayment, CreditCardPayment, PaymentProcessor, PayPalPayment,
)


class RecordingObserver(Observer):
    def __init__(self):
        self.seen = []

    def update(self, stock):
        self.seen.append((stock.name, stock.price))


def test_observer_notifies_all_subscribers():
    stock, a, b = Stock("AAPL", 150), RecordingObserver(), RecordingObserver()
    stock.add_observer(a)
    stock.add_observer(b)
    stock.set_price(155)
    assert a.seen == b.seen == [("AAPL", 155)]


def test_observer_removed_gets_nothing():
    stock, a = Stock("TSLA", 400), RecordingObserver()
    stock.add_observer(a)
    stock.remove_observer(a)
    stock.set_price(500)
    assert a.seen == []


def test_strategy_can_switch_at_runtime():
    processor = PaymentProcessor(CreditCardPayment())
    assert "Credit Card" in processor.process_payment(100)
    processor.set_strategy(PayPalPayment())
    assert "PayPal" in processor.process_payment(200)


def test_new_strategy_needs_no_processor_change():
    assert "Bank Transfer" in PaymentProcessor(BankTransferPayment()).process_payment(1)


def test_adapter_bridges_interface():
    assert process_payment(BankServiceAdapter(BankService()), 100) == \
        "Processing payment of $100 through BankService"


def test_without_adapter_fails():
    with pytest.raises(AttributeError):
        process_payment(BankService(), 100)


def test_state_requires_coin_first():
    assert VendingMachine().handle("select_snack") == "Insert a coin first."


def test_state_full_purchase_flow():
    m = VendingMachine(snacks=1)
    m.handle("insert_coin")
    assert m.handle("select_snack") == "Dispensing your snack. Thank you!"
    assert isinstance(m.state, OutOfStockState)
    assert m.handle("insert_coin") == "Sorry, no snacks left."


@pytest.mark.parametrize("snacks", [0, 1, 3])
def test_state_pattern_matches_naive_version(snacks):
    # both versions should behave the same
    actions = ["select_snack", "insert_coin", "insert_coin", "select_snack"] * 3
    new, old = VendingMachine(snacks), NaiveVendingMachine(snacks)
    if snacks == 0:
        old.state = "out_of_stock"
    assert [new.handle(a) for a in actions] == [old.handle(a) for a in actions]
