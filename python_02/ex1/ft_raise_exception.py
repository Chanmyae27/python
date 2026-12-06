def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature() -> None:
    values = ['25', 'abc', '100', '-50']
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
