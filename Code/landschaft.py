# Speicherort für die Punkte und Kanten, aus denen die Landschaft besteht.
import konstante
from mathematik import *
import pygame
import numpy as np

class Objekt:
    def __init__(self, form, ursprung, u, v, w):
        self.kanten = np.array(form[1])
        
        self.M = ursprung # Ursprung des lokalen Koordinatensystems
        # Einheitsvektoren des lokalen Koordinatensystems
        self.u = u 
        self.v = v
        self.w = w
        
        if not np.isclose(np.linalg.norm(self.u), 1) or not np.isclose(np.linalg.norm(self.v), 1) or not np.isclose(np.linalg.norm(self.w), 1): 
            # Überprüft die Beträge von U, V und W: np.isclose wird statt 'betrag == 1' verwendet, da die berechneten Beträge fast immer floats sein werden.
            raise ValueError("U, V und W müssen Einheitsvektoren sein!")
        if not np.isclose(np.dot(self.u, self.v), 0) or not np.isclose(np.dot(self.u, self.w), 0) or not np.isclose(np.dot(self.v, self.w), 0):
            # Überprüft, ob U, V und W senkrecht zueinander stehen
            raise ValueError("U, V und W müssen senkrecht zueinander stehen!")
        
        self.abstaende = np.array(form[0]) - self.M # Vektorabstand zwischen jedem Punkt und dem Ursprung
        # self.punkte_lokal speichert die Punktkoordinaten im lokalen Koordinatensystem
        self.punkte_lokal = self.abstaende @ self.orientation # Die Reihenfolge dieser Matrix-Vektor-Multiplikation ist umgekehrt, weil self.abstaende aus mehreren Zeilenvektoren besteht.
        
        self.bewegung = np.zeros(3, dtype=np.float64) # Bewegungsvektor
    
    @property
    def orientation(self):
        return np.column_stack((self.u, self.v, self.w)) # gibt die Basis des lokalen Systems in Koordinaten des globalen Systems an
    
    @property
    def punkte_global(self):
        return self.M + self.punkte_lokal @ self.orientation.T
            
    def rotieren(self, achse: np.array, winkel: float, type: str):
        
        if type == "matrix":
            R = rotationsmatrix(achse, winkel)
            self.u = R @ self.u
            self.v = R @ self.v
            self.w = R @ self.w
        elif type == "quaternion":
            q = get_quat(achse, winkel)
            self.u = ((q * vec2quat(self.u)) * q.konj).vektor()
            self.v = ((q * vec2quat(self.v)) * q.konj).vektor()
            self.w = ((q * vec2quat(self.w)) * q.konj).vektor()
    
    def bewegen(self):
        self.M += self.bewegung
    
    def draw(self, display, bildschirmflaeche, farbe, starke):
        for kante in self.kanten:
                p1 = bildschirmflaeche.bildpunkt(self.punkte_global[kante[0]])
                p2 = bildschirmflaeche.bildpunkt(self.punkte_global[kante[1]])
                if p1 is None or p2 is None:
                    continue
                pygame.draw.line(display, farbe, bildschirmflaeche.convert(p1), bildschirmflaeche.convert(p2), width=starke)
                

koordinaten_achsen = [ # form = [punkte, kanten]
    np.array([ # Punkte: Die Zahlen stehen für Koordinate
    [0, 0, 0], 
    [1, 0, 0], [0, 1, 0], [0, 0, 1], 
    [-1, 0, 0], [0, -1, 0], [0, 0, -1], 
    ]),
    
    np.array([ # Kanten: Die Zahlen stehen für die Indexe des Punktarrays.
    [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6],
    ])
]

wuerfel = [ # form = [punkte, kanten]
    np.array([ # Punkte: Die Zahlen stehen für Koordinate
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], 
    ]),
    
    np.array([ # Kanten: Die Zahlen stehen für die Indexe des Punktarrays.
    [0, 1], [1, 2], [2, 3], [3, 0],
    [4, 5], [5, 6], [6, 7], [7, 4],
    [0, 4], [1, 5], [2, 6], [3, 7],
    ])
]

pyramid = [
    np.array([
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0], 
    [0, 1, 0],   
    [0.5, 0.5, 1],
    ]), 
    
    np.array([    
    [0, 1], [1, 2], [2, 3], [3, 0],
    [0, 4], [1, 4], [2, 4], [3, 4]
    ])
]

flugzeug = [
    np.array([
        # Rumpf
        [0, 0, 0],    # 0 Nase
        [1, 0, 0.25],  # 1 Cockpit
        [2, 0, 0],    # 2 Flügelansatz vorne
        [3, 0, 0],    # 3 Flügelansatz hinten
        [5, 0, 0],   # 4 Heck
        # Flügel
        [2.5, -2.5, 0],   # 5 linke Flügelspitze
        [2.5, 2.5, 0],    # 6 rechte Flügelspitze
        [3, -2.5, 0],   # 7 linke Flügelhinterkante
        [3, 2.5, 0],    # 8 rechte Flügelhinterkante
        # Höhenleitwerk
        [4.5, -1, 0],   # 9 links
        [4.5, 1, 0],    # 10 rechts
        [5, -1, 0],  # 11 links hinten
        [5, 1, 0],   # 12 rechts hinten
        # Seitenleitwerk
        [4.5, 0, 1],    # 13 Finnenspitze vorne
        [5, 0, 1],   # 14 Finnenspitze hinten
    ]),

    np.array([
        # Rumpf
        [0, 1], [0, 2], [1, 2], [2, 3], [3, 4],
        # Flügel
        [2, 5], [2, 6],    # Vorderkante
        [5, 7], [6, 8],    # Flügelspitzen
        [3, 7], [3, 8],    # Hinterkante
        # Höhenleitwerk
        [4, 9], [4, 10],
        [9, 11], [10, 12],
        [4, 11], [4, 12],
        # Seitenleitwerk
        [4, 14], [14, 13], [13, 4],
    ])
]
