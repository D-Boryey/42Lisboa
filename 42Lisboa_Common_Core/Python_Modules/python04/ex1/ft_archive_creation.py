#!/usr/bin/env python3

import sys
import typing


def get_ancient_text() -> tuple[str, bool]:
    success: bool = True
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return "", False
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO[str] = open(sys.argv[1], "r")
    except OSError as o:
        print(f"Error opening file '{sys.argv[1]}': {o}")
        return "", False
    try:
        text: str = file.read()
        print("---\n")
        print(text)
        print("---")
    except UnicodeDecodeError as u:
        print(f"Error reading file {sys.argv[1]}: {u}")
        success = False
    finally:
        file.close()
        print(f"File '{sys.argv[1]}' closed.")
    if (success):
        return (text, success)
    else:
        return ("", success)


def write_text(text: str) -> None:
    print("Transform data: ")
    lines = text.splitlines()
    text = ""
    for line in lines:
        text += line + "#\n"
    print("---\n")
    print(text)
    print("---")
    try:
        file_name = input("Enter new file name (or empty): ")
    except (KeyboardInterrupt, EOFError):
        print("Not saving data.\n")
        return
    print(f"Saving data to '{file_name}'")
    try:
        new_file: typing.IO[str] = open(file_name, "w")
    except OSError as o:
        print(f"Error opening file '{file_name}': {o}")
        print("Data not saved.")
        return
    try:
        try:
            new_file.write(text)
        finally:
            new_file.close()
    except OSError as o:
        print(f"Error writting to '{file_name}': {o}")
        print("Data not saved.")
    else:
        print(f"Data saved in file '{file_name}'")


if __name__ == "__main__":
    result = get_ancient_text()
    if (result[1]):
        write_text(result[0])
