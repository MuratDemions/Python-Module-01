class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._growth_rate: float = 0.8

        if height < 0:
            print(f"{name.capitalize()}: Error, height can't be negative")
            self._height: float = 0.0
        else:
            self._height = height
        if age < 0:
            print(f"{name.capitalize()}: Error, age can't be negative")
            self._age: int = 0
        else:
            self._age = age

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self.get_height()}cm, "
            f"{self.get_age()} days old"
        )

    def grow(self) -> None:
        self._height = round(self.get_height() + self._growth_rate, 1)

    def age_one_day(self) -> None:
        self._age = self.get_age() + 1

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(
                f"{self._name.capitalize()}: "
                "Error, height can't be negative"
            )
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {int(height)}cm")

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if age < 0:
            print(
                f"{self._name.capitalize()}: "
                "Error, age can't be negative"
            )
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-5.0)
    rose.set_age(-10)
    print()
    print("Current state: ", end="")
    rose.show()
