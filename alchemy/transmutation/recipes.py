"""Recipes that mix absolute and relative imports."""

from alchemy.potions import strength_potion
from elements import create_fire

from ..elements import create_air


def lead_to_gold() -> str:
    """Transmute lead into gold from a nested subpackage."""
    return (
        "Recipe transmuting Lead to Gold: brew "
        f"'{create_air()}' and '{strength_potion()}' "
        f"mixed with '{create_fire()}'"
    )
