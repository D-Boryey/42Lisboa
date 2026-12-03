#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 1.46

    def advance_age(self) -> None:
        self.age += 1


def main() -> None:
    rose: Plant = Plant("Rose", 67.7, 30)
    start_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    days = range(1, 8, 1)
    for n in days:
        print(f"=== Day {n} ===")
        rose.grow()
        rose.advance_age()
        rose.show()
    end_height = rose.height
    print(f"Growth this week: {round(end_height - start_height, 2)}cm")


if __name__ == "__main__":
    main()
