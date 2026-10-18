# Source-code für die 3D-Simulation
import konstante
from mathematik import *
from objekt import *
from bildschirm import Bildschirmflaeche
from text import Text
import numpy as np
import pygame
import time

STEUERUNG_BILDSCHIRMFLAECHE = { # (Index des Bewegungsvektors, Vorzeichen)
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

bildschirm_fl = Bildschirmflaeche(konstante.A, konstante.e_1, konstante.e_3, konstante.d, konstante.breite, konstante.hoehe)

flugzeug1 = Objekt(flugzeug1_form, konstante.e_1, konstante.e_2, konstante.e_3)
flugzeug2 = Objekt(flugzeug2_form, konstante.e_1, konstante.e_2, konstante.e_3)
print(flugzeug1.orientation)
gitter = Gitter(10, 5)
print(flugzeug2.orientation)

start = flugzeug1.quaternion
ziel = Quaternion(1, 0, 0, 0)
aktuell = ziel
omega = np.radians(90)               # wie schnell das Ziel gedreht wird (°/s)
folgen = 5.0                         # Nachführ-Stärke: größer = direkter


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

texte = [Text(None, konstante.schriftgroesse, konstante.rot, konstante.text_pos[0], str(flugzeug1.roll_nick_gier)),
         Text(None, konstante.schriftgroesse, konstante.rot, konstante.text_pos[1], str(flugzeug1.quaternion)),
         Text(None, konstante.schriftgroesse, konstante.blau, konstante.text_pos[2], str(flugzeug2.roll_nick_gier)),
         Text(None, konstante.schriftgroesse, konstante.blau, konstante.text_pos[3], str(flugzeug2.quaternion)),
         ]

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
            
            if event.key == pygame.K_r:
                flugzeug1.zurückstellen()

            if event.key == pygame.K_0:
                flugzeug1.orientation = Eulerwinkel("zyx", (0, 90.0000, 0)).euler2mat()
                print(flugzeug1.orientation)
    
    key = pygame.key.get_pressed()
    mouse = pygame.mouse.get_pressed()
    
    bildschirm_fl.bewegung = richtung_aus_tasten(key, STEUERUNG_BILDSCHIRMFLAECHE, konstante.geschw_b)
    
    flugzeug1.bewegung = richtung_aus_tasten(key, STEUERUNG_OBJEKT, konstante.geschw_b)
    
    bildschirm_fl.bewegen()
    flugzeug1.bewegen()
        
    if mouse[0]:
        bildschirm_fl.rotieren(bildschirm_fl.v, np.pi/180, modus)
    if mouse[2]:
        bildschirm_fl.rotieren(bildschirm_fl.v, -np.pi/180, modus)

    roll = nick = gier = 0.0
    
    if key[pygame.K_2]:
        gier = 1
    if key[pygame.K_1]:
        gier = -1
    if key[pygame.K_4]:
        nick = 1
    if key[pygame.K_3]:
        nick = -1
    if key[pygame.K_6]:
        roll = 1
    if key[pygame.K_5]:
        roll = -1
    
    dt = min(clock.tick(60) / 1000, 0.05) 
    drehvektor = np.array([roll, nick, gier], dtype=float)
    if np.linalg.norm(drehvektor) > 0:
        winkel = np.linalg.norm(drehvektor) * omega * dt
        ziel = ziel *  get_quat(drehvektor, winkel)
        ziel.normieren()
    t = 1 - np.exp(-folgen * dt)          # framerate-unabhängig
    aktuell = flugzeug1.slerp(aktuell, ziel, t)
    aktuell.normieren()
    
    flugzeug1.orientation = aktuell.quat2mat()
    
    flugzeug2.orientation = flugzeug1.orientation
    print(flugzeug1.orientation)
    
    texte[0].update(str(flugzeug1.roll_nick_gier))
    texte[1].update(str(flugzeug1.quaternion))
    texte[2].update(str(flugzeug2.roll_nick_gier))
    texte[3].update(str(flugzeug2.quaternion))
    
    display.fill((0, 0, 0))
    flugzeug1.draw(display, bildschirm_fl, konstante.rot, 2)
    flugzeug2.draw(display, bildschirm_fl, konstante.blau, 2)
    gitter.draw(display, bildschirm_fl, konstante.weiss, 1)
    for text in texte:
        text.draw(display)

    pygame.display.flip()
    clock.tick(fps)
    
pygame.quit()
