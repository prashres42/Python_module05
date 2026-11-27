"""Potions brewed from the four fundamental elements."""

from elements import create_fire, create_water

from .elements import create_air, create_earth


def healing_potion() -> str:
    """Brew a potion from the two elements inside the package."""
    return (
        "Healing potion brewed with "
        f"'{create_earth()}' and '{create_air()}'"
    )


def strength_potion() -> str:
    """Brew a potion from the two elements outside the package."""
    return (
        "Strength potion brewed with "
        f"'{create_fire()}' and '{create_water()}'"
    )
