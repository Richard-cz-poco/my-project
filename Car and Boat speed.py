# Vehicle Classes (Car & Boat) 🚗⛵
Tohle je můj projekt "Car and Boat speed".
Kód definuje dvě třídy, auto a loď, a ukáže maximální rychlost auta a lodě.
V kódu využívám třídy class Car a class Boat.
Pomocí konstruktoru __init__ ukládám při vytvoření objektu jeho maximální rychlost.
Pro přehledný textový výpis používám metodu __str__.
Nakonec podmínkou if __name__ == '__main__': zajišťuji,
že se ukázka s vytvořením obou objektů spustí při přímém spuštění souboru,
a výsledky vypisuji uživateli funkcí print.
    
class Car:
    def __init__(self, max_speed, unit):
        self.max_speed = max_speed
        self.unit = unit

    def __str__(self):
        return f"Car with the maximum speed of {self.max_speed} {self.unit}"


class Boat:
    def __init__(self, max_speed):
        self.max_speed = max_speed

    def __str__(self):
        return f"Boat with the maximum speed of {self.max_speed} knots"
if __name__ == '__main__':
    car = Car(120, "km/h")
    print(car)
    boat = Boat(82)
    print(boat)
        
