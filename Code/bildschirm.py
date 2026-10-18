import konstante
from mathematik import *
import numpy as np

class Bildschirmflaeche:
    def __init__(self, A: np.array, u: np.array, v: np.array, d: int, breite: int, hoehe: int):
        self.A = A # Augenpunkt
        self.u = u # Eineitsvektor
        self.v = v # Einheitsvektor
        if not np.isclose(np.linalg.norm(u), 1) or not np.isclose(np.linalg.norm(v), 1): 
            # Überprüft die Beträge von U und V: np.isclose wird statt 'betrag == 1' verwendet, da die berechneten Beträge fast immer floats sein werden.
            raise ValueError("U und V müssen beide Einheitsvektoren sein!")
        if not np.isclose(np.dot(u, v), 0):
            # Überprüft, ob U und V senkrecht zueinander stehen
            print(np.dot(u, v))
            raise ValueError("U und V müssen senkrecht zueinander stehen!")
        
        self.n = -np.cross(u, v) # Normalvektor zur Ebene
        self.n = self.n / np.linalg.norm(self.n)

        self.d = d # Distanz zwischen M und dem Augenpunkt A
        
        self.breite = breite # Bildschirmbreite
        self.hoehe = hoehe   # Bildschirmhöhe
        self.bewegung = np.zeros(3, dtype=np.float64) # Bewegungsvektor
        
        self.original = [self.M, self.u, self.v, self.n, self.A]
    
    @property
    def M(self): # Mittelpunkt der Bildschirmfläche
        return self.A + self.n*self.d
    @M.setter
    def M(self, M):
        return M
    
    @property
    def orientation(self):
        return np.column_stack((self.u, self.n, self.v)) # Als 3D-Koordinatensystem sind entsprechen die Vektoren u, n und v den Basisvektoren x, y und z
    
    def bildpunkt(self, P: np.array):
        # Berechnet den Bildpunkt B, der als der Schnittpunkt des Sehstrahls von A nach P und der Bildschirmebene definiert ist.
        # Siehe Theorie\Bildpunktberechnung.md für die Herleitung der Formel für t
        M_P = P - self.M
        if self.d + np.dot(M_P, self.n) <= 0: # Wenn der Punkt "hinter" der Auge liegt 
            return None
        
        t = self.d / (self.d + np.dot(M_P, self.n))
        x, y = t * np.dot(M_P, self.u), t * np.dot(M_P, self.v)
        # if abs(x) > self.breite / 2 or abs(y) > self.hoehe / 2:  Wenn der Bildpunkt ausserhalb der Bildschrimgrenzen liegt
            # return None

        return np.array([x, y])
    
    def bewegen(self):
        self.A += (self.orientation @ self.bewegung)
    
    def rotieren(self, achse: np.array, winkel: float, type: str):
        if type == "matrix":
            R = rotationsmatrix(achse, winkel)
            self.u = R @ self.u
            self.v = R @ self.v
            self.n = R @ self.n
        elif type == "quaternion":
            q = get_quat(achse, winkel)
            self.u = ((q * vec2quat(self.u)) * q.konj).vektorteil
            self.v = ((q * vec2quat(self.v)) * q.konj).vektorteil
            self.n = ((q * vec2quat(self.n)) * q.konj).vektorteil
    
    def convert(self, punkt):
        # wandelt die Bildschirmkoordinaten (Ursprung in der Mitte) in pygame-Koordinaten um
        return tuple([(punkt[0] + self.breite/2) * konstante.skal, (-punkt[1] + self.hoehe/2) * konstante.skal])
    
    def zurückstellen(self):
        self.M = self.original[0]
        self.u = self.original[1]
        self.v = self.original[2]
        self.n = self.original[3]
        self.M = self.original[4]
