"""Seal the laboratory: report and explain the current Python environment."""

import os
import site
import sys


def is_virtual_environment() -> bool:
    """Return True when the interpreter runs inside a virtual environment."""
    return sys.prefix != sys.base_prefix


def environment_name() -> str:
    """Return the folder name of the active virtual environment."""
    return os.path.basename(sys.prefix.rstrip(os.sep))
#basename chops off everything before the / 
#os.sep points to / on linux
#.rstrip removes whatever is indicated

def site_packages_path() -> str:
    """Return the site-packages folder of the active interpreter."""
    packages: list[str] = site.getsitepackages()
    for candidate in packages:
        if os.path.basename(candidate.rstrip(os.sep)) == "site-packages":
            return candidate
    if packages:
        return packages[0]
    return site.getusersitepackages()


def global_site_packages_path() -> str:
    """Return the site-packages folder the global interpreter would use."""
    active_packages: str = site_packages_path()
    if active_packages.startswith(sys.prefix):
        relative: str = os.path.relpath(active_packages, sys.prefix)
        return os.path.normpath(os.path.join(sys.base_prefix, relative))
    return active_packages


def print_sealed_report() -> None:
    """Describe an interpreter already running inside a virtual environment."""
    print("LABORATORY STATUS: The laboratory is sealed")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {environment_name()}")
    print(f"Environment Path: {sys.prefix}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    print("Reagent installation path:")
    print(site_packages_path())
    print("Global package location (isolated):")
    print(global_site_packages_path())


def print_open_report() -> None:
    """Warn about the global interpreter and explain how to seal the lab."""
    print("LABORATORY STATUS: You are working in the open")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print(f"Global reagent path: {site_packages_path()}")
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print()
    print("Then run this program again.")


def main() -> None:
    """Print the laboratory status for the current interpreter."""
    if is_virtual_environment():
        print_sealed_report()
    else:
        print_open_report()


if __name__ == "__main__":
    main()