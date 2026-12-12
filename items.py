class Item:
    def __init__(self, name: str, weight: float):
        self.name = name
        self.weight = weight

    def __str__(self):
        return self.name

Baget = Item("Baget from musorka", 1.2)
print(Baget)