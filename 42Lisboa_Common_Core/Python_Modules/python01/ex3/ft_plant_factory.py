#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"Created: {self.name}: \
{round(self.height, 1)}, {self.age} days old")


def main() -> None:
    rose: Plant = Plant("Rose", 25.9, 30)
    sunflower: Plant = Plant("Sunflower", 80.6, 45)
    cactus: Plant = Plant("Cactus", 154.1, 120)
    lavender: Plant = Plant("Lavender", 36.5, 14)
    tulip: Plant = Plant("Tulip", 12.3, 27)

    print("=== Plant Factory ===")
    rose.show()
    sunflower.show()
    cactus.show()
    lavender.show()
    tulip.show()


if __name__ == "__main__":
    main()
