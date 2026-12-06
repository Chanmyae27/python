class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def check_water_level(lv: int) -> None:
    if lv < 10:
        raise WaterError("Not enough water in the tank!")
    else:
        raise WaterError()


def check_plant_age(age: int) -> None:
    if age > 365:
        raise PlantError("The tomato plant is wilting!")
    else:
        raise PlantError()


def ft_custom_error() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        check_plant_age(379)
    except PlantError as err:
        print("Caught", err.__class__.__name__ + ":", err)
    print()
    print("Testing WaterError...")
    try:
        check_water_level(5)
    except WaterError as err:
        print("Caught", err.__class__.__name__ + ":",  err)
    print()
    print("Testing catching all garden errors...")
    try:
        check_plant_age(800)
    except GardenError as err:
        print("Caught", err.__class__.__name__ + ":", err)
    try:
        check_water_level(2)
    except GardenError as err:
        print("Caught", err.__class__.__name__ + ":", err)
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_error()
