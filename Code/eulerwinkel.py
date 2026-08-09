import numpy as np

class Eulerwinkel:
    def __init__(self, reihenfolge: str, winkel: tuple):
        self.dreh1 = (reihenfolge[0], winkel[0])
        self.dreh2 = (reihenfolge[1], winkel[1])
        self.dreh3 = (reihenfolge[2], winkel[2])
    
    def __str__(self):
        return f"{self.dreh1[0]}: {self.dreh1[1]}\n{self.dreh2[0]}: {self.dreh2[1]}\n{self.dreh3[0]}: {self.dreh3[1]}"





orientation = Eulerwinkel("zxy", (30, 40, 5))
print(orientation)

