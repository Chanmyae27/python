import sys
import os
import site


def is_venv() -> bool:
    return sys.prefix != sys.base_prefix


def print_method() -> None:
    print("\nLABORATORY STATUS: You are working in the open\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")
    print(
        "WARNING: You are in the global environment!\n"
        "Every reagent you install here leaks into the whole system.\n"
        "\nTo seal the laboratory, run:\n"
        "python3 -m venv lab_env\n"
        "source lab_env/bin/activate # On Unix\n"
        "lab_env\\Scripts\\activate # On Windows\n"
        "\nThen run this program again."
    )


def print_venv() -> None:
    print("\nLABORATORY STATUS: The laboratory is sealed\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}\n")
    print(
        "SUCCESS: You are working in an isolated environment!\n"
        "Safe to install reagents without affecting the global system.\n"
        "\nReagent installation path:\n"
        f"{site.getsitepackages()[0]}"
    )


if __name__ == "__main__":
    if is_venv():
        print_venv()
    else:
        print_method()
