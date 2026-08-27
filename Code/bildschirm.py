import numpy as np

class Bildschirmebene:
    def __init__(self, M: np.array, U: np.array, V: np.array):
        self.M = M # Ebenemittelpunkt
        self.U = U # Eineitsvektor
        self.V = V # Einheitsvektor
        self.N = np.cross(U, V) # Normalvektor zur Ebene
        self.N = self.N / np.linalg.norm(self.N)

        self.d = 1 # Distanz zwischen dem Ebenemittelpunkt M und dem Augenpunkt A
        self.A = self.M + self.N*self.d
        
    def bildpunkt(self, P: np.array):
        # Berechnet den Bildpunkt B, der als der Schnittpunkt des Sehstrahls von A nach P und der Bildschirmebene definiert ist.
        M_P = richtungsvektor(self.M, P)
        t = self.d / (self.d + np.dot(M_P, self.N))
        B = self.M - self.d*self.N + t * (self.d*self.N + M_P)
        M_B = richtungsvektor(self.M, B)
        x, y = np.dot(M_B, self.U), np.dot(M_B, self.V)
        return B, np.array([x, y])
        


    
def richtungsvektor(punkt1: np.array, punkt2: np.array): # Gibt den Richtungsvektor einer Gerade durch zwei Puntke
    verbindung = np.array(punkt2 - punkt1)
    betrag = np.linalg.norm(verbindung)
    return verbindung / betrag


bildschirm = Bildschirmebene(np.array([3, -4, 2]), np.array([1, 0, 0]), np.array([0, 0, 1]))
print(bildschirm.A)
print(bildschirm.bildpunkt(np.array([0, 0, 0])))

