# Source-code für die 3D-Simulation
from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten
from bildschirm import Bildschirmebene
import numpy as np
import matplotlib.pyplot as plt

bildschirm = Bildschirmebene(np.array([2, -3, 2]), np.array([1, 0, 0]), np.array([0, 0, 1]))
bildpunkte = []
for punkt in punkte:
    bildpunkte.append(bildschirm.bildpunkt(punkt))

O = bildschirm.bildpunkt(np.array([0, 0, 0]))
X = bildschirm.bildpunkt(np.array([2, 0, 0]))
Y = bildschirm.bildpunkt(np.array([0, 2, 0]))
Z = bildschirm.bildpunkt(np.array([0, 0, 2]))

plt.style.use("default")

plt.figure(figsize=(8, 5))

for x, y in kanten:
    print(x, y)
    p1, p2 = bildpunkte[x], bildpunkte[y]
    print(p1, p2)
    plt.plot([p1[0], p2[0]], [p1[1], p2[1]], '-o')

plt.plot([O[0], X[0]], [O[1], X[1]], '-o')
plt.plot([O[0], Y[0]], [O[1], Y[1]], '-o')
plt.plot([O[0], Z[0]], [O[1], Z[1]], '-o')

plt.xlabel("x-Achse")
plt.ylabel("y-Achse")
plt.title("Titel")
plt.axis('equal')
plt.grid(True)
plt.show()