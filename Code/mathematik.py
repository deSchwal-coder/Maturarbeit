import konstante
import numpy as np

class Quaternion:
    def __init__(self, w: float, x: float, y: float, z: float):
        self.w = w
        self.x = x
        self.y = y
        self.z = z
    
    @property
    def vektor_4D(self):
        return np.array([self.w, self.x, self.y, self.z])
    
    @property
    def konj(self):
        # konjugierte Quaternion
        return Quaternion(self.w, -self.x, -self.y, -self.z)
    
    @property
    def betrag(self):
        # Betrag der Quaternion
        return (self.w**2 + self.x**2 + self.y**2 + self.z**2) ** 0.5
    
    @property
    def inv(self):
        # Inverse der Quaternion
        return self.konj / (self.betrag ** 2)
    
    @property
    def vektorteil(self):
        return np.array([self.x, self.y, self.z])
    
    def __str__(self):
        # fangt mit dem Wert von w an, wenn w NICHT 0 ist
        output = f"{np.round(self.w, konstante.nks)} " if self.w != 0 else ""
        
        for val, unit in [(self.x, "i"), (self.y, "j"), (self.z, "k")]:
            if val > 0:
                # falls output noch leer ist --> KEIN "+" am Anfang! 
                zeichen = "+ " if output else ""
                output += f"{zeichen}{round(val, konstante.nks)}{unit} "
            elif val < 0:
                # falls output noch leer ist --> KEIN ABSTAND nach "-"!
                zeichen = "- " if output else "-"
                output += f"{zeichen}{round(abs(val), konstante.nks)}{unit} "
            else:
                continue
        
        # .strip() entfernt das Leerzeichen am Schluss; output = "0", falls ALLE Werte 0 sind 
        return output.strip() if output else "0"
    
    def __eq__(self, other):
        if not isinstance(other, Quaternion):
            return NotImplemented
        return (self.w == other.w and self.x == other.x and self.y == other.y and self.z == other.z)
    
    def __add__(self, other):
        #  q.__add__(p) = q + p
        return Quaternion(self.w + other.w, self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other):
        # q.__sub__(p) = q - p
        return Quaternion(self.w - other.w, self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __mul__(self, other):
        # q.__mul__(p) = q ⋅ p  |  p.__mul__(q) = p ⋅ q
        if isinstance(other, (int, float)):
            # Multiplikation mit einem Skalar
            return Quaternion(self.w * other, self.x * other, self.y * other, self.z * other)
        
        # Quaternionenmultiplikation
        w = self.w * other.w - self.x * other.x - self.y * other.y - self.z * other.z
        x = self.w * other.x + self.x * other.w + self.y * other.z - self.z * other.y
        y = self.w * other.y - self.x * other.z + self.y * other.w + self.z * other.x
        z = self.w * other.z + self.x * other.y - self.y * other.x + self.z * other.w
        
        return Quaternion(w, x, y, z)

    def __truediv__(self, other):
        # q.__truediv__(p) = q / p  |  p.__truediv__(q) = p / q
        if isinstance(other, (int, float)):
            # Division durch einen Skalar
            return Quaternion(self.w / other, self.x / other, self.y / other, self.z / other)
        
        # Division durch eine Quaternion
        return self * other.inv
    
    def normieren(self):
        b = self.betrag
        self.w = self.w / b
        self.x = self.x / b
        self.y = self.y / b
        self.z = self.z / b
    
    def quat2mat(self):
        # wandelt die Quaternion in eine Rotationsmatrix um
        return np.array([
            [self.w**2 + self.x**2 - self.y**2 - self.z**2,     2*self.x*self.y - 2*self.w*self.z,           2*self.x*self.z + 2*self.w*self.y],
            [2*self.x*self.y + 2*self.w*self.z,                 self.w**2 - self.x**2 + self.y**2 - self.z**2, 2*self.y*self.z - 2*self.w*self.x],
            [2*self.x*self.z - 2*self.w*self.y,                 2*self.y*self.z + 2*self.w*self.x,           self.w**2 - self.x**2 - self.y**2 + self.z**2]
        ])

class Eulerwinkel:
    def __init__(self, reihenfolge: str, winkel: tuple, bogenmass: bool = False):
        self.achsen = {"x", "y", "z"}
        self.reihenfolge = reihenfolge.lower()
        
        if len(self.reihenfolge) != 3 or len(winkel) != 3:
            raise ValueError("'reihenfolge' und 'winkel' müssen beide je 3 Elemente haben!")
        
        for achse in self.reihenfolge:
            if achse not in self.achsen:
                raise ValueError("'reihenfolge' darf nur 'x', 'y' und 'z' erhalten!")
        
        if self.reihenfolge[0] == self.reihenfolge[1] or self.reihenfolge[1] == self.reihenfolge[2]:
            raise ValueError("Aufeinanderfolgende Rotationsachsen dürfen NICHT identisch sein!")
        
        self.bogenmass = bogenmass
        
        self.sequenz = [(self.reihenfolge[i], float(winkel[i])) for i in range(3)]
        
    @property
    def dreh1(self):
        return self.sequenz[0]
 
    @property
    def dreh2(self):
        return self.sequenz[1]
 
    @property
    def dreh3(self):
        return self.sequenz[2]
    
    def __str__(self):
        if self.bogenmass:
            einheit = "rad"
        else:
            einheit = "°"

        if self.reihenfolge == "zyx":
            return f"ψ: {np.round(self.dreh1[1], konstante.nks)}, θ: {np.round(self.dreh2[1], konstante.nks)}, φ: {np.round(self.dreh3[1], konstante.nks)}"
        return f"{self.sequenz[0][0]}: {np.round(self.sequenz[0][1], konstante.nks)}{einheit}, {self.sequenz[1][0]}: {self.sequenz[1][1]}{einheit}, {self.sequenz[2][0]}: {self.sequenz[2][1]}{einheit}"
    
    def __eq__(self, other):
        if not isinstance(other, Eulerwinkel):
            return NotImplemented
        return np.allclose(self.euler2mat, other.euler2mat)
    
    def euler2mat(self):
        matrizen = []
        for achse, winkel in self.sequenz:
            if self.bogenmass:
                w = winkel
            else:
                w = np.radians(winkel)
            
            if achse == "x":
                m = rotationsmatrix(np.array([1, 0, 0]), w)
            elif achse == "y":
                m = rotationsmatrix(np.array([0, 1, 0]), w)
            else:
                m = rotationsmatrix(np.array([0, 0, 1]), w)
            matrizen.append(m)
            
        matrix = matrizen[0] @ matrizen[1] @ matrizen[2]
        return np.round(matrix, 15)


def rotationsmatrix(achse: np.array, winkel_rad: float): 
    # berechnet die Rotationsmatrix für eine Rotation um eine beliebige Achse und um einen beliebigen Winkel
    s = np.sin(winkel_rad)
    c = np.cos(winkel_rad)
    
    # schiefsymmetrische Matrix von der Rotationsachse (z.B, sei K die schiefsymetrische Matrix vom Vektor u: K @ v = u × v)
    K = np.array([
        [0, -achse[2], achse[1]],
        [achse[2], 0, -achse[0]],
        [-achse[1], achse[0], 0]])
    
    # Rodrigues-Formel
    R = np.eye(3) + s * K + (1 - c) * K @ K
    return R
    
def mat2quat(matrix: np.array):
    # wandelt eine Rotationsmatrix in eine Quaternion um
    spur = np.trace(matrix) # Spur der Rotationsmatrix (Summe der Hauptdiagonalelemente)

    if spur > 0: # In diesem Fall ist w >= 0.5.
        w = 0.5 * np.sqrt(spur + 1)
        x = (matrix[2][1] - matrix[1][2]) / (4*w)
        y = (matrix[0][2] - matrix[2][0]) / (4*w)
        z = (matrix[1][0] - matrix[0][1]) / (4*w)
    
    else: # In diesem Fall ist w entweder 0 oder in der Nähe von 0 und darf deshalb nicht im Nenner stehen (die Resultate würden nach ∞ streben). 
        if matrix[0][0] >= matrix[1][1] >= matrix[2][2]: # matrix[0][0] ist das grösste Hauptdiagonalelement
            x = 0.5 * np.sqrt(1 + matrix[0][0] - matrix[1][1] - matrix[2][2])
            w = (matrix[2][1] - matrix[1][2]) / (4*x)
            y = (matrix[1][0] + matrix[0][1]) / (4*x)
            z = (matrix[0][2] + matrix[2][0]) / (4*x)
        elif matrix[1][1] >= matrix[0][0] >= matrix[2][2]: # matrix[1][1] ist das grösste Hauptdiagonalelement
            y = 0.5 * np.sqrt(1 + matrix[1][1] - matrix[2][2] - matrix[0][0])
            w = (matrix[0][2] - matrix[2][0]) / (4*y)
            x = (matrix[1][0] + matrix[0][1]) / (4*y)
            z = (matrix[2][1] + matrix[1][2]) / (4*y)
        else:  # matrix[2][2] ist das grösste Hauptdiagonalelement
            z = 0.5 * np.sqrt(1 + matrix[2][2] - matrix[0][0] - matrix[1][1])
            w = (matrix[1][0] - matrix[0][1]) / (4*z)
            x = (matrix[2][0] + matrix[0][2]) / (4*z)
            y = (matrix[1][2] + matrix[2][1]) / (4*z)
    
    return Quaternion(w, x, y, z)

def vec2quat(vektor: np.array):
    return Quaternion(0, vektor[0], vektor[1], vektor[2])

def get_quat(achse: np.array, winkel: float): # Gibt die Quaternion für eine Rotation um eine bestimmte Achse und um einen bestimmten Winkel
    return Quaternion(np.cos(winkel/2), np.sin(winkel/2)*achse[0], np.sin(winkel/2)*achse[1], np.sin(winkel/2)*achse[2])

def mat2euler(matrix: np.array, reihenfolge: str, eps=1e-12):
    if reihenfolge == "zyx":
        
        dreh2 = np.degrees(-np.arcsin(np.clip(matrix[2][0], -1.0, 1.0))) # np.clip wird verwendet, damit der Arkussinus nur Werte im Bereich [-1, 1] berechnen muss
        
        if np.clip(matrix[2][0], -1.0, 1.0) < 1 - eps: # Normalfall
            dreh1 = np.degrees(np.atan2(matrix[1][0], matrix[0][0]))
            dreh3 = np.degrees(np.atan2(matrix[2][1], matrix[2][2]))
        else: # Gimbal Lock: Ein Winkel wird auf 0 gesetzt und der andere wird neuberechnet
            dreh1 = 0
            dreh3 = np.atan2(-matrix[1][2], matrix[1][1])
    
    elif reihenfolge == "xyz":
        dreh1 = np.degrees(-np.atan2(matrix[1][2], matrix[2][2]))
        dreh2 = np.degrees(np.asin(matrix[0][2]))
        dreh3 = np.degrees(-np.atan2(matrix[0][1], matrix[0][0]))
    
    elif reihenfolge == "xzy":
        dreh1 = np.degrees(np.atan2(matrix[2][1], matrix[1][1]))
        dreh2 = np.degrees(-np.asin(matrix[0][1]))
        dreh3 = np.degrees(np.atan2(matrix[0][2], matrix[0][0]))
    
    return Eulerwinkel(reihenfolge, (dreh1, dreh2, dreh3))

