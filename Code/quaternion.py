class Quaternion:
    def __init__(self, w, x, y, z):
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
        return (self.w**2 + self.x**2 + self.y**2 + self.z**2) ** 0.5
    
    def __str__(self):
        # fangt mit dem Wert von w an, wenn w NICHT 0 ist
        output = f"{self.w} " if self.w != 0 else ""
        
        for val, unit in [(self.x, "i"), (self.y, "j"), (self.z, "k")]:
            if val > 0:
                # falls output noch leer ist --> KEIN "+" am Anfang! 
                zeichen = "+ " if output else ""
                output += f"{zeichen}{val}{unit} "
            elif val < 0:
                # falls output noch leer ist --> KEIN ABSTAND nach "-"!
                zeichen = "- " if output else "-"
                output += f"{zeichen}{abs(val)}{unit} "
        
        # .strip() entfernt das Leerzeichen am Schluss; output = "0", falls ALLE Werte 0 sind 
        return output.strip() if output else "0"
    
    def __mul__(self, other):
        # q.__mul__(p) = q ⋅ p  |  p.__mul__(q) = p ⋅ q
        w = self.w * other.w - self.x * other.x - self.y * other.y - self.z * other.z
        x = self.w * other.x + self.x * other.w + self.y * other.z - self.z * other.y
        y = self.w * other.y - self.x * other.z + self.y * other.w + self.z * other.x
        z = self.w * other.z + self.x * other.y - self.y * other.x + self.z * other.w
        
        return Quaternion(w, x, y, z)


q = Quaternion(0, 1, 0, 0)
print(q)

p = q.konj
print(p)

v = Quaternion(0, 0, 0, 1)
print(v)

print(q.__mul__(v.__mul__(p)))