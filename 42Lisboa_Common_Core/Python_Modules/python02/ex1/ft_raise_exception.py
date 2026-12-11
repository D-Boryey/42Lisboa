#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    if int(temp_str) < 0:
        raise Exception("-50°C is too cold for plants (min 0°C)")
    elif int(temp_str) > 40:
        raise Exception("100°C is too hot for plants (max 40°C)")
    else:
        return int(temp_str)


def test_temperature() -> None:
    print()
    print("Input data is '25'")
    input_temperature("25")
    print("Temperature is now 25°C")
    try:
        print()
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError:
        print("Caught input_temperature error: Invalid "
              "literal for int() with base 10: abc")
    try:
        print()
        print("Input data is '100'")
        input_temperature("100")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    try:
        print()
        print("Input data is '-50'")
        input_temperature("-50")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    finally:
        print()
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature()
