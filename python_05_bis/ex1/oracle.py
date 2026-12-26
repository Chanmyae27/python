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
 

def load_env() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("The dotenv is not installed.")
        print("Run: pip install -r ex1/requirements.txt")
        return
    try:
        load_dotenv(ENV, override=False)
    except (OSError,UnicodeDecodeError):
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
    mode = config.get("MATRIX_MODE", "").lower()
    if mode in MODES:
        return mode
    if not mode:
        return "development"
    print(
        f"WARNING: Invalid MATRIX_MODE '{mode}'\n"
        f"Running with development mode.\n"
    )
    return "development"


def apply_defaults(
        config: dict[str, str], sources: dict[str, str], mode: str
    ) -> None:
    if mode != "development":
        return
    for name, value in DEFAULTS.items():
        if name not in config:
            config[name] = value
            sources[name] = "development defaults"


def load_log(config: dict[str, str], mode: str) -> str:
    fallback = "DEBUG" if mode == "development" else "WARNING"
    log = config.get("LOG_LEVEL", "").strip().upper()
    if not log:
        config["LOG_LEVEL"] = fallback
        return fallback

    if log not in LOG:
        print(f"WARNING: {log} LOG_LEVEL is invalid. Using {fallback} as LOG_LEVEL.\n")
        config["LOG_LEVEL"] = fallback
        return fallback

    if mode == "production" and log == "DEBUG":
        print("WARNING: DEBUG is not allowed in production. Using INFO\n")
        config["LOG_LEVEL"] = "INFO"
        return "INFO"

    config["LOG_LEVEL"] = log 
    return log


def show_config(config: dict[str, str], mode: str, log: str) -> None:
    data = "Connected to local instance" if "DATABASE_URL" in config else "MISSING"
    
    api = "Authenticated" if "API_KEY" in config else "MISSING"

    network = "ONLINE" if "ZION_ENDPOINT" in config else "OFFLINE"

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {data}")
    print(f"API Access: {api}")
    print(f"Log Level: {log}")
    print(f"Remote Network: {network}")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    config, sources = load_config()
    mode = load_mode(config)
    config["MATRIX_MODE"] = mode
    apply_defaults(config, sources, mode)
    log = load_log(config, mode)
    missing = [name for name in VARIABLES[1:] if name not in config]

    show_config(config, mode, log)


if __name__ == "__main__":
    main()
