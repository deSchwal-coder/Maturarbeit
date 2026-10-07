# Konstante
import numpy as np

x = np.array([1, 0, 0])
y = np.array([0, 1, 0])
z = np.array([0, 0, 1])
A = np.array([2.0, -10.0, 1.0]) # Augenpunkt
d = 6
breite = 6
hoehe = 6

E = np.eye(3) # Einheitsmatrix

nks = 15 # Anzahl Nachkommastellen, auf die gerundet wird

skal = 100 # skaliert die Bildschirmfläche
geschw_b = 0.1 # Geschwindigkeit der Bildschirmfläche
geschw_o = 0.1

# Farben
weiss = (255, 255, 255)
rot = (255, 0, 0)
gruen = (0, 255, 0)
blau = (0, 0, 255)
grau = (64, 64, 64)
