# without singleton: every call makes a new tower
class NaiveControlTower:
    def __init__(self):
        self.flights = []

    def manage_flight(self, flight):
        self.flights.append(flight)


# with singleton: always the same tower
class ControlTower:
    _instance = None

    def __new__(cls):
        # __new__ runs before __init__, so we can decide what to return here
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.flights = []
            print("Initializing Control Tower!")
        return cls._instance

    def manage_flight(self, flight):
        self.flights.append(flight)
        print(f"Managing flight {flight}")


def demo():
    print("--- Without singleton ---")
    a = NaiveControlTower()
    b = NaiveControlTower()
    a.manage_flight("A123")
    print("Same tower?", a is b, "| tower b knows about:", b.flights)

    print("\n--- With singleton ---")
    tower1 = ControlTower()
    tower2 = ControlTower()
    tower1.manage_flight("A123")
    tower2.manage_flight("B456")
    print("Same tower?", tower1 is tower2, "| flights:", tower1.flights)


if __name__ == "__main__":
    demo()
