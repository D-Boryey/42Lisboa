#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 100 / 0
    elif operation_number == 2:
        open("/non/existent/file", "r")
    elif operation_number == 3:
        _ = "abc" + 5
    else:
        return


def test_error_types() -> None:
    print("Testing operation 0...")
    try:
        garden_operations(0)
    except ValueError as v:
        print(f"Caught ValueError: {v}")

    print("Testing operation 1...")
    try:
        garden_operations(1)
    except ZeroDivisionError as z:
        print(f"Caught ZeroDivisionError: {z}")

    print("Testing operation 2...")
    try:
        garden_operations(2)
    except FileNotFoundError as f:
        print(f"Caught FileNotFoundError: {f}")

    print("Testing operation 3...")
    try:
        garden_operations(3)
    except TypeError as t:
        print(f"Caught TypeError: {t}")

    print("Testing operation 4...")
    garden_operations(4)
    print("Operation completed successfully")

    print("Testing multiple errors in a single try block...")
    try:
        garden_operations(0)
        garden_operations(1)
        garden_operations(2)
        garden_operations(3)
    except (ValueError, ZeroDivisionError, FileNotFoundError,
            TypeError) as error:
        print(f"Caught one of the expected errors: {error}")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
