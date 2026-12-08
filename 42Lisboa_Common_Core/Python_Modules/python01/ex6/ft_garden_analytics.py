#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self.stats = self.plant_stats()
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

    def show(self) -> None:
        self.stats.show += 1
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def age(self, days: int) -> None:
        self._age += days
        self.stats.age += 1

    def grow(self, cm: float) -> None:
        self._height += cm
        self.stats.grow += 1

    def show_stats(self) -> None:
        self.stats.show_stats()

    @staticmethod
    def year_old(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    class plant_stats:
        def __init__(self) -> None:
            self.grow = 0
            self.age = 0
            self.show = 0

        def show_stats(self) -> None:
            print(f"Stats: {self.grow} grow, {self.age} age, {self.show} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = 0

    def bloom(self) -> None:
        if self.blooming == 1:
            self.blooming = 0
        else:
            self.blooming = 1

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.blooming == 1:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, he: float, age: int, tr_dia: float) -> None:
        super().__init__(name, he, age)
        self.trunk_diameter = tr_dia
        self.shading = 0
        self.tree_stats = self.TreeStats()

    def produce_shade(self) -> None:
        self.tree_stats.shade += 1
        if self.shading == 1:
            print(f"Tree {self._name} now produces a shade of \
{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide.")
        else:
            self.shading = 1
            print(f"Tree {self._name} now produces a shade of \
{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def show_stats(self) -> None:
        super().show_stats()
        self.tree_stats.show_stats()

    class TreeStats:
        def __init__(self) -> None:
            self.shade = 0

        def show_stats(self) -> None:
            print(f" {self.shade} shade")


class Vegetable(Plant):
    def __init__(self, name: str, he: float, a: int, ha: str, n: int) -> None:
        super().__init__(name, he, a)
        self.harvest_season = ha
        self.nutritional_value = n

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)

    def show(self) -> None:
        super().show()
        if self.blooming == 0:
            self.seed_count = 0
        else:
            self.seed_count = 42
        print(f" Seeds: {self.seed_count}")


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Garden year-old")
    year1 = Plant.year_old(30)
    year2 = Plant.year_old(400)
    print(f"Is 30 days more than a year? -> {year1}")
    print(f"Is 400 days more than a year? -> {year2}")
    print("")

    print("=== Flower")
    rose: Flower = Flower("Rose", 15, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    rose.show_stats()
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    rose.show_stats()
    print("")

    print("=== Tree")
    oak: Tree = Tree("Oak", 200, 365, 5)
    oak.show()
    print("[statistics for Oak]")
    oak.show_stats()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    oak.show_stats()
    print("")

    print("=== Seed")
    sunflower: Seed = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    sunflower.show_stats()
    print("")

    print("=== Anonymous")
    anonymous: Plant = Plant.anonymous()
    anonymous.show()
    print("[statitics for Unknown plant]")
    anonymous.show_stats()


if __name__ == "__main__":
    main()
