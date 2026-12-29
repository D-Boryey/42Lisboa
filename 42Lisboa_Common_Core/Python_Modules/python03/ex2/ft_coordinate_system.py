#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        str1 = input("Enter new coordinates as float in format 'x,y,z': ")
        try:
            str_x, str_y, str_z = str1.split(",")
        except ValueError:
            print("Invalid Syntax")
            continue
        try:
            x = float(str_x)
        except ValueError as v:
            print(f"Error on parameter '{str_x}': {v}")
            continue
        try:
            y = float(str_y)
        except ValueError as v:
            print(f"Error on parameter '{str_y}': {v}")
            continue
        try:
            z = float(str_z)
        except ValueError as v:
            print(f"Error on parameter '{str_z}': {v}")
            continue
        cords1: tuple[float, float, float] = (x, y, z)
        break
    return cords1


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
