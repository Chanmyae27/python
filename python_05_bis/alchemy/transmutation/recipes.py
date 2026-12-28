import elements
from .. import potions
from ..elements import create_air


def lead_to_gold() -> str:
    air = create_air()
    fire = elements.create_fire()
    pot = potions.strength_potion()
    return (
            f"Recipe transmuting Lead to Gold: brew '{air}' and '{pot}'"
            f" mixed with '{fire}'"
        )
