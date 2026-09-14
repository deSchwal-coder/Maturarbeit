# Speicherort für die Punkte und Kanten, aus denen die Landschaft besteht.
import numpy as np

class Landschaft:
    def __init__(self, punkte, kanten):
        self.punkte = punkte
        self.kanten = kanten
        
        
punkte = np.array([ # Die Zahlen sind Koordinaten.
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], # Unterseite
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]  # Oberseite
])

kanten = np.array([ # Die Zahlen sind die Indexe des Punkt-Arrays.
    [0, 1], [1, 2], [2, 3], [3, 0], # untere Kanten
    [4, 5], [5, 6], [6, 7], [7, 4], # obere Kanten
    [0, 4], [1, 5], [2, 6], [3, 7]  # vertikale Kanten
])

achsen = np.array([ # Koordinatenachsen
    [0, 0, 0], [2, 0, 0], [0, 2, 0], [0, 0, 2]
])

bildschirm = np.array([
    [-2, -5, 2], # Bildschirmmittelpunkt M
    [1, 0, 0], # Einheitsvektor U
    [0, 0, 1], # Einheitsvektor V
    [1, 6, 6] # [Distanz d zwischen Auge und Bildschirm, Bildschirmbreite, Bildschirmhöhe]
])