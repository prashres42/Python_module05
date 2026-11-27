"""Kaboom 0: the light grimoire survives its mutual dependency."""

from alchemy.grimoire import light_spell_record

print("=== Kaboom 0 ===")
print("Using grimoire module directly")
print(
    "Testing record light spell: "
    f"{light_spell_record('Fantasy', 'Earth, wind and fire')}"
)
