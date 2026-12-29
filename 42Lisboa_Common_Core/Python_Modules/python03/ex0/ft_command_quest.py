#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    i = 0
    for arg in sys.argv:
        if i == 0:
            print(f"Program name: {arg}")
        else:
            print(f"Argument {i}: {arg}")
        i += 1
    print(f"Total arguments: {len(sys.argv)}")
