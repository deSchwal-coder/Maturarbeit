# Source-code für die 3D-Simulation
from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten, achsen, bildschirm
from bildschirm import Bildschirmebene
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.axes
import sys

bildschirm = Bildschirmebene(bildschirm[0], bildschirm[1], bildschirm[2], bildschirm[3][0], bildschirm[3][1], bildschirm[3][2])
bildpunkte = []
for p in punkte:
    bildpunkte.append(bildschirm.bildpunkt(p))
    print(bildschirm.bildpunkt(p))
O = bildschirm.bildpunkt(achsen[0])
X = bildschirm.bildpunkt(achsen[1])
Y = bildschirm.bildpunkt(achsen[2])
Z = bildschirm.bildpunkt(achsen[3])

plt.style.use("default")
fig, ax = plt.subplots()
fig.set_figwidth(6)
fig.set_figheight(6)

# Löscht die Standard-keybindings von matplotlib
fig.canvas.mpl_disconnect(fig.canvas.manager.key_press_handler_id)

# Steuerung
def klick(event):
    sys.stdout.flush()
    if event.key == 'w':
        print("oben")
    if event.key == 's':
        print("unten")
    if event.key == 'a':
        print("links")
    if event.key == 'd':
        print("rechts")
        print(bildschirm.M)
    if event.key == 'left':
        print("Drehung")
    if event.key == 'right':
        print("Drehung")

cid = fig.canvas.mpl_connect("key_press_event", klick) # bindet die "klick"-Funktion mit dem Ereignis "key_press_event" von matplotlib
ax.axline(xy1=O, xy2=X, slope=None, color='black')
ax.axline(xy1=O, xy2=Y, color='black')
ax.axline(xy1=O, xy2=Z, color='black')

for x, y in kanten:
    p1, p2 = bildpunkte[x], bildpunkte[y]
    if p1 is None and p2 is None:
        pass
    elif p2 is None:
        ax.plot(p1[0], p1[1])
        print("p2 = None", p1, p2)
    elif p1 is None:
        ax.plot(p2[0], p2[1])
        print("p1 = None", p1, p2)
    else:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], '-o')

ax.set_title("Landschaft")
ax.set_xlim(-0.5, 0.5) # Setzt die x- und y-Grenzen für die matplotlib-Grafik
ax.set_ylim(-0.5, 0.5)
ax.grid(False)

plt.show()
