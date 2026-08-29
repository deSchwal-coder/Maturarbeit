import numpy as np

class Bildschirmebene:
    def __init__(self, M: np.array, U: np.array, V: np.array):
        self.M = M # Ebenemittelpunkt
        self.U = U # Eineitsvektor
        self.V = V # Einheitsvektor
        self.N = -np.cross(U, V) # Normalvektor zur Ebene
        self.N = self.N / np.linalg.norm(self.N)

        self.d = 1 # Distanz zwischen dem Ebenemittelpunkt M und dem Augenpunkt A
        self.A = self.M - self.N*self.d
        
    def bildpunkt(self, P: np.array):
        # Berechnet den Bildpunkt B, der als der Schnittpunkt des Sehstrahls von A nach P und der Bildschirmebene definiert ist.
        # Siehe Code\Erklärungen\Bildpunktberechnung.md für die Herleitung der Formel
        M_P = P - self.M
        t = self.d / (self.d + np.dot(M_P, self.N))
        B = self.M - self.d*self.N + t * (self.d*self.N + M_P)
        M_B = B - self.M
        x, y = np.dot(M_B, self.U), np.dot(M_B, self.V)
        return np.array([x, y])
        


    
def richtungsvektor(punkt1: np.array, punkt2: np.array): # Gibt den Richtungsvektor einer Gerade durch zwei Puntke
    verbindung = np.array(punkt2 - punkt1)
    betrag = np.linalg.norm(verbindung)
    return verbindung / betrag


