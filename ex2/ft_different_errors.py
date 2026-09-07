#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    result: float = 0
    if operation_number == 0:
        int("abc")

    elif operation_number == 1:
        result = 10 / 0

    elif operation_number == 2:
        open("/non/existent/file")

    elif operation_number == 3:
        result = "temperature: " + 25

    else:
        result += 0
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for operation_number in range(5):
        print(f"Testing operation {operation_number}")

        try:
            garden_operations(operation_number)
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")
        else:
            print("Operation completed successefully")
    print()
    print("All errors types tested sucessefully!")


if __name__ == "__main__":
    test_error_types()
