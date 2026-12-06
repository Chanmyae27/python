def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    values = ['25', 'abc']
    print("=== Garden Temperature ===")
    print()
    for value in values:
        print(f"Input data is '{value}'")
        try:
            temp = input_temperature(value)
            print(f"Temperature is now {temp}°C")
        except ValueError as v:
            print("Caught input_temperature error: ", v)
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
