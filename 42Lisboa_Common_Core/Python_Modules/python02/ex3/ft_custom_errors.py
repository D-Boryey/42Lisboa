#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def check_plant() -> None:
    raise PlantError("The tomato plant is wilting!")


def check_water() -> None:
    raise WaterError("Not enough water in the tank!")


def test_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    try:
        check_plant()
    except PlantError as p:
        print(f"Caught PlantError: {p}")
    print("\nTesting WaterError...")
    try:
        check_water()
    except WaterError as w:
        print(f"Caught WaterError: {w}")
    print("\nTesting catching all garden errors...")
    for check in (check_plant, check_water):
        try:
            check()
        except GardenError as g:
            print(f"Caught GardenError: {g}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_errors()
