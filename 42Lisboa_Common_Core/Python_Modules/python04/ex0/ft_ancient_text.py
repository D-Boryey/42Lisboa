#!/usr/bin/env python3

import sys
import typing


def get_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1], "r")
    except OSError as o:
        print(f"Error opening file '{sys.argv[1]}': {o}")
        return
    try:
        text: str = f.read()
        print("---\n")
        print(text)
        print("---")
    except UnicodeDecodeError as u:
        print(f"Error reading file {sys.argv[1]}: {u}")
    finally:
        f.close()
        print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    get_ancient_text()
