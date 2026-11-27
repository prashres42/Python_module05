"""The light validator: it knows the spellbook's ingredient list."""

from .light__spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients together with a VALID or INVALID verdict."""
    allowed = light_spell_allowed_ingredients()
    lowered = ingredients.lower()
    is_valid = any(item in lowered for item in allowed)
    verdict = "VALID" if is_valid else "INVALID"
    return f"{ingredients} - {verdict}"
