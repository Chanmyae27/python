class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = 0.0
        self._days = 0

        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Creating the plant with default values")
        else:
            self._height = height

        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Creating the plant with default values")
        else:
            self._days = age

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

    def get_age(self) -> int:
        return self._days

    def get_height(self) -> float:
        return round(self._height, 1)

    def get_name(self) -> str:
        return self._name

    def show(self) -> None:
        print(
                f"{self.get_name()}: {self.get_height():.1f}cm, "
                f"{self.get_age()} days old"
             )

    def grow(self, size: float) -> None:
        self._height = round(self._height + size, 1)

    def age(self, day: int) -> None:
        self._days += day


def ft_garden_security() -> None:
    p = Plant("rose",  15, 10)
    print("=== Garden Security System ===")
    print("Plant Created: ", end="")
    p.show()
    print()
    p.set_height(10)
    p.set_age(20)
    print()
    p.set_height(-10)
    p.set_age(-10)
    print()
    print("Current state: ", end="")
    p.show()


if __name__ == "__main__":
    ft_garden_security()
