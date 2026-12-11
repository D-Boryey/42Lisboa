#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 100 / 0
    elif operation_number == 2:
        open("non/existent/file.txt", "r")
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
        print(f"Caught {z}: division by zero")

    print("Testing operation 2...")
    try:
        garden_operations(2)
    except FileNotFoundError as f:
        print(f"Caught {f}: [Errno 2] No such file or directory:"
              " '/non/existent/file'")

    print("Testing operation 3...")
    try:
        garden_operations(3)
    except TypeError as t:
        print(f"Caught {t}: can only concatenate str (not \"int\") to str")

    print("Testing operation 4...")
    garden_operations(4)
    print("Testing multiple errors in a single try block...")
    try:
        garden_operations(0)
        garden_operations(1)
        garden_operations(2)
        garden_operations(3)
    except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
        print(f"Caught {type(e).__name__}: {e}")
    print("Operation completed successfully\n")
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
