from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, stock):
        pass


# the subject
class Stock:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._observers = []

    def add_observer(self, observer):
        self._observers.append(observer)

    def remove_observer(self, observer):
        self._observers.remove(observer)

    def notify_observers(self):
        for observer in self._observers:
            observer.update(self)

    def set_price(self, new_price):
        self.price = new_price
        self.notify_observers()


class Dashboard(Observer):
    def update(self, stock):
        print(f"Dashboard updated: {stock.name} is now ${stock.price}")


class EmailAlert(Observer):
    def update(self, stock):
        print(f"Email Alert: {stock.name} price updated to ${stock.price}")


class SMSAlert(Observer):
    def update(self, stock):
        print(f"SMS Alert: {stock.name} price updated to ${stock.price}")


def demo():
    apple = Stock("AAPL", 150)
    tesla = Stock("TSLA", 400)

    dashboard = Dashboard()
    email = EmailAlert()
    sms = SMSAlert()

    apple.add_observer(dashboard)
    apple.add_observer(email)
    apple.add_observer(sms)

    tesla.add_observer(dashboard)
    tesla.add_observer(email)

    apple.set_price(155)
    tesla.set_price(500)

    print("\n--- Apple stops sending emails ---")
    apple.remove_observer(email)
    apple.set_price(160)


if __name__ == "__main__":
    demo()
