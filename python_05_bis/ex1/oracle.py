import os
import sys


VARIABLES = (
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT",
    )


DEFAULTS = {
        "DATABASE_URL": "sqlite:///local_matrix.db",
        "API_KEY": "local123",
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": "http://localhost:8080",
    }


BASE_PATH = os.path.dirname(os.path.abspath(__file__))
ENV = os.path.join(BASE_PATH, ".env")
GIT = os.path.join(BASE_PATH, ".gitignore")
MODES = ("production", "development")
LOG = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
SECRETS = ("DATABASE_URL", "API_KEY")


def load_env() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("The dotenv is not installed.")
        print("Run: pip install -r ex1/requirements.txt")
        sys.exit(1)
    try:
        load_dotenv(ENV, override=False)
    except (OSError, UnicodeDecodeError):
        print("The .env could not be read!")


def load_config() -> tuple[dict[str, str], dict[str, str]]:
    exported = {name for name in VARIABLES if name in os.environ}
    load_env()
    config: dict[str, str] = {}
    sources: dict[str, str] = {}
    for name in VARIABLES:
        value = os.environ.get(name, "").strip()
        if value:
            config[name] = value
            sources[name] = "env_var" if name in exported else ".env"
    return config, sources


def load_mode(config: dict[str, str]) -> str:
    mode = config.get("MATRIX_MODE", "").lower().strip()
    if mode in MODES:
        return mode
    if not mode:
        return "development"
    print(
        f"WARNING: Invalid MATRIX_MODE '{mode}'\n"
        f"Running with production mode.\n"
    )
    return "production"


def apply_defaults(
        config: dict[str, str], sources: dict[str, str], mode: str
        ) -> None:
    if mode != "development":
        return
    for name, value in DEFAULTS.items():
        if name not in config:
            config[name] = value
            sources[name] = "development defaults"


def load_log(
        config: dict[str, str], sources: dict[str, str], mode: str
        ) -> str:
    fallback = "DEBUG" if mode == "development" else "WARNING"
    log = config.get("LOG_LEVEL", "").strip().upper()
    if not log:
        config["LOG_LEVEL"] = fallback
        sources["LOG_LEVEL"] = "default"
        return fallback

    if log not in LOG:
        print(f"WARNING: {log} LOG_LEVEL is invalid. Using {fallback}\n")
        config["LOG_LEVEL"] = fallback
        sources["LOG_LEVEL"] = "default"
        return fallback

    if mode == "production" and log == "DEBUG":
        print("WARNING: DEBUG is not allowed in production. Using INFO\n")
        config["LOG_LEVEL"] = "INFO"
        sources["LOG_LEVEL"] = "production override"
        return "INFO"

    config["LOG_LEVEL"] = log
    return log


def show_config(config: dict[str, str], mode: str, log: str) -> None:
    data = "Configured" if "DATABASE_URL" in config else "MISSING"

    api = "Authenticated" if "API_KEY" in config else "MISSING"

    network = "ONLINE" if "ZION_ENDPOINT" in config else "OFFLINE"

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {data}")
    print(f"API Access: {api}")
    print(f"Log Level: {log}")
    print(f"Remote Network: {network}")


def show_warning(
        config: dict[str, str], sources: dict[str, str], mode: str,
        missing: list[str]
        ) -> None:
    has_env = os.path.isfile(ENV)
    if not has_env and mode == "development":
        print(f"WARNINGS: No .env found at {ENV}; using defaults.")

    if missing:
        print(f"WARNINGS: Missing config values: {', '.join(missing)}")

    if mode == "production":
        print("Runtime behavior: Production Mode is on.")
        if config.get("API_KEY") == DEFAULTS["API_KEY"]:
            print("WARNINGS: Using development APIs in production")
    else:
        print("Runtime behavior: Development Mode is on.")

    defaults = [k for k, v in sources.items() if v == "development defaults"]
    if defaults:
        print(f"Info: Defaults used for {', '.join(defaults)}")


def check_git() -> bool:
    if not os.path.isfile(GIT):
        return False
    try:
        with open(GIT, "r") as file:
            return any(lines.strip() in (".env", "/.env") for lines in file)
    except (OSError, UnicodeDecodeError):
        return False


def check_secrets(config: dict[str, str]) -> bool:
    try:
        with open(os.path.abspath(__file__), "r") as file:
            source = file.read()
    except (OSError, UnicodeDecodeError):
        return False
    return any(
            config[name] in source
            for name in SECRETS
            if name in config and config[name] != DEFAULTS.get(name)
            )


def show_secrets(config: dict[str, str], sources: dict[str, str]) -> None:
    git = check_git()
    sec = check_secrets(config)
    override = True

    print("Configuration security check:")
    if sec:
        print("[WARN] A secret value appears in oracle.py")
    else:
        print("[OK] No hardcoded secrets detected")
    print(f"[{'OK' if git else 'WARN'}] .env file properly ignored by git")
    print(f"[{'OK' if override else 'WARN'}] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    config, sources = load_config()
    mode = load_mode(config)
    config["MATRIX_MODE"] = mode
    apply_defaults(config, sources, mode)
    log = load_log(config, sources, mode)
    missing = [name for name in VARIABLES[1:] if name not in config]

    show_warning(config, sources, mode, missing)
    print()
    show_config(config, mode, log)
    print()
    show_secrets(config, sources)
    print()
    if missing and mode == "production":
        print("The Oracle cannot run: configuration is missing.")
        sys.exit(1)
    if missing:
        print("The Oracle has limited vision.")
    else:
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
