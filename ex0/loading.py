"""Stock the laboratory: show reagent versions and compare pip with Poetry."""

import importlib

PIP_COMMAND = "pip install -r ex0/requirements.txt"
POETRY_COMMAND = "poetry install"
REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def reagent_version(name: str) -> str | None:
    try: 
        module = importlib.import_module(name)
    except ImportError:
        return None
    return str(getattr(module, "__version__", "unknown"))


def describe_reagents() -> list[str]:
    """Print one status line per reagent and return the missing names."""
    missing: list[str] = []
    print("Checking dependencies:")
    print()
    for name, purpose in REAGENTS.items():
        version = reagent_version(name)
        if version is None:
            missing.append(name)
            print(f"[MISSING] {name} - {purpose}(not installed)")
        else:
            print(f"[OK] {name} ({version}) - {purpose}")
    print()
    return missing


def print_install_help(missing: list[str]) -> None:
    """Explain how to install the missing reagents with both tools."""
    print(f"Missing reagents: {', '.join(missing)}")
    print()
    print("Install them with pip:")
    print(f"  {PIP_COMMAND}")
    print()
    print("Or install them with Poetry:")
    print(f"  {POETRY_COMMAND}")
    print("  poetry run python ex0/loading.py")
    print()


def print_tool_comparison() -> None:
    """Explain the difference between pip and Poetry."""
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; pip resolves it")
    print("  at install time.")
    print("  pyproject.toml declares the same constraints, and Poetry pins")
    print("  the resolved versions in poetry.lock so every install is")
    print("  identical.")
    print()


def main() -> None:
    """Run the reagent check without ever crashing."""
    print("REAGENT STATUS: Loading reagents...")
    print()
    missing = describe_reagents()
    print_tool_comparison()
    if missing:
        print_install_help(missing)
        print("The laboratory stays safe either way.")
        return
    print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
