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
            
            if achse == "x":
                m = matrix(np.array([1, 0, 0]), w)
            elif achse == "y":
                m = matrix(np.array([0, 1, 0]), w)
            else:
                m = matrix(np.array([0, 0, 1]), w)
            matrizen.append(m)
        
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



def matrix(achse: np.array, winkel_rad = float): # berechnet die Rotationsmatrix für eine Rotation um eine beliebige Achse und um einen beliebigen Winkel
    x = achse[0]
    y = achse[1]
    z = achse[2]
    
    # schiefsymmetrische Matrix
    K = np.array([
        [0, -z, y],
        [z, 0, -x],
        [-y, x, 0]])
    
    # dyadisches Produkt
    uuT = np.outer(achse, achse)
    
    # Rodrigues-Formel
    R = np.cos(winkel_rad) * E + (1 - np.cos(winkel_rad)) * uuT + np.sin(winkel_rad) * K
    return R

# Einheitsmatrix
E = np.eye(3)
