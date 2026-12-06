class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(
                f"{self.name.capitalize()}: {self.height:.1f}cm, "
                f"{self.days} days old"
             )

    def grow(self, size: float) -> None:
        if size < 0:
            print("Growth can't be negative number")
            return
        self.height = round(self.height + size, 1)

    def age(self, day: int) -> None:
        self.days += day


def ft_plant_factory() -> list[Plant]:
    plants = [
        Plant("rose", 25, 30),
        Plant("oak", 200, 365),
        Plant("cactus", 5, 90),
        Plant("sunflower", 80, 45),
        Plant("Fern", 15, 120),
        ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.show()
    return plants


if __name__ == "__main__":
    ft_plant_factory()
