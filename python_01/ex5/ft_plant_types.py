class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = 0.0
        self._days = 0

        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Creating the plant with default values")
        else:
            self._days = age

        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Creating the plant with default values")
        else:
            self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days += age
        print(f"Age updated: {self.get_age()} days")

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height += height
        print(f"Height updated: {self.get_height()}cm")

    def get_name(self) -> str:
        return self._name

    def get_age(self) -> int:
        return self._days

    def get_height(self) -> float:
        return round(self._height, 1)

    def show(self) -> None:
        print(
                f"{self.get_name()}: {self.get_height():.1f}cm, "
                f"{self.get_age()} days old"
             )

    def age(self, day: int) -> None:
        self._days += day

    def grow(self, size: float) -> None:
        self._height = round(self._height + size, 1)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        if not self._bloomed:
            print(f"[asking the {self.get_name().lower()} to bloom]")
            self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.get_color()}")
        if not self._bloomed:
            print(f"{self.get_name()} has not bloomed yet")
        else:
            print(f"{self.get_name()} is blooming beautifully!")

    def get_color(self) -> str:
        return self._color


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"[asking the {self.get_name().lower()} to produce shade]")
        print(
                f"Tree {self.get_name()} now produces a shade of "
                f"{self.get_height():.1f}cm long and "
                f"{self.get_diameter():.1f}cm wide."
             )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.get_diameter():.1f}cm")

    def get_diameter(self) -> float:
        return round(self._trunk_diameter, 1)


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def get_harvest(self) -> str:
        return self._harvest_season.capitalize()

    def get_value(self) -> int:
        return self._nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.get_harvest()}")
        print(f"Nutritional value: {self.get_value()}")

    def increase(self, size: float, day: int) -> None:
        print(f"[make {self.get_name().lower()} grow and age for {day} days]")
        self.age(day)
        self.grow(size)
        self._nutritional_value += day


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = Flower("rose", 15, 20, "red")
    flower.show()
    flower.bloom()
    flower.show()
    print()
    print("=== Tree")
    tree = Tree("Oak", 200, 365, 5)
    tree.show()
    tree.produce_shade()
    print()
    print("=== Vegetable")
    veg = Vegetable("tomato", 5, 10, "April")
    veg.show()
    veg.increase(42, 20)
    veg.show()


if __name__ == "__main__":
    ft_plant_types()
