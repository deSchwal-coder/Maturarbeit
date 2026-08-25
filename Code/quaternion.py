class Quaternion:
    def __init__(self, w: float, x: float, y: float, z: float):
        self.w = w
        self.x = x
        self.y = y
        self.z = z
    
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
    
    def __str__(self):
        # fangt mit dem Wert von w an, wenn w NICHT 0 ist
        output = f"{self.w} " if self.w != 0 else ""
        
        nks = 5 # Anzahl Nachkommastellen, auf die gerundet wird.
        for val, unit in [(self.x, "i"), (self.y, "j"), (self.z, "k")]:
            if val > 0:
                # falls output noch leer ist --> KEIN "+" am Anfang! 
                zeichen = "+ " if output else ""
                output += f"{zeichen}{round(val, nks)}{unit} "
            elif val < 0:
                # falls output noch leer ist --> KEIN ABSTAND nach "-"!
                zeichen = "- " if output else "-"
                output += f"{zeichen}{round(abs(val), nks)}{unit} "
        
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


i = Quaternion(0, 1, 0, 0)
j = Quaternion(0, 0, 1, 0)
k = Quaternion(0, 0, 0, 1)
q = Quaternion(0, 1, 0, 3)

print(k * 3)

print(bool(i == j*k))
