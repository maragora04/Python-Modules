from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: list[str]) -> str:
    for ingredient in ingredients:
        lowered = ingredient.lower()
    if any(item in lowered for item in dark_spell_allowed_ingredients()):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
