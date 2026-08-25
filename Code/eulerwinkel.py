import numpy as np


class Eulerwinkel:
    def __init__(self, reihenfolge: str, winkel: tuple, bogenmass: bool = False):
        self.achsen = {"x", "y", "z"}
        reihenfolge = reihenfolge.lower()
        
        if len(reihenfolge) != 3 or len(winkel) != 3:
            raise ValueError("'reihenfolge' und 'winkel' müssen beide je 3 Elemente haben!")
        
        for achse in reihenfolge:
            if achse not in self.achsen:
                raise ValueError("'reihenfolge' darf nur 'x', 'y' und 'z' erhalten!")
        
        if reihenfolge[0] == reihenfolge[1] or reihenfolge[1] == reihenfolge[2]:
            raise ValueError("Aufeinanderfolgende Rotationsachsen dürfen NICHT identisch sein!")
        
        self.bogenmass = bogenmass
        
        self.sequenz = [(reihenfolge[i], float(winkel[i])) for i in range(3)]
        
    @property
    def dreh1(self):
        return self.sequenz[0]
 
    @property
    def dreh2(self):
        return self.sequenz[1]
 
    @property
    def dreh3(self):
        return self.sequenz[2]
    
    def rotationsmatrix(self):
        matrizen = []
        for achse, winkel in self.sequenz:
            if self.bogenmass:
                w = winkel
            else:
                w = np.radians(winkel)
            matrizen.append(elementarmatrix(achse, w))
        
        rotationsmatrix = matrizen[0] @ matrizen[1] @ matrizen[2]
        return rotationsmatrix
    
    def __str__(self):
        if self.bogenmass:
            einheit = "rad"
        else:
            einheit = "°"
            
        return f"{self.sequenz[0][0]}: {self.sequenz[0][1]}{einheit}, {self.sequenz[1][0]}: {self.sequenz[1][1]}{einheit}, {self.sequenz[2][0]}: {self.sequenz[2][1]}{einheit}"
    
    def __eq__(self, other):
        if not isinstance(other, Eulerwinkel):
            return NotImplemented
        return np.allclose(self.rotationsmatrix(), other.rotationsmatrix())
    
    
def elementarmatrix(achse: str, winkel_rad = float): # Definiert die Rotationsmatrizen für Rotationen um die Grundachsen
    nks = 15 # Anzahl Nachkommastellen, auf die gerundet wird.
    c = np.round(np.cos(winkel_rad), nks)
    s = np.round(np.sin(winkel_rad), nks)
    if achse == "x":
        # Rotation um die x-Achse
        return np.array([[1, 0, 0],
                            [0, c, -s],
                            [0, s, c]])
            
    if achse == "y":
        # Rotation um die y-Achse
        return np.array([[c, 0, s],
                            [0, 1, 0],
                            [-s, 0, c]])
            
    if achse == "z":
        # Rotation um die z-Achse
        return np.array([[c, -s, 0],
                            [s, c, 0],
                            [0, 0, 1]])


orientation = Eulerwinkel("xzx", (90, 70, 0))
print(orientation)
print(orientation.rotationsmatrix())


