#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        str1 = input("Enter new coordinates as floats in format 'x,y,z': ")
        values = str1.split(",")
        if len(values) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(values[0].strip())
        except ValueError as v:
            print(f"Error on parameter '{values[0].strip()}': {v}")
            continue
        try:
            y = float(values[1].strip())
        except ValueError as v:
            print(f"Error on parameter '{values[1].strip()}': {v}")
            continue
        try:
            z = float(values[2].strip())
        except ValueError as v:
            print(f"Error on parameter '{values[2].strip()}': {v}")
            continue

        return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    c1 = get_player_pos()
    print(f"Got a first tuple: {c1}")
    print(f"It includes: X={c1[0]}, Y={c1[1]}, Z={c1[2]}")
    d: float = math.sqrt((0 - c1[0])**2 + (0 - c1[1])**2 + (0 - c1[2])**2)
    print(f"Distance to center: {round(d, 4)}")

    print("\nGet a second set of coordinates")
    c2 = get_player_pos()
    d = math.sqrt((c2[0] - c1[0])**2 + (c2[1] - c1[1])**2 + (c2[2] - c1[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(d, 4)}")
