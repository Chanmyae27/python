import elements
from .. import potions
from ..elements import create_air


def lead_to_gold() -> str:
    air = create_air()
    potion = potions.strength_potion()
    fire = elements.create_fire()
    return(
            f"Recipe transmuting Lead to Gold: brew ’[{air}]’ and ’[{potion}]’"
            f" mixed with ’[{fire}]’"
        )
