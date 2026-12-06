def greeting(name: str, height: int, age: int) -> None:
    name = name
    height = height
    age = age
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    greeting("Rose", 25, 30)
