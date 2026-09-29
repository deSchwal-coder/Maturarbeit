import numpy as np
import konstante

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
    
    def __str__(self):
        if self.bogenmass:
            einheit = "rad"
        else:
            einheit = "°"
            
        return f"{self.sequenz[0][0]}: {self.sequenz[0][1]}{einheit}, {self.sequenz[1][0]}: {self.sequenz[1][1]}{einheit}, {self.sequenz[2][0]}: {self.sequenz[2][1]}{einheit}"
    
    def __eq__(self, other):
        if not isinstance(other, Eulerwinkel):
            return NotImplemented
        return np.allclose(euler2mat(self), euler2mat(other))



def rotationsmatrix(achse: np.array, winkel_rad = float): # berechnet die Rotationsmatrix für eine Rotation um eine beliebige Achse und um einen beliebigen Winkel
    x = achse[0]
    y = achse[1]
    z = achse[2]
    
    s = np.round(np.sin(winkel_rad), konstante.nks)
    c = np.round(np.cos(winkel_rad), konstante.nks)
    
    # schiefsymmetrische Matrix
    K = np.array([
        [0, -z, y],
        [z, 0, -x],
        [-y, x, 0]])
    
    # dyadisches Produkt
    uuT = np.outer(achse, achse)
    
    # Rodrigues-Formel
    R = c * konstante.E + (1 - c) * uuT + s * K
    return R

def euler2mat(eulerwinkel: Eulerwinkel):
    matrizen = []
    for achse, winkel in eulerwinkel.sequenz:
        if eulerwinkel.bogenmass:
            w = winkel
        else:
            w = np.radians(winkel)
        
        if achse == "x":
            m = rotationsmatrix(np.array([1, 0, 0]), w)
        elif achse == "y":
            m = rotationsmatrix(np.array([0, 1, 0]), w)
        else:
            m = rotationsmatrix(np.array([0, 0, 1]), w)
        matrizen.append(m)
    
    matrix = matrizen[0] @ matrizen[1] @ matrizen[2]
    return matrix

def mat2euler(matrix: np.array):
    z = np.round(np.degrees(np.atan2(matrix[1][0], matrix[0][0])), konstante.nks)
    y = np.round(np.degrees(-np.asin(matrix[2][0])), konstante.nks)
    x = np.round(np.degrees(np.atan2(matrix[2][1], matrix[2][2])), konstante.nks)
    return Eulerwinkel("zyx", (z, y, x))
