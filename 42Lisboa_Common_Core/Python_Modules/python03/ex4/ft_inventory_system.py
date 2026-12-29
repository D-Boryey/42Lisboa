#!/usr/bin/env python3

import sys


def find_max(inv: dict[str, int]) -> int:
    max = 0
    for value in inv.values():
        if value > max:
            max = value
    return max


def find_min(inv: dict[str, int]) -> int:
    min = find_max(inv)
    for value in inv.values():
        if (value < min):
            min = value
    return min


def find_item(inv: dict[str, int], quantity: int) -> str:
    for item in inv:
        if quantity == inv[item]:
            return item
    return "None"


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inv: dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            item, quantity_str = arg.split(':', 1)
        except ValueError:
            print(f"Error - Invalid parameter '{arg}'")
            continue
        try:
            quantity = int(quantity_str)
        except ValueError as v:
            print(f"Quantity error for '{item}': {v}")
            continue
        try:
            if quantity < 0:
                raise ValueError("Quantity can't be negative - rejected")
        except ValueError as v:
            print(f"{v}")
            continue
        if item in inv:
            print(f"Redundant item '{item}' - discarding")
            continue
        inv.update({item: quantity})
    print(f"Got inventory: {inv}")
    print(f"Item list: {list(inv.keys())}")
    sum_items = len(inv)
    sum_quantity = sum(inv.values())
    max_quantity = find_max(inv)
    min_quantity = find_min(inv)
    if max_quantity < 1:
        max_quantity = 0
    if min_quantity < 1:
        min_quantity = 0
    print(f"Total quantity of the {sum_items} items: {sum_quantity}")
    print(f"Item most abundant: {find_item(inv, max_quantity)} "
          f"with item quantity {find_max(inv)}")
    print(f"Item least abundant: {find_item(inv, min_quantity)} "
          f"with item quantity {find_min(inv)}")
    try:
        for item in inv:
            print(f"Item {item} represents "
                  f"{round(inv[item] / sum_quantity * 100, 1)}%")
    except ZeroDivisionError as z:
        print(f"Can't calculate percentages when total quantity = 0: {z}")
    inv.update({"magic_item": 1})
    print(f"Updated inventory: {inv}")
