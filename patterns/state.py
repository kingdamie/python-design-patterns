from abc import ABC, abstractmethod


# without state: everything in one big if/elif
class NaiveVendingMachine:
    def __init__(self, snacks=5):
        self.state = "idle"
        self.snacks = snacks

    def handle(self, action):
        if self.state == "idle":
            if action == "insert_coin":
                self.state = "has_money"
                return "Coin inserted. You can select a snack."
            return "Insert a coin first."
        elif self.state == "has_money":
            if action == "select_snack":
                if self.snacks > 0:
                    self.snacks -= 1
                    self.state = "idle" if self.snacks > 0 else "out_of_stock"
                    return "Dispensing your snack. Thank you!"
                self.state = "out_of_stock"
                return "Out of stock! Refund initiated."
            return "Please select a snack."
        elif self.state == "out_of_stock":
            return "Sorry, no snacks left."
        return "Unknown state."


# with state: one class for each state
class State(ABC):
    @abstractmethod
    def handle(self, machine, action):
        pass


class IdleState(State):
    def handle(self, machine, action):
        if action == "insert_coin":
            machine.state = machine.has_money_state
            return "Coin inserted. You can select a snack."
        return "Insert a coin first."


class HasMoneyState(State):
    def handle(self, machine, action):
        if action != "select_snack":
            return "Please select a snack."
        if machine.snacks > 0:
            machine.snacks -= 1
            if machine.snacks > 0:
                machine.state = machine.idle_state
            else:
                machine.state = machine.out_of_stock_state
            return "Dispensing your snack. Thank you!"
        machine.state = machine.out_of_stock_state
        return "Out of stock! Refund initiated."


class OutOfStockState(State):
    def handle(self, machine, action):
        return "Sorry, no snacks left."


class VendingMachine:
    def __init__(self, snacks=5):
        self.snacks = snacks
        self.idle_state = IdleState()
        self.has_money_state = HasMoneyState()
        self.out_of_stock_state = OutOfStockState()
        if snacks > 0:
            self.state = self.idle_state
        else:
            self.state = self.out_of_stock_state

    def handle(self, action):
        return self.state.handle(self, action)


def demo():
    machine = VendingMachine(snacks=2)
    actions = ["select_snack", "insert_coin", "select_snack",
               "insert_coin", "select_snack", "insert_coin"]
    for action in actions:
        print(action, "->", machine.handle(action))


if __name__ == "__main__":
    demo()
