#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    value: int = int(temp_str)
    return value


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()

    print("Input data is '25'")
    print(f"Temperature is now {input_temperature('25')}°C")
    print()

    print("Input data is 'abc'")
    try:
        print(f"Temperature is now {input_temperature('abc')}°C")
    except ValueError:
        print("Caught input_temperature error: "
              "invalid literal for int() with base 10 'abc'")


if __name__ == "__main__":
    test_temperature()
    print()
    print("All tests completed - program didn't crash!")
