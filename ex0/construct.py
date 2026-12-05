import os
import site
import sys


def is_virtual_environment() -> bool:
    return sys.prefix != sys.base_prefix


def environment_name() -> str:
    return os.path.basename(sys.prefix.rstrip(os.sep))


def print_sealed_report() -> None:
    packages: list[str] = site.getsitepackages()
    print("LABORATORY STATUS: The laboratory is sealed\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {environment_name()}\n")
    print(f"Environment Path: {sys.prefix}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    print("Reagent installation path:")
    print(packages[0])


def print_open_report() -> None:
    packages: list[str] = site.getsitepackages()
    print("LABORATORY STATUS: You are working in the open\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print(f"Global reagent path: {packages[0]}")
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print()
    print("Then run this program again.")


def main() -> None:
    if is_virtual_environment():
        print_sealed_report()
    else:
        print_open_report()


if __name__ == "__main__":
    main()
