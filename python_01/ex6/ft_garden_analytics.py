class Plant:
    class Status:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0
            self._shade_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                    f"Status: {self._grow_calls} grow, "
                    f"{self._age_calls} age, {self._show_calls} show"
                 )

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = 0.0
        self._days = 0
        self._status = self.Status()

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

    @classmethod
    def anonymous(cls, height: float = 0.0, age: int = 0) -> "Plant":
        return cls("Unknown plant", height, age)

    @staticmethod
    def is_older(age: int) -> bool:
        return age > 365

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

    def get_status(self) -> "Plant.Status":
        return self._status

    def show(self) -> None:
        self._status.record_show()
        print(
                f"{self.get_name()}: {self.get_height():.1f}cm, "
                f"{self.get_age()} days old"
             )

    def age(self, day: int) -> None:
        self._days += day
        self._status.record_age()

    def grow(self, size: float) -> None:
        self._height = round(self._height + size, 1)
        self._status.record_grow()


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        if not self._bloomed:
            print(f"[asking the {self.get_name().lower()} to grow and bloom]")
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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 seeds: int) -> None:
        super().__init__(name, height, age, color)
        self._seeds = seeds

    def bloom(self, seeds: int = 42) -> None:
        if not self._bloomed:
            super().bloom()
            self._seeds = seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    class Status(Plant.Status):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    _status: Status

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        self._status.record_shade()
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


def display_status(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant._status.display()


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    p1 = Plant("rose", 10, 30)
    p2 = Plant("rose", 50, 400)
    print(
            f"Is {p1.get_age()} days more than a year? -> "
            f"{p1.is_older(p1.get_age())}"
         )
    print(
            f"Is {p2.get_age()} days more than a year? -> "
            f"{p2.is_older(p2.get_age())}"
         )
    print()
    print("=== Flower")
    flo = Flower("rose", 15, 10, "red")
    flo.show()
    display_status(flo)
    flo.grow(8)
    flo.bloom()
    flo.show()
    display_status(flo)
    print()
    print("=== Tree")
    tre = Tree("Oak", 200, 365, 5)
    tre.show()
    display_status(tre)
    tre.produce_shade()
    display_status(tre)
    print()
    print("=== Seed")
    seed = Seed("Sunflower", 80, 45, "yellow", 0)
    seed.show()
    seed.grow(30)
    seed.age(20)
    seed.bloom()
    seed.show()
    display_status(seed)
    print()
    print("=== Anonymous")
    anon = Plant.anonymous()
    anon.show()
    display_status(anon)


if __name__ == "__main__":
    ft_garden_analytics()
