#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    value: int = int(temp_str)
    if value > 40:
        raise ValueError(f"{value}°C is too hot for plants (max 40°C)")
    if value < 0:
        raise ValueError(f"{value}°C is too cold for plants (min 0°C)")
    return value


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()

    print("Input data is '25'")
    print(f"Temperature is now {input_temperature('25')}°C")
    print()

    print("Input data is 'abc'")
    try:
        print(f"Temperature is now {input_temperature('abc')}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")
    print()

    print("Input data is '100'")
    try:
        print(f"Temperature is now {input_temperature('100')}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")
    print()

    print("Input data is '-50'")
    try:
        print(f"Temperature is now {input_temperature('-50')}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")


if __name__ == "__main__":
    test_temperature()
    print()
    print("All tests completed - program didn't crash!")
