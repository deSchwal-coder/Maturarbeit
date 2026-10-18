# Speicherort für die Punkte und Kanten, aus denen die Landschaft besteht.
import konstante
from mathematik import *
import pygame
import numpy as np

class Objekt:
    def __init__(self, form, b_1, b_2, b_3):
        self.kanten = np.array(form[1])
        
        self.M = np.array(form[2], dtype=float) # Ursprung des lokalen Koordinatensystems
        # Einheitsvektoren des lokalen Koordinatensystems
        self.b_1 = b_1 
        self.b_2 = b_2
        self.b_3 = b_3
        
        if not np.isclose(np.linalg.norm(self.b_1), 1) or not np.isclose(np.linalg.norm(self.b_2), 1) or not np.isclose(np.linalg.norm(self.b_3), 1): 
            # Überprüft die Beträge von U, V und W: np.isclose wird statt 'betrag == 1' verwendet, da die berechneten Beträge fast immer floats sein werden.
            raise ValueError("U, V und W müssen Einheitsvektoren sein!")
        if not np.isclose(np.dot(self.b_1, self.b_2), 0) or not np.isclose(np.dot(self.b_1, self.b_3), 0) or not np.isclose(np.dot(self.b_2, self.b_3), 0):
            # Überprüft, ob U, V und W senkrecht zueinander stehen
            raise ValueError("U, V und W müssen senkrecht zueinander stehen!")

        # self.punkte_lokal speichert die Punktkoordinaten im lokalen Koordinatensystem
        # np.array(form[0]) - self.M beinhaltet den Abstand zwischen einem Punkt und dem Ursprung für alle Punkte des Objektes
        self._punkte_lokal = (np.array(form[0]) - self.M) @ self.orientation # Die Reihenfolge dieser Matrix-Vektor-Multiplikation ist umgekehrt, weil np.array(form[0]) - self.M (die Vektorabstände) aus mehreren Zeilenvektoren besteht.
        
        self.bewegung = np.zeros(3, dtype=np.float64) # Bewegungsvektor
        
        self._original = [self.b_1, self.b_2, self.b_3].copy() # speichert die originelle Orientierung
        
        self._zaehler = 0
    
    @property
    def orientation(self):
        return np.column_stack((self.b_1, self.b_2, self.b_3)) # gibt die Basis des lokalen Systems in Koordinaten des globalen Systems an
    @orientation.setter
    def orientation(self, orientation):
        b_1, b_2, b_3 = orientation.T[0], orientation.T[1], orientation.T[2]
        self.b_1 = b_1
        self.b_2 = b_2
        self.b_3 = b_3
    
    @property
    def roll_nick_gier(self):
        return mat2euler(self.orientation, "zyx")
    
    @property
    def quaternion(self):
        return mat2quat(np.round(self.orientation, konstante.nks))
    
    @property
    def punkte_global(self):
        return self.M + self._punkte_lokal @ self.orientation.T
    
    def _orthonormalisieren(self): 
        u, _, vt = np.linalg.svd(self.orientation)
        self.orientation = u @ vt
    
    def rotieren_quat(self, quaternion):
        q_neu = (mat2quat(self.orientation) * quaternion) # Rechtsmultiplikation mit q
        q_neu.normieren()
        self.orientation = q_neu.quat2mat()
    
    def rotieren_matrix(self, matrix, orthonormalisieren=True):
        self.orientation = self.orientation @ matrix
        self._zaehler += 1
        if orthonormalisieren:
            if self._zaehler % 100 == 0:
                self._orthonormalisieren()
    
    def bewegen(self):
        self.M += self.bewegung
    
    def slerp(self, q1, q2, t):
        """q1, q2: Quaternion(w, x, y, z), normiert. t zwischen 0 und 1."""
        dot = np.dot(q1.vektor_4D, q2.vektor_4D)
        if dot < 0:                 # kürzesten Weg wählen
            q2 = -q2
            dot = -dot

        if dot > 0.9995:            # fast gleich: linear mischen
            q = q1 * (1 - t) + q2 * t
            q.normieren()
            return q

        omega = np.arccos(dot)
        so = np.sin(omega)
        return (q1 * np.sin((1 - t) * omega) + q2 * np.sin(t * omega)) / so
    
    def draw(self, display, bildschirmflaeche, farbe, starke):
        bild = [bildschirmflaeche.bildpunkt(p) for p in self.punkte_global]  # einmal pro Frame
        for a, b in self.kanten:
            p1, p2 = bild[a], bild[b]
            if p1 is None or p2 is None:
                continue
            pygame.draw.line(display, farbe,
                                bildschirmflaeche.convert(p1),
                                bildschirmflaeche.convert(p2), width=starke)
    
    def zurückstellen(self):
        self.b_1 = self._original[0]
        self.b_2 = self._original[1]
        self.b_3 = self._original[2]

class Gitter:
    def __init__(self, n, groesse):

        werte = (np.arange(n) - (n - 1) / 2) * groesse   # Alle Werte für die x- und y-Koordinaten der Gitterpunkte

        self.punkte = np.array([[x, y, 0] for x in werte for y in werte])
        
        self.kanten = []
        for i in range(n):
            for j in range(n):
                k = i * n + j                  # Index des Punkts (x, y)
                if j < n - 1:
                    self.kanten.append([k, k + 1])  # Kante in y-Richtung
                if i < n - 1:
                    self.kanten.append([k, k + n])  # Kante in x-Richtung
    
    def draw(self, display, bildschirmflaeche, farbe, starke):
        for kante in self.kanten:
                p1 = bildschirmflaeche.bildpunkt(self.punkte[kante[0]])
                p2 = bildschirmflaeche.bildpunkt(self.punkte[kante[1]])
                if p1 is None or p2 is None:
                    continue
                pygame.draw.line(display, farbe, bildschirmflaeche.convert(p1), bildschirmflaeche.convert(p2), width=starke)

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

flugzeug1_form = [
    np.array([
        # Rumpf
        [0, 0, 2],    # 0 Nase
        [1, 0, 2.25],  # 1 Cockpit
        [2, 0, 2],    # 2 Flügelansatz vorne
        [3, 0, 2],    # 3 Flügelansatz hinten
        [5, 0, 2],   # 4 Heck
        # Flügel
        [2.5, -2.5, 2],   # 5 linke Flügelspitze
        [2.5, 2.5, 2],    # 6 rechte Flügelspitze
        [3, -2.5, 2],   # 7 linke Flügelhinterkante
        [3, 2.5, 2],    # 8 rechte Flügelhinterkante
        # Höhenleitwerk
        [4.5, -1, 2],   # 9 links
        [4.5, 1, 2],    # 10 rechts
        [5, -1, 2],  # 11 links hinten
        [5, 1, 2],   # 12 rechts hinten
        # Seitenleitwerk
        [4.5, 0, 3],    # 13 Finnenspitze vorne
        [5, 0, 3],   # 14 Finnenspitze hinten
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
    ]),
    
    np.array([2.5, 0.0, 2.0]) # Mittelpunkt
]

flugzeug2_form = [
    np.array([
        [punkt[0] - 1, punkt[1] - 1, punkt[2] - 1] for punkt in flugzeug1_form[0]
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
    ]),
    
    np.array([1.5, -1.0, 1.0]) # Mittelpunkt
]
