import numpy as np

class Bildschirmebene:
    def __init__(self, M: np.array, U: np.array, V: np.array):
        self.M = M # Ebenemittelpunkt
        self.U = U # Eineitsvektor
        self.V = V # Einheitsvektor
        self.N = np.cross(U, V) # Normalvektor zur Ebene
        self.N = self.N / np.linalg.norm(self.N)

        d = 1 # Distanz zwischen dem Ebenemittelpunkt M und dem Augenpunkt A
        self.A = self.M + self.N*d


    
def verbindungsvektor(punkt1: np.array, punkt2: np.array): # Gibt den Richtungsvektor einer Gerade durch zwei Puntke
    verbindung = np.array(punkt2 - punkt1)
    betrag = np.linalg.norm(verbindung)
    return verbindung / betrag


bildschirm = Bildschirmebene(np.array([3, -4, 2]), np.array([1, 0, 0]), np.array([0, 0, 1]))
print(bildschirm.U)
bildschirm.U = np.array([0, 1, 0])
print(bildschirm.U)
