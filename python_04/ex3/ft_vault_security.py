def secure_archive(
            name: str,
            mode: str = "read",
            content: str = ""
        ) -> tuple[bool, str]:
    if mode == "read":
        try:
            with open(name, "r") as file:
                return (True, file.read())
        except (OSError, UnicodeEncodeError, MemoryError) as err:
            return (False, str(err))
    elif mode == "write":
        try:
            with open(name, "w") as file:
                file.write(content)
                return (True, "Content successfully written to file")
        except (OSError, UnicodeEncodeError, MemoryError) as err:
            return (False, str(err))
    return (False, f"Invalid action '{mode}', use 'read' or 'write'")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("hello"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    bol, content = secure_archive("hi")
    print((bol, content))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("hola", "write", content))
