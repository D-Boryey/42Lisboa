#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print()
    print("Input data is '25'")
    input_temperature("25")
    print("Temperature is now 25°C")
    print()
    try:
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError:
        print("Caught input_temperature error: Invalid "
              "literal for int() with base 10: abc")
    finally:
        print()
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
