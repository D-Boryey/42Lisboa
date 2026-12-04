#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height:.1f}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def get_height(self) -> None:
        print(f"{self._name} is {self._height:.1f}cm tall")

    def get_age(self) -> None:
        print(f"{self._name} is {self._age} days old")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name, height, age, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = 0

    def bloom(self) -> None:
        if self.blooming == 1:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")
            print(f"[asking the {self._name} to bloom]")
            self.blooming = 1

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        self.bloom()


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.shade = 0

    def produce_shade(self) -> None:
        if self.shade == 1:
            print(f"Tree {self._name} now produces a shade of \
{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide.")
        else:
            print(f"[asking the {self._name} to produce shade]")
            self.shade = 1

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name, height, age, harv: str, nutr: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harv
        self.nutritional_value = nutr

    def age_and_grow(self, days: int) -> None:
        print(f"[make {self._name} grow and age for {days} days]")
        self._age += days
        self._height += 1.5 * days
        self.nutritional_value += days

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.5, 14, "Pink")
    rose.show()
    rose.show()
    print("")
    print("=== Tree")
    oak: Tree = Tree("Oak", 450, 156, 45)
    oak.show()
    oak.produce_shade()
    print("")
    print("=== Vegetable")
    asparagus: Vegetable = Vegetable("Asparagus", 21.55, 8, "April", 0)
    asparagus.show()
    asparagus.age_and_grow(20)
    asparagus.show()


if __name__ == "__main__":
    main()
