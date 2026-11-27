"""The dark validator: the other naive half of the circular import."""

from .dark__spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    """Return the ingredients together with a VALID or INVALID verdict."""
    allowed = dark_spell_allowed_ingredients()
    lowered = ingredients.lower()
    is_valid = any(item in lowered for item in allowed)
    verdict = "VALID" if is_valid else "INVALID"
    return f"{ingredients} - {verdict}"
