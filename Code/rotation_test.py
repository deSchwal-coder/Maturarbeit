from mathematik import *
from landschaft import *
from bildschirm import Bildschirmflaeche
import konstante
import numpy as np
import pygame
import sys


X = np.array([1, 0, 0])
Y = np.array([0, 1, 0])
Z = np.array([0, 0, 1])

objekt = Objekt(wuerfel, np.array([0.5, 0.5, 0.5]))

print(objekt.punkte_lokal)

achse = np.array([1, 1, 1])
achse = achse / np.linalg.norm(achse)
w = np.pi/3
c = np.cos(w/2)
s = np.sin(w/2)
q = Quaternion(c, s*achse[0], s*achse[1], s*achse[2])
objekt.rotieren(achse, w, "quaternion")
print(objekt.punkte_global)
print(objekt.orientation)
print(objekt.punkte_lokal)




S = np.array([
    [1, 0, 0, 1],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
])
