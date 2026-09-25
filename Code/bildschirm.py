import numpy as np

class Bildschirmebene:
    def __init__(self, M: np.array, U: np.array, V: np.array, d: int, breite: int, hoehe: int):
        self.M = M # Ebenemittelpunkt
        self.U = U # Eineitsvektor
        self.V = V # Einheitsvektor
        if not np.isclose(np.linalg.norm(U), 1) or not np.isclose(np.linalg.norm(V), 1): 
            # Überprüft die Beträge von U und V: np.isclose wird statt 'betrag == 1' verwendet, da die berechneten Beträge fast immer floats sein werden.
            raise ValueError("U und V müssen beide Einheitsvektoren sein!")
        if not np.isclose(np.dot(U, V), 0):
            # Überprüft, ob U und V senkrecht zueinander stehen
            print(np.dot(U, V))
            raise ValueError("U und V müssen senkrecht zueinander stehen!")
        self.N = -np.cross(U, V) # Normalvektor zur Ebene
        self.N = self.N / np.linalg.norm(self.N)

        self.d = d # Distanz zwischen dem Ebenemittelpunkt M und dem Augenpunkt A
        self.A = self.M - self.N*self.d
        
        self.breite = breite # Bildschirmbreite
        self.hoehe = hoehe   # Bildschirmhöhe
        
    def bildpunkt(self, P: np.array):
        # Berechnet den Bildpunkt B, der als der Schnittpunkt des Sehstrahls von A nach P und der Bildschirmebene definiert ist.
        # Siehe Theorie\Bildpunktberechnung.md für die Herleitung der Formel für t
        M_P = P - self.M
        if self.d + np.dot(M_P, self.N) <= 0: # Wenn der Punkt "hinter" der Auge liegt 
            return None
        
        t = self.d / (self.d + np.dot(M_P, self.N))
        x, y = t * np.dot(M_P, self.U), t * np.dot(M_P, self.V)
        if abs(x) > self.breite / 2 or abs(y) > self.hoehe / 2: # Wenn der Bildpunkt ausserhalb der Bildschrimgrenzen liegt
            return None

        return np.array([x, y])
    
    def bewegen(self, x, y, z, geschwindigkeit=0.01):
        self.M[0] += x * geschwindigkeit
        self.M[1] += y * geschwindigkeit
        self.M[2] += z * geschwindigkeit
