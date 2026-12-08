#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            self._age = 0
        else:
            self._age = age
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            self._height = 0.0
        else:
            self._height = height
        print(f"Plant created: {self._name}: \
{round(self._height, 1)}cm, {self._age} days old")

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def get_height(self) -> None:
        print(f"{self._name} is {self._height}cm tall")

    def get_age(self) -> None:
        print(f"{self._name} is {self._age} days old")

    def show(self) -> None:
        print(f"Current state: {self._name}: \
{round(self._height, 1)}cm, {self._age} days old")


def main() -> None:
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 14.9, 30)
    print("")
    rose.set_height(30.0)
    rose.set_age(15)
    print("")
    rose.set_age(-10)
    rose.set_height(-15)
    print("")
    rose.get_age()
    rose.get_height()
    print("")
    rose.show()


if __name__ == "__main__":
    main()
