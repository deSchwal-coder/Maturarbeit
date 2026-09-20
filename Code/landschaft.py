# Speicherort für die Punkte und Kanten, aus denen die Landschaft besteht.
import numpy as np

class Landschaft:
    def __init__(self, punkte, kanten):
        self.punkte = punkte
        self.kanten = kanten
        
        
punkte = np.array([ # Die Zahlen sind Koordinaten.
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], # Unterseite
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1],  # Oberseite
    
    # Pyramid
    [2, 3, 0],
    [2, 5, 0],
    [4, 5, 0], 
    [4, 3, 0],   
    [3, 3, 2] 
])

kanten = np.array([ # Die Zahlen sind die Indexe des Punkt-Arrays.
    [0, 1], [1, 2], [2, 3], [3, 0], # untere Kanten
    [4, 5], [5, 6], [6, 7], [7, 4], # obere Kanten
    [0, 4], [1, 5], [2, 6], [3, 7],  # vertikale Kanten
    
    [8, 9], [9, 10], [10, 11], [11, 8],
    [8, 12], [9, 12], [10, 12], [11, 12]
])

achsen = np.array([ # Koordinatenachsen
    [0, 0, 0], [2, 0, 0], [0, 2, 0], [0, 0, 2]
])

bildschirm = np.array([
    [2.0, -10.0, 4.0], # Bildschirmmittelpunkt M
    [1, 0, 0], # Einheitsvektor U
    [0, 0, 1], # Einheitsvektor V
    [6, 6, 6] # [Distanz d zwischen Auge und Bildschirm, Bildschirmbreite, Bildschirmhöhe]
])