class Plant():
    def __init__(self, name, height, age):
        self.name = name
        self.height = float(height)
        self.age = age

    def grow(self):
        self.height += 0.8
    
    def age_one_day(self):
        self.age += 1

    def show(self):
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

def main():
    print("=== Plant Factory Output ===")

    plants = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120),
    ]

    for plant in plants:
        print("Created:", end = " ")
        plant.show()

if __name__ == "__main__":
    main()