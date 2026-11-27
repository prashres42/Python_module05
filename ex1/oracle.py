"""Consult the Oracle: configuration lives in the environment, not in code."""

import os

from dotenv import load_dotenv

DEFAULTS: dict[str, str] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///laboratory.db",
    "API_KEY": "123asd",
    "LOG_LEVEL": "DEBUG",
    "ZION_ENDPOINT": "http://localhost:8080",
}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")
GITIGNORE_FILE = os.path.join(BASE_DIR, ".gitignore")
DOTENV_OVERRIDE = False


def load_configuration() -> dict[str, str]:
    """Load .env values, then let real environment variables win."""
    load_dotenv(dotenv_path=ENV_FILE, override=DOTENV_OVERRIDE)
    return {
        key: os.environ.get(key, default)
        for key, default in DEFAULTS.items()
    }


def is_development(config: dict[str, str]) -> bool:
    """Return True unless the configuration explicitly asks for production."""
    return config["MATRIX_MODE"].strip().lower() != "production"


def describe_database(url: str) -> str:
    """Summarise the database connection without revealing the secret."""
    if not url:
        return "Not configured"
    if "sqlite" in url or "localhost" in url or "127.0.0.1" in url:
        return "Connected to local instance"
    return "Connected to remote instance"


def describe_api(key: str) -> str:
    """State whether an API key was provided."""
    return "Authenticated" if key else "Not authenticated (API_KEY missing)"


def describe_network(endpoint: str) -> str:
    """State whether the remote network endpoint was provided."""
    return "Online" if endpoint else "Offline"


def mask_secret(value: str) -> str:
    """Return a preview that hides most of a secret."""
    if not value:
        return "<missing>"
    if len(value) <= 4:
        return "*" * len(value)
    return value[:2] + "*" * (len(value) - 4) + value[-2:]


def print_configuration(config: dict[str, str]) -> None:
    """Print the resolved configuration and mode-specific diagnostics."""
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {describe_database(config['DATABASE_URL'])}")
    print(f"API Access: {describe_api(config['API_KEY'])}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Remote Network: {describe_network(config['ZION_ENDPOINT'])}")
    print()


def no_hardcoded_secret() -> bool:
    """True when the shipped defaults contain no credential."""
    return DEFAULTS["API_KEY"] == ""


def env_is_gitignored() -> bool:
    """True when ex1/.gitignore lists the .env file."""
    if not os.path.isfile(GITIGNORE_FILE):
        return False
    with open(GITIGNORE_FILE, encoding="utf-8") as handle:
        entries = {line.strip() for line in handle if line.strip()}
    return bool(entries & {".env", "*.env", ".env*"})


def environment_takes_precedence() -> bool:
    """True because .env is loaded without overriding real variables."""
    return DOTENV_OVERRIDE is False


def print_security_check() -> None:
    """Print the three configuration security checks."""
    checks: list[tuple[bool, str]] = [
        (no_hardcoded_secret(), "No hardcoded secrets detected"),
        (env_is_gitignored(), ".env file properly ignored by git"),
        (
            environment_takes_precedence(),
            "Production overrides available",
        ),
    ]
    print("Configuration security check:")
    for passed, label in checks:
        prefix = "[OK]" if passed else "[WARN]"
        print(f"{prefix} {label}")
    print()


def print_warnings(config: dict[str, str]) -> None:
    """Warn about anything missing or suspicious, without crashing."""
    if not os.path.isfile(ENV_FILE):
        print("WARNING: No .env file found; using safe defaults.")
        print("Copy ex1/.env.example to ex1/.env to customise them.")
        print()
    if not config["API_KEY"]:
        print("WARNING: API_KEY is missing.")
        print("Providers that need authentication will be unavailable.")
        print("Set it in ex1/.env or export API_KEY in your shell.")
        print()
    mode = config["MATRIX_MODE"].strip().lower()
    if mode not in {"development", "production"}:
        current = config["MATRIX_MODE"]
        print(f"WARNING: Unknown MATRIX_MODE: {current}")
        print("Falling back to development behaviour.")
        print()


def print_production_guard(
    config: dict[str, str]
) -> None:
    """Explain what production mode refuses to do without a key."""
    if config["API_KEY"]:
        return
    print("Production guard: refusing external calls without API_KEY.")
    print("The Oracle continues in degraded mode instead of crashing.")
    print()


def main() -> None:
    """Run the Oracle: load, validate, and describe the configuration."""
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    config = load_configuration()
    print_warnings(config)
    print_configuration(config)
    print_security_check()
    print_production_guard(config)
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
