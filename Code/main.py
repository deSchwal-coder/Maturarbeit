# Source-code für die 3D-Simulation
from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten, achsen, bildschirm
from bildschirm import Bildschirmebene
import numpy as np
import pygame
import sys

def convert(koordinaten):
    # wandelt die Bildschirmkoordinaten (Ursprung in der Mitte) in pygame-Koordinaten um
    return tuple([(koordinaten[0] + bildschirm.breite/2) * skal, (-koordinaten[1] + bildschirm.hoehe/2) * skal])

bildschirm = Bildschirmebene(bildschirm[0], bildschirm[1], bildschirm[2], bildschirm[3][0], bildschirm[3][1], bildschirm[3][2])
bildpunkte = []
skal = 100 # skaliert den Bildschirm
for p in punkte:
    bildpunkte.append(bildschirm.bildpunkt(p))
print(bildpunkte)
O = bildschirm.bildpunkt(achsen[0])
X = bildschirm.bildpunkt(achsen[1])
Y = bildschirm.bildpunkt(achsen[2])
Z = bildschirm.bildpunkt(achsen[3])

pygame.init()

display = pygame.display.set_mode((bildschirm.breite * skal, bildschirm.hoehe * skal))
pygame.display.set_caption("Landschaft")

clock = pygame.time.Clock()
fps = 60
run = True
while run:
    # pygame.draw.lines(display, (255, 0, 0), False, [O, X], width=2)
    # pygame.draw.line(display, (255, 0, 0), O, Y, width=2)
    # pygame.draw.line(display, (255, 0, 0), O, Z, width=2)
    
    for kante in kanten:
        p1 = bildpunkte[kante[0]]
        p2 = bildpunkte[kante[1]]
        if p1 is None or p2 is None:
            continue
        pygame.draw.line(display, (255, 0, 0), convert(p1), convert(p2), width=2)
    
    for x in range(7): # Gitter
        pygame.draw.line(display, (128, 128, 128), (0, x*skal), (600, x*skal), width=1)
        pygame.draw.line(display, (128, 128, 128), (x*skal, 0), (x*skal, 600), width=1)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.K_0:
            bildschirm.M[0] += 1

    pygame.display.flip()
    
pygame.quit()
