# Source-code für die 3D-Simulation
from quaternion import Quaternion
from eulerwinkel import Eulerwinkel, elementarmatrix
from landschaft import Landschaft, punkte, kanten, achsen, bildschirm
from bildschirm import Bildschirmebene
import numpy as np
import pygame
import konstante
import sys

def convert(koordinaten):
    # wandelt die Bildschirmkoordinaten (Ursprung in der Mitte) in pygame-Koordinaten um
    return tuple([(koordinaten[0] + bildschirm.breite/2) * skal, (-koordinaten[1] + bildschirm.hoehe/2) * skal])

bildschirm = Bildschirmebene(bildschirm[0], bildschirm[1], bildschirm[2], bildschirm[3][0], bildschirm[3][1], bildschirm[3][2])

skal = 100 # skaliert den Bildschirm
v_bildschirm = 0.5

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
    display.fill((0, 0, 0))
    
    key = pygame.key.get_pressed()
    # Bewegung des Bildschirms
    bildschirm.bewegen(key[pygame.K_d] - key[pygame.K_a], key[pygame.K_w] - key[pygame.K_s], key[pygame.K_SPACE] - key[pygame.K_LSHIFT])
    if key[pygame.K_RIGHT]:
        e = Eulerwinkel("xyz", (0, 0.5, 0)).rotationsmatrix()
        bildschirm.M = e @ bildschirm.M
        
    
    for kante in kanten:
        p1 = bildschirm.bildpunkt(punkte[kante[0]])
        p2 = bildschirm.bildpunkt(punkte[kante[1]])
        if p1 is None or p2 is None:
            continue
        pygame.draw.line(display, (255, 0, 0), convert(p1), convert(p2), width=2)
    
    for x in range(7): # Gitter
        pygame.draw.line(display, (128, 128, 128), (0, x*skal), (600, x*skal), width=1)
        pygame.draw.line(display, (128, 128, 128), (x*skal, 0), (x*skal, 600), width=1)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()
    
pygame.quit()
