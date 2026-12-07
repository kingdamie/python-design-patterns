from dataclasses import dataclass


@dataclass
class House:
    bedrooms: int
    bathrooms: int
    kitchen: bool
    garden: bool
    garage: bool
    pool: bool
    solar_panels: bool
    smart_home: bool

    def __str__(self):
        return (
            f"Bedrooms: {self.bedrooms} | Bathrooms: {self.bathrooms} | "
            f"Kitchen: {self.kitchen} | Garden: {self.garden} | "
            f"Garage: {self.garage} | Pool: {self.pool} | "
            f"Solar Panels: {self.solar_panels} | Smart Home: {self.smart_home}"
        )


class HouseBuilder:
    def __init__(self):
        # start with a basic house
        self._bedrooms = 1
        self._bathrooms = 1
        self._kitchen = True
        self._garden = False
        self._garage = False
        self._pool = False
        self._solar_panels = False
        self._smart_home = False

    # every method returns self so we can chain them
    def set_bedrooms(self, count):
        self._bedrooms = count
        return self

    def set_bathrooms(self, count):
        self._bathrooms = count
        return self

    def add_garden(self):
        self._garden = True
        return self

    def add_garage(self):
        self._garage = True
        return self

    def add_pool(self):
        self._pool = True
        return self

    def add_solar_panels(self):
        self._solar_panels = True
        return self

    def add_smart_home(self):
        self._smart_home = True
        return self

    def build(self):
        return House(
            self._bedrooms,
            self._bathrooms,
            self._kitchen,
            self._garden,
            self._garage,
            self._pool,
            self._solar_panels,
            self._smart_home,
        )


def demo():
    print("--- Without builder (what does each True/False mean?) ---")
    print(House(3, 2, True, True, False, True, False, False))

    print("\n--- With builder ---")
    house = (
        HouseBuilder()
        .set_bedrooms(4)
        .set_bathrooms(3)
        .add_garden()
        .add_garage()
        .add_pool()
        .add_solar_panels()
        .build()
    )
    print(house)


if __name__ == "__main__":
    demo()
