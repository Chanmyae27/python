from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eye-ball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    res = validate_ingredients(ingredients)
    status = "recorded" if res.endswith("- VALID") else "rejected"
    return f"Spell {status}: {spell_name} ({res})"
