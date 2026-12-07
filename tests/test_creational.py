import pytest

from patterns.builder import House, HouseBuilder
from patterns.factory import CheesePizza, PizzaFactory, VeggiePizza
from patterns.singleton import ControlTower, NaiveControlTower


def test_singleton_returns_same_instance():
    assert ControlTower() is ControlTower()


def test_singleton_shares_state():
    ControlTower().manage_flight("X1")
    assert "X1" in ControlTower().flights


def test_naive_tower_is_not_a_singleton():
    assert NaiveControlTower() is not NaiveControlTower()


@pytest.mark.parametrize("kind, cls", [("cheese", CheesePizza), ("veggie", VeggiePizza)])
def test_factory_creates_right_class(kind, cls):
    assert isinstance(PizzaFactory.create_pizza(kind), cls)


def test_factory_rejects_unknown_type():
    with pytest.raises(ValueError):
        PizzaFactory.create_pizza("suya")


def test_builder_defaults():
    house = HouseBuilder().build()
    assert house == House(1, 1, True, False, False, False, False, False)


def test_builder_chaining():
    house = HouseBuilder().set_bedrooms(4).set_bathrooms(3).add_pool().add_garage().build()
    assert (house.bedrooms, house.bathrooms, house.pool, house.garage) == (4, 3, True, True)
    assert house.smart_home is False
