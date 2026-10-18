from mathematik import *
from objekt import *
from bildschirm import Bildschirmflaeche
import konstante
import numpy as np
import pygame
import random
import sys


X = np.array([1, 0, 0])
Y = np.array([0, 1, 0])
Z = np.array([0, 0, 1])

objekt = Objekt(flugzeug1_form, konstante.e_1, konstante.e_2, konstante.e_3)

achse = np.array([0, 0 , 1])
w = np.pi/4
M = rotationsmatrix(achse, w)
print(M @ np.array([1, -1, 0]))
