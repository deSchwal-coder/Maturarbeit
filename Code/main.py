# Source-code für die 3D-Simulation
from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten, achsen
from bildschirm import Bildschirmebene
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.axes

bildschirm = Bildschirmebene(np.array([6, -2, 2]), np.array([1, 0, 0]), np.array([0, 0, 1]))
bildpunkte = []
for p in punkte:
    bildpunkte.append(bildschirm.bildpunkt(p))

O = bildschirm.bildpunkt(np.array([0, 0, 0]))
# X = bildschirm.bildpunkt(np.array([2, 0, 0]))
# Y = bildschirm.bildpunkt(np.array([0, 2, 0]))
# Z = bildschirm.bildpunkt(np.array([0, 0, 2]))

plt.style.use("default")
fig, ax = plt.subplots()
fig.set_figwidth(8)
fig.set_figheight(5)

for x, y in kanten:
    p1, p2 = bildpunkte[x], bildpunkte[y]
    if p1 is None and p2 is None:
        print("bro")
        pass
    elif p2 is None:
        ax.plot(p1[0], p1[1])
        print("p2 = None", p1, p2)
    elif p1 is None:
        ax.plot(p2[0], p2[1])
        print("p1 = None", p1, p2)
    else:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], '-o')

# ax.plot([O[0], O[1]])


ax.set_title("Landschaft")
ax.axis('equal')
ax.grid(True)

plt.show()