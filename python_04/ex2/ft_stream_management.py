import sys
from typing import IO


def error(msg: str) -> None:
    print(f"[STDEERR] {msg}", file=sys.stderr)


def create_file(name: str, content: str) -> None:
    file: IO[str] | None = None
    try:
        file = open(name, "w")
        file.write(content)
        print(f"Data saved in file '{name}'.")
    except (OSError, UnicodeDecodeError, MemoryError) as err:
        error(f"Can't create file '{name}': {err}")
    finally:
        if file is not None:
            file.close()


def new_content(content: str) -> str:
    new: list[str] = []
    for line in content.splitlines():
        new.append(line + "#")
    result = "\n".join(new)
    return result


def read_file(file_name: str) -> str | None:
    file: IO[str] | None = None
    try:
        file = open(file_name, "r")
    except (FileNotFoundError, PermissionError) as err:
        error(f"Error opening file '{file_name}': {err}\n")
        return None

    try:
        print(f"\n=== Reading {file_name} ===\n")
        content = file.read()
        print(content)
        return content
    except (OSError, UnicodeDecodeError, MemoryError) as err:
        error(f"Can't read file '{file_name}': {err}\n")
        return None
    finally:
        print(f"=== Closing {file_name} ===")
        file.close()


def process(files: list[str]) -> None:
    print("=== Cyber Archives Recovery ===")
    for file_name in files:
        content = read_file(file_name)
        if content is None:
            continue

        n_content = new_content(content)
        print("\nTransform data:\n___\n")
        print(f"{n_content}\n___\n")

        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        name = sys.stdin.readline().strip("\n")
        if name != "":
            print(f"Saving data to '{name}'")
            create_file(name, n_content)
        else:
            print("Not saving data.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
    else:
        arg = sys.argv[1:]
        process(arg)
