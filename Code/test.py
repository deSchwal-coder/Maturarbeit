from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten, achsen, bildschirm
from bildschirm import Bildschirmebene
import numpy as np
import pygame
import sys

X = np.array([1, 0, 0])
Y = np.array([0, 1, 0])
Z = np.array([0, 0, 1])

w = np.pi
A = np.array([0, 1, 0])

e = Eulerwinkel("xyz", (0, w, 0), bogenmass=True)
q = Quaternion()