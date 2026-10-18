# Konstante
import numpy as np

e_1 = np.array([1, 0, 0])
e_2 = np.array([0, 1, 0])
e_3 = np.array([0, 0, 1])

groesse_achsen = 10
O = np.array([0, 0, 0])
X_ACHSE_P = [[x, 0, 0] for x in range(1, groesse_achsen + 1)]
Y_ACHSE_P = [[0, x, 0] for x in range(1, groesse_achsen + 1)]
Z_ACHSE_P = [[0, 0, x] for x in range(1, groesse_achsen + 1)]
X_ACHSE_N = [[x, 0, 0] for x in reversed(range(-groesse_achsen, 0))]
Y_ACHSE_N = [[0, x, 0] for x in reversed(range(-groesse_achsen, 0))]
Z_ACHSE_N = [[0, 0, x] for x in reversed(range(-groesse_achsen, 0))]

A = np.array([4.0, -10.0, 1.0]) # Augenpunkt
d = 6 # Distanz zwischen Augenpunkt und Bildschirmmittelpunkt
breite = 6
hoehe = 6
skal = 100 # skaliert die Bildschirmfläche

E = np.eye(3) # Einheitsmatrix

nks = 5 # Anzahl Nachkommastellen, auf die gerundet wird

geschw_b = 0.1 # Geschwindigkeit der Bildschirmfläche
geschw_o = 0.1
rot_b = np.pi/180
rot_o = np.pi/180

schriftgroesse = 25
text_pos = [(200, 500), (150, 550), (150, 100), (200, 150)]

# Farben
weiss = (255, 255, 255)
rot = (255, 0, 0)
gruen = (0, 255, 0)
blau = (0, 0, 255)
grau = (64, 64, 64)
