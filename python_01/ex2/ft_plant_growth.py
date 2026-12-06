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
        self.height = round(self.height + size, 1)

    def age(self, day: int) -> None:
        self.days += day


def ft_plant_growth(size: float, day: int) -> None:
    p1 = Plant("Rose", 25, 30)
    start = p1.height
    print("=== Garden Plant Growth ===")
    p1.show()
    if size < 0:
        print("Growth can't be a negative number")
        return
    for day in range(1, day + 1):
        print(f"=== Day {day} ===")
        p1.grow(size)
        p1.age(1)
        p1.show()
    total = round(p1.height - start, 1)
    print(f"Growth this week: {total}cm")


if __name__ == "__main__":
    ft_plant_growth(1.8, 7)
