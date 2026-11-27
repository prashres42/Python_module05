"""Kaboom 1: the dark grimoire imports itself into an explosion."""

print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")

from alchemy.grimoire.dark__spellbook import (  # noqa: E402
    dark_spell_record,
)

print(f"Testing record dark spell: {dark_spell_record('Curse', 'Bats')}")
