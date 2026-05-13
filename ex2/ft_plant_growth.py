
class Plant:
    def __init__(self) -> None:
        self.name = ""
        self.height = 0.0
        self.days_old = 0
        self.growth_rate = 0.8

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: {self.height}cm, "
            f"{self.days_old} days old"
        )

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age_one_day(self) -> None:
        self.days_old += 1


if __name__ == "__main__":
    day = 1
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.days_old = 30
    rose.growth_rate = 0.8
    print("=== Garden Plant Growth ===")
    rose.show()
    initial_height: float = rose.height
    while day < 8:
        rose.grow()
        rose.age_one_day()
        print(f"=== Day {day} ===")
        rose.show()
        day += 1
    growth = round(rose.height - initial_height, 1)
    print(f"Growth this week: {growth}cm")
