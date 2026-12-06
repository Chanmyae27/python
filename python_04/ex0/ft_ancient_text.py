import sys
from typing import IO


def open_read(files: list[str]) -> None:
    for file_name in files:
        file: IO[str] | None = None
        try:
            file = open(file_name, "r")
        except (FileNotFoundError, PermissionError) as err:
            print(f"Error opening file '{file_name}': {err}\n")
            continue

        print("=== Cyber Archives Recovery ===")
        try:
            print(f"\n=== Reading {file_name} ===\n")
            content = file.read()
            print(content)
        except (OSError, UnicodeDecodeError, MemoryError) as err:
            print(f"Can't read file '{file_name}': {err}\n")
        finally:
            print(f"=== Closing {file_name} ===")
            file.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
    else:
        arg = sys.argv[1:]
        open_read(arg)
