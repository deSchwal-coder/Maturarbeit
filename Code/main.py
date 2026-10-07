# Source-code für die 3D-Simulation
import konstante
from mathematik import *
from landschaft import *
from bildschirm import Bildschirmflaeche
import numpy as np
import pygame
import sys

def gitter(display):
    for x in range(7):
        pygame.draw.line(display, konstante.grau, (0, x*konstante.skal), (600, x*konstante.skal), width=1)
        pygame.draw.line(display, konstante.grau, (x*konstante.skal, 0), (x*konstante.skal, 600), width=1)

STEUERUNG_BILDSCHIRMFLAECHE = { # (Index des Bewegungsvektors, )
    pygame.K_d: (0, +1), pygame.K_a: (0, -1),
    pygame.K_w: (1, +1), pygame.K_s: (1, -1),
    pygame.K_SPACE: (2, +1), pygame.K_LSHIFT: (2, -1),
}

STEUERUNG_OBJEKT = {
    pygame.K_l: (0, +1), pygame.K_j: (0, -1),
    pygame.K_i: (1, +1), pygame.K_k: (1, -1),
    pygame.K_u: (2, +1), pygame.K_h: (2, -1),
}

def richtung_aus_tasten(key, steuerung, geschwindigkeit):
    bewegung = np.zeros(3)
    for taste, (achse, vorzeichen) in steuerung.items():
        if key[taste]:
            bewegung[achse] += vorzeichen
    norm = np.linalg.norm(bewegung)
    if norm > 0:
        bewegung *= geschwindigkeit / norm
    return bewegung

bildschirm_fl = Bildschirmflaeche(konstante.A, konstante.x, konstante.z, konstante.d, konstante.breite, konstante.hoehe)
print(bildschirm_fl.M, bildschirm_fl.A)
objekt = Objekt(flugzeug, np.array([2.5, 0.0, 0.0]), konstante.x, konstante.y, konstante.z)
objekt2 = Objekt(wuerfel, np.array([0.5, 0.5, 0.5]), konstante.x, konstante.y, konstante.z)
achsen = Objekt(koordinaten_achsen, np.array([0, 0, 0]), konstante.x, konstante.y, konstante.z)

modus = "quaternion"
S = np.array([
    [1, 0, 0, 1],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
])

pygame.init()

display = pygame.display.set_mode((bildschirm_fl.breite * konstante.skal, bildschirm_fl.hoehe * konstante.skal))
pygame.display.set_caption("Landschaft")

clock = pygame.time.Clock()
fps = 60
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                bildschirm_fl.zurückstellen()
    
    key = pygame.key.get_pressed()
    mouse = pygame.mouse.get_pressed()
    print(bildschirm_fl.n)
    
    bildschirm_fl.bewegung = richtung_aus_tasten(key, STEUERUNG_BILDSCHIRMFLAECHE, konstante.geschw_b)
        
    if mouse[0]:
        bildschirm_fl.rotieren(bildschirm_fl.v, np.pi/180, modus)
    if mouse[2]:
        bildschirm_fl.rotieren(bildschirm_fl.v, -np.pi/180, modus)
    
    objekt.bewegung = richtung_aus_tasten(key, STEUERUNG_OBJEKT, konstante.geschw_b)
        
    if key[pygame.K_2]:
        objekt.rotieren(objekt.w, 2*np.pi/180, modus)
    if key[pygame.K_1]:
        objekt.rotieren(objekt.w, -2*np.pi/180, modus)
    if key[pygame.K_4]:
        objekt.rotieren(objekt.v, 2*np.pi/180, modus)
    if key[pygame.K_3]:
        objekt.rotieren(objekt.v, -2*np.pi/180, modus)
    if key[pygame.K_6]:
        objekt.rotieren(objekt.u, 2*np.pi/180, modus)
    if key[pygame.K_5]:
        objekt.rotieren(objekt.u, -2*np.pi/180, modus)
    
    bildschirm_fl.bewegen()
    objekt.bewegen()
    
    display.fill((0, 0, 0))
    gitter(display)
    objekt.draw(display, bildschirm_fl, konstante.rot, 2)
    achsen.draw(display, bildschirm_fl, konstante.weiss, 1)

    pygame.display.flip()
    clock.tick(fps)
    
pygame.quit()
