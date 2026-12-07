from abc import ABC, abstractmethod


class Pizza(ABC):
    @abstractmethod
    def prepare(self):
        pass


class CheesePizza(Pizza):
    def prepare(self):
        return "Preparing Cheese Pizza"


class PepperoniPizza(Pizza):
    def prepare(self):
        return "Preparing Pepperoni Pizza"


class VeggiePizza(Pizza):
    def prepare(self):
        return "Preparing Veggie Pizza"


# without factory: the if/elif is inside the code that orders the pizza
def order_pizza_without_factory(pizza_type):
    if pizza_type == "cheese":
        pizza = CheesePizza()
    elif pizza_type == "pepperoni":
        pizza = PepperoniPizza()
    elif pizza_type == "veggie":
        pizza = VeggiePizza()
    else:
        raise ValueError(f"Unknown pizza type: {pizza_type}")
    return pizza.prepare()


# with factory: the choice lives in one place
class PizzaFactory:
    # a new pizza is just one more line here
    pizzas = {
        "cheese": CheesePizza,
        "pepperoni": PepperoniPizza,
        "veggie": VeggiePizza,
    }

    @staticmethod
    def create_pizza(pizza_type):
        if pizza_type not in PizzaFactory.pizzas:
            raise ValueError(f"Unknown pizza type: {pizza_type}")
        return PizzaFactory.pizzas[pizza_type]()


def demo():
    print("--- Without factory ---")
    print(order_pizza_without_factory("cheese"))

    print("\n--- With factory ---")
    print(PizzaFactory.create_pizza("pepperoni").prepare())
    print(PizzaFactory.create_pizza("veggie").prepare())
    try:
        PizzaFactory.create_pizza("suya")
    except ValueError as err:
        print("Error:", err)


if __name__ == "__main__":
    demo()
