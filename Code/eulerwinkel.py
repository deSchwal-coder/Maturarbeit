import numpy as np

class Eulerwinkel:
    def __init__(self, reihenfolge: str, winkel: tuple):
        self.e = (reihenfolge[0], winkel[0])
        self.z = (reihenfolge[1], winkel[1])
        self.d = (reihenfolge[2], winkel[2])
    
    def __str__(self):
        return f"{self.e[0]}: {self.e[1]}\n{self.z[0]}: {self.z[1]}\n{self.d[0]}: {self.d[1]}"





orientation = Eulerwinkel("zxy", (30, 40, 5))
print(orientation)

