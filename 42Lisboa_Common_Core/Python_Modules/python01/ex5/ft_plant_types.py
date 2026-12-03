#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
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
        self._name = name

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
        print(f"{self._name}: {self._height}cm, {self._age} days old")

class Flower(Plant):
    def __init__(self, name, height, age, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = 0

    def bloom(self) -> None:
        if self.blooming == 1:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")
            print(f"[asking the {self._name} to bloom]")
            self.blooming = 1

class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.shade = 0

    def produce_shade(self) -> None:
        if self.shade == 1:
            print(f"Tree {self._name} now produces a shade of {self._height}cm long \
and {self.trunk_diameter}cm wide.")
        else:
            print(f"[asking the {self._name} to produce shade]")
            self.shade = 1

class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


def main() -> None:
    rose: Flower = Flower("Rose", 15.5, 14, "Pink")
    rose.show()

if __name__=="__main__":
    main()