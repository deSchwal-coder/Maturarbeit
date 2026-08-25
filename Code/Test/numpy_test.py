# numpy üben
import numpy as np

ecken = np.array([
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], # Unterseite
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]  # Oberseite
])

kanten = np.array([
    [0, 1], [1, 2], [2, 3], [3, 0], # horizontale Kanten (Unterseite)
    [4, 5], [5, 6], [6, 7], [7, 4], # horizontale Kanten (Oberseite)
    [0, 4], [1, 5], [2, 6], [3, 7]  # vertikale Kanten
])

kanten_laengen = np.linalg.norm(
    ecken[kanten[:, 1]] - ecken[kanten[:, 0]],
    axis=1
)

w = np.pi/6
rotation_z = np.array([ # Roationsmatrix für eine Rotation um die z-Achse
    [round(np.cos(w), 3), round(np.sin(w), 3), 0],
    [round(-np.sin(w), 3), round(np.cos(w), 3), 0],
    [0, 0, 1]
]).T

ecken = (rotation_z @ ecken.T).T
print(ecken)
