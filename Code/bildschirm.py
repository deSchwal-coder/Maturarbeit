import numpy as np

class Bildschirmebene:
    def __init__(self, M: np.array, U: np.array, V: np.array):
        self.M = M # Ebenemittelpunkt
        self.U = U # Eineitsvektor
        self.V = V # Einheitsvektor
        if not np.linalg.norm(U) == 1 or not np.linalg.norm(V) == 1:
            raise ValueError("U und V müssen beide Einheitsvektoren sein!")
        if np.dot(U, V) != 0:
            print(np.dot(U, V))
            raise ValueError("U und V müssen senkrecht zueinander stehen!")
        self.N = -np.cross(U, V) # Normalvektor zur Ebene
        self.N = self.N / np.linalg.norm(self.N)

        self.d = 1 # Distanz zwischen dem Ebenemittelpunkt M und dem Augenpunkt A
        self.A = self.M - self.N*self.d
        
    def bildpunkt(self, P: np.array):
        # Berechnet den Bildpunkt B, der als der Schnittpunkt des Sehstrahls von A nach P und der Bildschirmebene definiert ist.
        # Siehe Theorie\Bildpunktberechnung.md für die Herleitung der Formel
        M_P = P - self.M
        M_A = P - self.A
        if np.dot(M_P, self.N) < 0 or np.linalg.norm(M_A) > 7: # Wenn der Punkt "hinter" der Ebene liegt oder wenn der Punkt zu weit vom Augenpunkt entfernt ist.
            return None
        t = self.d / (self.d + np.dot(M_P, self.N))
        x, y = np.dot(t, np.dot(M_P, self.U)), np.dot(t, np.dot(M_P, self.V))
        return np.array([x, y])
