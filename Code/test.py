import konstante
from mathematik import *
from objekt import *
from bildschirm import Bildschirmflaeche
from text import Text
import numpy as np
import pygame
import time

def messen(funktion, objekt_fabrik, wiederholungen=30):
    funktion(objekt_fabrik())                  # Aufwärmlauf, nicht gezählt
    zeiten = []
    for _ in range(wiederholungen):
        objekt = objekt_fabrik()
        t0 = time.perf_counter()
        funktion(objekt)
        zeiten.append(time.perf_counter() - t0)
    z = np.array(zeiten)
    return z.min(), np.median(z), np.percentile(z, 25), np.percentile(z, 75) # min: beste Zeit, median: typische Zeit, beste 25%, beste 75%

def neues_flugzeug():
    return Objekt(flugzeug1_form, konstante.e_1, konstante.e_2, konstante.e_3)  

def test_matrix(objekt):
    for m in matrizen:
        objekt.rotieren_matrix(m, orthonormalisieren=False)
    return objekt

def test_quat(objekt):
    for q in quaternionen:
        objekt.rotieren_quat(q)
    return objekt

def test_quat_zustand(objekt):
    q = Quaternion(1.0, 0, 0, 0)
    for p in quaternionen:
        q = q * p
        q.normieren()
    return q

def test_matrix_zustand(objekt):
    R = np.eye(3)
    for m in matrizen:
        R = R @ m
    return R

def test_matrix_quat(objekt):
    for q in quaternionen:
        objekt.rotieren_matrix(q.quat2mat())
    return objekt
    

flugzeug1 = Objekt(flugzeug1_form, konstante.e_1, konstante.e_2, konstante.e_3)

N = 10_000 # 10'000 Rotationen
rng = np.random.default_rng(42)          # fester Seed: reproduzierbar

achsen = rng.normal(size=(N, 3))
achsen /= np.linalg.norm(achsen, axis=1, keepdims=True)
winkel = np.radians(rng.uniform(0.1, 2.0, size=N))     # 0,1° bis 2° pro Schritt
qs = np.column_stack((np.cos(winkel/2), achsen * np.sin(winkel/2)[:, None]))
quaternionen = [Quaternion(q[0], q[1], q[2], q[3]) for q in qs]
matrizen = [q.quat2mat() for q in quaternionen]

tests = [("Matrix", test_matrix),
         ("Matrix+quat2mat", test_matrix_quat),
         ("Quaternion", test_quat)]

for name, f in tests:
    min, med, p1, p2 = messen(f, neues_flugzeug)
    print(f"{name}\n min: {min*1000:4.5f} ms    median: {med*1000:4.5f} ms    "
          f"t pro Rotation: {min/N*1e6:4.5f} µs    "
          f"25%: {p1*1000: 4.5f} ms    75%: {p2*1000: 4.5f} ms")


for name, f in tests:
    obj = f(neues_flugzeug())
    R = obj.orientation
    print(f"{name}\n Orthonormalität {np.linalg.norm(R.T @ R - np.eye(3)):.2e}   "
          f"det {np.linalg.det(R):.15f}")