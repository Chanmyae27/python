import importlib


REAGENTS = [
            ("pandas", "Data manipulation ready"),
            ("numpy", "Numerical computation ready"),
        ]


def load_package(package: str) -> tuple[bool, str | None, object | None]:
    try:
        module = importlib.import_module(package)
        version = getattr(module, "__version__", "unknown")
        return True, version, module
    except ImportError:
        return False, None, None


def print_man() -> None:
    print("\nMissing reagents detected! Stock them using either tool:")
    print("  With pip:    pip install -r ex0/requirements.txt")
    print("  With Poetry: poetry install")
    print("               poetry run python ex0/loading.py")


def print_cmp() -> None:
    print("\npip vs Poetry:")
    print(
            " requirements.txt declares what to install; "
            "pip resolves it at install time."
    )
    print(
        " pyproject.toml declares the same constraints, and Poetry pins "
        "the resolved versions in poetry.lock so every install is identical."
    )


def main() -> None:
    print("\nREAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    missing = []
    loaded = {}

    for pkg_name, message in REAGENTS:
        success, version, module = load_package(pkg_name)
        if success:
            print(f"[OK] {pkg_name} ({version}) - {message}")
            loaded[pkg_name] = module
        else:
            print(f"[MISSING] {pkg_name} - Not installed")
            missing.append(pkg_name)

    print_cmp()
    if missing:
        print_man()
        return
    print("\nAll reagents present and accounted for.")


if __name__ == "__main__":
    main()
