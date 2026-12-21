#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temperature = int(temp_str)
    if temperature < 0:
        raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
    if temperature > 40:
        raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
    return temperature


def test_temperature() -> None:
    print("Input data is '25'")
    temperature = input_temperature("25")
    print(f"Temperature is now {temperature}°C\n")

    for temp_str in ("abc", "100", "-50"):
        print(f"Input data is '{temp_str}'")
        try:
            input_temperature(temp_str)
        except ValueError as v:
            print(f"Caught input_temperature error: {v}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
