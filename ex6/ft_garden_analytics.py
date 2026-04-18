class Plant:
    # 🔹 Nested class for statistics
    class Stats:
        def __init__(self):
            self.grow = 0
            self.age = 0
            self.show = 0

        def display(self):
            print(f"Stats: {self.grow} grow, {self.age} age, {self.show} show")

    def __init__(self, name, height, age):
        self.name = name
        self._height = float(height)
        self._age = age
        self._stats = Plant.Stats()

    # 🔹 Static method
    @staticmethod
    def is_more_than_year(days):
        return days > 365

    # 🔹 Class method
    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0, 0)

    def grow(self):
        self._height += 8.0
        self._stats.grow += 1

    def age_one_day(self):
        self._age += 1
        self._stats.age += 1

    def show(self):
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")
        self._stats.show += 1


# 🌸 Flower
class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def bloom(self):
        self.bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


# 🌳 Tree
class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)
        self._shade_count = 0

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{round(self._height, 1)}cm long and "
            f"{round(self.trunk_diameter, 1)}cm wide."
        )
        self._shade_count += 1

    def show(self):
        super().show()
        print(f"Trunk diameter: {round(self.trunk_diameter, 1)}cm")


# 🌻 Seed (inherits from Flower)
class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def grow(self):
        super().grow()
        self.seeds += 1

    def age_one_day(self):
        super().age_one_day()
        self.seeds += 1

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


# 🔹 External function (not part of any class)
def display_stats(plant):
    print(f"[statistics for {plant.name}]")
    plant._stats.display()
    if isinstance(plant, Tree):
        print(f"{plant._shade_count} shade")


def main():
    print("=== Garden statistics ===")

    # === Static method
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_more_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_more_than_year(400)}")

    # === Flower
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    display_stats(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_stats(rose)

    # === Tree
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    display_stats(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)

    # === Seed
    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age_one_day()
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)

    # === Anonymous
    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_stats(unknown)


if __name__ == "__main__":
    main()