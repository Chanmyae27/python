class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(name: str) -> None:
    if name != name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{name}'")
    print(f"Watering {name}: [OK]")


def test_watering_system() -> None:
    print("Testing valid plants..")
    v_plants = ["Tomato", "Lettuce", "Carrots"]
    try:
        print("Opening watering system")
        for plant in v_plants:
            water_plant(plant)
    except PlantError as err:
        print("Caught PlantError: ", err)
        print(".. ending tests and returning on main")
        return
    finally:
        print("Closing watering system")
    print()
    print("Testing invalid plants..")
    i_plants = ["Tomato", "lettuce", "Carrots"]
    try:
        print("Opening watering system")
        for plant in i_plants:
            water_plant(plant)
    except PlantError as err:
        print("Caught PlantError: ", err)
        print(".. ending tests and returning on main")
        return
    finally:
        print("Closing watering system")


def ft_finally_block() -> None:
    print("=== Garden Watering System ===\n")
    test_watering_system()
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    ft_finally_block()
