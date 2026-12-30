#!/usr/bin/env python3

import sys


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inv: dict[str, int] = {}

    for arg in sys.argv[1:]:
        try:
            item, quantity_str = arg.split(':', 1)
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if item in inv:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            quantity = int(quantity_str)
        except ValueError:
            print(f"Quantity error for '{item}': invalid literal for int() "
                  f"with base 10: '{quantity_str}'")
            continue

        inv[item] = quantity

    print(f"Got inventory: {inv}")
    print(f"Item list: {list(inv.keys())}")

    total_quantity = sum(inv.values())
    print(f"Total quantity of the {len(inv)} items: {total_quantity}")

    if inv:
        for item in inv:
            if total_quantity == 0:
                percentage = 0.0
            else:
                percentage = round(inv[item] / total_quantity * 100, 1)
            print(f"Item {item} represents {percentage}%")

        max_quantity = inv[list(inv.keys())[0]]
        most_item = list(inv.keys())[0]
        min_quantity = inv[list(inv.keys())[0]]
        least_item = list(inv.keys())[0]

        for item in inv:
            if inv[item] > max_quantity:
                max_quantity = inv[item]
                most_item = item
            if inv[item] < min_quantity:
                min_quantity = inv[item]
                least_item = item

        print(f"Item most abundant: {most_item} "
              f"with quantity {max_quantity}")
        print(f"Item least abundant: {least_item} "
              f"with quantity {min_quantity}")
    else:
        print("Item most abundant: None with quantity 0")
        print("Item least abundant: None with quantity 0")

    inv.update({"magic_item": 1})
    print(f"Updated inventory: {inv}")
