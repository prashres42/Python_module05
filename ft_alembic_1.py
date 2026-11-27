"""Alembic 1: reach the package gateway, and hit its boundary."""

import alchemy

print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print("Now show that not all functions can be reached")
print("This will raise an exception!")

# mypy error expected on purpose: create_earth is not exported.
print(f"Testing the hidden create_earth: {alchemy.create_earth()}")
