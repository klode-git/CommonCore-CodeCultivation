class Plant():
    def __init__(self, name, height, age):
        self.name = name

        if height < 0:
            print(f"{name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age

    # --- Setters ---
    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(height)
            print(f"Height updated: {round(self._height, 1)}cm")
        
    def set_age(self, age):
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")
    
    # --- Getters ---
    def get_height(self):
        return self._height
    
    def get_age(self):
        return self._age
    
    def show(self):
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

def main():
    print("=== Garden Security System ===")

    plant = Plant("Rose", 15, 10)
    print("Plant created:", end = " ")
    plant.show()

    # valid
    plant.set_height(25)
    plant.set_age(30)

    # invalid
    plant.set_height(-10)
    plant.set_age(-10)

    print("Current state:", end = " ")
    plant.show()

if __name__ == "__main__":
    main()