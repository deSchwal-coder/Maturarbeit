# Arbeitsjournal

*Alle Einträge in diesem Journal bis zum 10. Juni 2026, wo die Fachschaftsmodule stattgefunden haben, wurden ursprünglich in OneNote erfasst und in diese Datei kopiert.*


## 17.05.26

`Zeit: 50 min` 

### Quellen:

- [Three-dimensional linear transformations | Chapter 5, Essence of linear algebra](https://youtu.be/rHLEWRxRGiM?si=CITk2kvXWxhm-vZL)
- [Euler Angles Explained | Numerical Methods with Python 7](https://youtu.be/2Cwa6hfn2K0?si=aRMGIGVI2qInTf7T)
- [Principal Rotations for Euler Angles | Numerical Methods with Python 6](https://youtu.be/gzliGOj9P7w?si=tEaF6CugEJR2-Bx5)

### Was habe ich gemacht / Notitzen:

**Zu Rotationsmatrizen und Eulerwinkel recherchiert:**
- Basisvektoren im 3D-Raum
- 3x3 Matrizen = lineare Transformation im 3D-Raum
- Wie kann man die Lage von Koordinatensystemen durch 3 Eulerwinkel beschreiben (Drehung um die drei Achsen)?
- Beispiel mit Flugzeug (Roll-Nick-Gier-Winkel)
- Zusammenhang mit Matrizen


## 19.05.26

`Zeit: 30 min` 

### Quellen:

- [Visualizing the 4d numbers Quaternions](https://www.youtube.com/watch?v=d4EgbgTm0Bg)

### Was habe ich gemacht / Notitzen:

**Einleitungsvideo zu Quaternionen angeschaut:**
- Zusammenhang zwischen Quaternionen und komplexen Zahlen ("2D"-Zahlen/zwei Komponenten)
- Multiplikation von komplexen Zahlen in der komplexen Zahlenebene = Skalierung + Drehung (Multiplikation mit i = Drehung um 90°)
- Erweiterung auf Quaternionen: 4 Komponenten (3 imaginäre + 1 reale) → Rotationen im 4D-Raum auf 3D-Raum projizieren


## 21.05.26

`Zeit: 45 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Erste Besprechung mit Herrn Anderegg:**
- Aufgabe bis zur nächsten Besprechung:
    - Einlesen, Fragestellung schärfen, Quellen suchen.
    - Abklären, ob das Programmieren realistisch ist.
    - Quaternionen recherchieren, Zusammenhang mit Drehungen im 3D-Raum
- **Nächste Besprechung: 18.06.26**


## 25.05.26

`Zeit: 20 min` 

### Quellen:

- [Visualizing Quaternions: An explorable video series](https://eater.net/quaternions)

### Was habe ich gemacht / Notitzen:

**Simulation zu Quaternionenmultiplikation und stereografische Projektionen ausprobiert (Intuition aufgebaut):**
- Wie kann man vierdimensionale Quaternionen im dreidimensionalen Raum visualisieren? → projizieren!
- stereographische Projektion → Projektion eines Kreises auf eine Linie, einer Kugel auf eine Ebene oder einer 4D-Kugel auf den dreidimensionalen Raum
- Wichtig: Bei einer stereografischen Projektion einer vierdimensionalen Kugel werden nur die Einheitsquaternionen (also die Quaternionen, die auf der Kugel liegen) auf den 3D-Raum projiziert.
- Wie Multiplikation mit komplexen Einheitswuzeln (komplexen Zahlen mit Betrag 1) analog zu einer Rotation eines Kreises ist, so stellt man sich Multiplikation mit Einheitsquaternionen als eine Rotation einer Kugel im vierdimensionalen Raum vor.


## 03.06.26

`Zeit: 20 min` 

### Quellen:

- Obsidian Software

### Was habe ich gemacht / Notitzen:

Ordner in Obsidian erstellt, um später meine Notizen zu Quaternionen elektronisch festzuhalten (momentan schreibe ich noch alle Notizen auf Papier)


## 06.06.26

`Zeit: 60 min` 

### Quellen:

- [Visualizing Quaternions: An explorable video series](https://eater.net/quaternions)
- [How quaternions produce 3D rotation
](https://www.youtube.com/watch?v=jTgdKoQv738&list=WL&index=2)

### Was habe ich gemacht / Notitzen:

**Wie Quaternionen Rotationen im dreidimensionalen Raum darstellen:**
- Links- und Rechtsmultiplikation mit i, j und k in der stereographischen Projektion dargestellt
- Neue Begriffe: Vektorteil (=Imaginärteil), reine Quaternion (Realteil=0), konjugierte Quaternion (Imaginärteil * -1)
- alternative Schreibweise für Quaternionen: $$cos(θ) + sin(θ)\cdot(bi+cj+dk)$$ (Realteil = $cos(θ)$, Imaginärteil = $sin(θ)\cdot(bi+cj+dk)$)
- Linksmultiplikation mit einer Quaternion q, gefolgt mit einer Rechtsmultiplikation der konjugierten Quaternion von q, ist analog zu einer Drehung um q.


## 09.06.26

`Zeit: 60 min` 

### Quellen:

- [Visualizing Quaternions: An explorable video series](https://eater.net/quaternions)
- [How quaternions produce 3D rotation](https://www.youtube.com/watch?v=jTgdKoQv738&list=WL&index=2)

### Was habe ich gemacht / Notitzen:

**Fortsetzung vom letzten Mal (Unklarheiten angeschaut):**
- Notizen vervollständigt


## 10.06.26

`Zeit: 8:40 bis 12:20 (4 Lektionen)`  

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Fachschaftsmodule:**
- **Arbeiten planen, organisieren und versionieren mit git:**
    - Zeitplanung mit einem Kalender &rarr; Google Kalender verwendet
    - Maturarbeitsordner in VS Code geöffnet
    - Markdown-Dateien in VS Code erstellt
    - GitHub eingerichtet (Git installiert, Konto erstellt, SSH-Schlüssel, konfigurieren, Repository angelegt, .gitignore erstellen, erster Commit)
    - Entschluss: Arbeitsdokumentation in einer Markdown-Datei weiterführen
- **Textverarbeitung mit LaTeX:**
    - Vorteil von LaTeX gegenüber Word: komplizierter, aber flexibler
    - verschiedene Formatierungsmöglichkeiten angeschaut (für Textformate, Formel und Bilder)


## 14.06.2026

`Zeit: 30 min`

### Quellen:

-[ The Easiest Way to Setup Obsidian Git (4 Minutes)](https://www.youtube.com/watch?v=5YZz38U20ws)

### Was habe ich gemacht / Notitzen:

**Obsidian Git eingestellt:**
- Dateien im Maturarbeitsrepository kann ich jetzt in Obsidian bearbeiten.
- erlaubt kostenloses Syncing

**Abschnitt "Thema" von readme erweitert:**
- Ziel und Rahmenbedingungen des Projekts angegeben


## 15.06.2026

`Zeit: 45 min`

### Quellen:
- Theorie\flight_simulator.PDF

### Was habe ich gemacht / Notitzen:

**Alte Maturarbeit über die Erstellung eines Flugsimulators angeschaut:**
- Der Flugsimulator besteht aus vier Komponenten:
	- **Die Landschaft** besteht aus Objekten, die durch Punkten und Verbindungskanten modelliert werden. Die Punkten werden durch die Weltkoordinaten x, y, z bestimmt.
	- **Das Flugzeug** besteht aus einem Punkt M sowie drei senkrecht zueinander stehenden Einheitsvektoren $\vec{n}$ (Längsachse), $\vec{r}$ (Querachse) und $\vec{s}$ (Hochachse). M ist der Mittelpunkt des Cockpitfensters und legt die Position des Flugzeugs im Raum fest und mit den Einheitsvektoren lässt sich die Lage bestimmen.
	- **Die Cockpitsicht** stellt die Sicht des Piloten dar. Die Landschaft wird auf eine Projektionsebene $\pi$, die durch M, $\vec{r}$ und $\vec{s}$ aufgespannt wird, zentralprojiziert. Ein weiterer Punkt A, der 0.5 Meter hinter der Projektionsebene liegt, dient als Projektionszentrum. Die Bildpunkte werden durch die Bildkoordinaten u und v festgelegt.
	- **Die Steuerung** des Flugzeugs besteht aus einer Translation in Richtung der Längsachse sowie drei Rotationen um die Längs-, Quer- und Hochachse.


## 18.06.2026: 

`Zeit: 45 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Zweite Besprechung mit Herrn Anderegg:**
- Produkt der Arbeit festgelegt: 
    - Python Programm, das Positionen und Veränderungen im 3D-Raum selber berechnet und darstellt. Diese Simulation besteht aus einer dreidimensionalen Umgebung und aus einem Objekt (z.B ein Flugzeug oder Auto), das sich in dieser bewegen und drehen kann.
- Input: eventuell am Schluss Raytracing in die Simulation einbauen
- Aufgabe bis zur nächster Besprechung:
    - Konzept mit Zeitplan erstellen
- **Nächste Besprechung: Nach den Sommerferien**


## 03.07.26

`Zeit: 30 min`

### Quellen:

- Theorie\RD2_Quaternions.pdf

### Was habe ich gemacht / Notitzen:
*"An Introduction to 3D Orientations and Quaternions"* von der ETH angeschaut


## 18.07.26

`Zeit: 40 min`

### Quellen:

- [Getting Started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)

### Was habe ich gemacht / Notitzen:

**Python-Projekt im Ordner "Code" erstellt:**
- "Virtual Environment"(venv) erstellt
- Python-Skript "main" erstellt


## 28.07.26

`Zeit: 40 min`

### Quellen:

- [Learn Matplotlib in 30 Minutes - Python Matplotlib Tutorial](https://youtu.be/7Lc2AxiM17o?si=epTeHuKqx-u1CoMA)
- [numpy.array Erklärvideo](https://youtu.be/s5xK24zEAKg?si=Dz7A1LyvZBeTD-Tg)

### Was habe ich gemacht / Notitzen:

**Grundlagen von numpy und matplotlib gelernt:**
- Was sind **Arrays** in numpy? Wozu werden sie verwendet? (wichitg für diese Arbeit: Vektoren und Matrizen)
- Wie wird matplotlib verwendet, um **Daten/Funktionen** grafisch zu visualisieren?
- matplotlib Graphen stilisieren (Achsenbeschriftungen, Titel, Farben, etc.)


## 29.07.26

`Zeit: 50 min`

### Quellen:

- [Professional 3D Plotting in Matplotlib](https://youtu.be/fAztJg9oi7s?si=5EzI-45VsRC3HNVF)
- [numpy.meshgrid Erklärvideo](https://youtu.be/sHwdoSQpMFQ?si=OuOz5TAr7dPAzIOf)

### Was habe ich gemacht / Notitzen:

**3D-Graphen mit matplotlib erstellen:**
- Funktionen mit zwei Variabeln mithilfe von **numpy.meshgrid** als Flächen im 3D-Raum darstellen
- **Farbpalette ("cmap")**: Höhe eines Punkts in der Fläche mit einer Farbe kennzeichnen

**numpy weiter geübt**


## 05.08.26

`Zeit: 35 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Python-Klassen für Quaternionen und Eulerwinkel erstellt**


## 09.08.26

`Zeit: 45 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Notitzen zu 3x3-Matrizen und Eulerwinkel in Markdown festgeschrieben (vorher auf Papier):**
- Ich habe schlussendlich dagegen entschieden, alle Notitzen in einen Obsidian-Ordner zu übertragen. Begründung: In VS-Code zu arbeiten (vor allem mit dem "Split-View"), passt schon sehr gut zu mir.


## 10.08.26

`Zeit: 30 min`

### Quellen:

- [How quaternions (4d numbers) visualize 3d space](https://www.youtube.com/watch?v=-zsnHbQyRnc)

### Was habe ich gemacht / Notitzen:

**Angefangen, meine Notitzen zu Quaternionen besser zu strukturieren und auf Markdown zu fassen**


## 17.08.26 (erster Tag nach den Sommerferien)

`Zeit: 50 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Notizen zu Quaternionen in zwei Dateien aufgeteilt:**
- Der erste Teil beinhaltet die allgemeine Definition von Quaternionen und die wichtigsten Begriffe
- Der zweite Teil erklärt den Zusammenhang zwischen Quaternionen und Rotationen in 3D.

**Datei erstellt, um ALLE Quellen aufzulisten (Quellen.md)**

**Wichtige Aufgaben für die nächsten zwei Wochen:**
- **Theorie:** Gimbal-Lock Problem anschauen, alle Notitzen vervollständigen
- **Zeitplan:** Zeitplan genauer bearbeiten
- **Code:** Basis der 3D-Simulation fertig haben (grundlegende Operationen, Punktedaten speichern, Kamera, etc.)


## 19.08.26

`Zeit: 40 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Besprechung mit Herrn Anderegg:**
- Programm zur IDTW Flugsimulator angeschaut (TigerJython)
    - Eine Landschaft aus Punkten, die alle 3 Koordinaten besitzen, wird auf ein 2D-Bildschirm projiziert. Mit Pfeiltasten kann man sich in der Landschaft bewegen, bzw. der Bildschrim bewegt sich in der Landschaft.

- **Aufgabe:** Programm so anpassen, dass es mit python funktioniert $\rightarrow$ matplotlib statt gpanel!
    - Das Programm soll **eine einfache 3D-Landschaft (Würfel) auf einem 2D-Bildschirm anzeigen**. Die Berechungen der Punktekoordinaten nach einer Rotation werden mit Eulerwinkel und mit Quaternionen ausgeführt, damit die zwei verglichen werden können.

- **Nächste Besprechung: 9.9.26**



## 21.08 – 29.08.26

`Zeit: Im Durchschnitt 30 bis 50 Minuten pro Tag`

### Quellen:

- Claude AI habe ich benutzt, um Fehler und Probleme im Code zu beheben, für die ich keine Lösung finden konnte.

- "Visualizing Quaternions" von Andrew J. Hanson

- [Euler (gimbal lock) Explained](https://youtu.be/zc8b2Jo7mno?si=gQNABXD0mLnrA2V4)

### Was habe ich gemacht / Notitzen:

- **Am Code weitergearbeitet:**
    - Die Punkte in der 3D-Landschaft (landschaft.py) auf eine 2D-Ebene (bildschirm.py) projiziert
    - Eulerwinkel- und Quaternionklassen erweitert (eulerwinkel.py, quaternion.py)
    - So sieht der Bildschirm momentan aus:

    <img title="" src="Bilder\Screenshot_1.png" alt="Sim" width="500" style="zoom:300%;">

    - Probleme: 
        - Bei höheren x-Werte (über 4) wirkt der Würfel entlang der y-Achse verzerrt.
        - Jeder einzelner Punkt in der 3D-Landschaft wird auf den Bildschirm projiziert und schliesslich angezeigt.

- **Gimbal-Lock Problem angeschaut**

- **Buch: "Visualizing Quaternions" von Andrew J. Hanson angeschaut**
    - Ich hatte vor, das Buch aus der ETH-Bibliothek auszuleihen, doch ich habe es auch als pdf-Datei im Internet gefunden und unter *Theorie\Visualizing_Quaternions_AJ_Hanson.pdf* gespeichert.

## 09.08.26
**Besprechung verpasst $\rightarrow$ auf den 14.08 verschoben**

## 29.08 – 14.09.26

`Zeit: Im Durchschnitt 40 bis 70 Minuten pro Tag`

### Quellen:

- "Visualizing Quaternions" von Andrew J. Hanson

- Claude AI habe ich benutzt, um Fehler und Probleme im Code zu beheben, für die ich keine Lösung finden konnte.

### Was habe ich gemacht / Notitzen:

- **Theorienotitzen weitergeführt (fast fertig)**

- **Code**:

    - **Bildschirmgrenzen eingefügt (Breite, Höhe):** Wenn ein Bildpunkt ausserhalb dieser Grenzen liegt, wird er nicht gezeigt. Diese sollen vermeiden, dass immer alle Punkte der 3D-Landschaft (momentan ein Würfel) auf dem Bildschirm angezeigt werden. Für die **matplotlib-Grafik**, die beim Ausführen des Programms gezeigt wird, wurden auch Grenzen festgelegt, nämlich -0.5 bis 0.5 für die x- und y-Achse. Mithilfe dieser Grenzen wurden die Verzerrungen des Würfels massiv reduziert.

    - **Steuerung:** Wenn die Tasten W, A, S oder D geklickt werden, erscheint mit der print-Funktion entweder ``"oben"``, ``"links"``, ``"unten"`` oder ``"rechts"``. Doch auf die matplotlib-Grafik hat das noch keinen Einfluss.

<img title="" src="Bilder\Screenshot_2.png" alt="Sim" width="500" style="zoom:300%;">

*Position  von M (Bildschirmmittelpunkt): $(2, -5, 2)$*


## 14.09.26

`Zeit: 40 min`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

**Besprechung mit Herrn Anderegg:**

- Noch keine Animationen in der 3D-Visualisierung, nur ein Bild wird generiert.
    - Lösung: entweder auf pygame wechseln oder die Animationen von matplotlib verwenden

- **Plan:** 
    - Irgendwann (idealerwiese vor Ende der Herbstferien) ein Programm schreiben, das tausende von Rotationen kombiniert und durchführt. Die Rotationen werden auf unterschiedliche Arten (Eulerwinkel, Quaternionen) berechnet. DIe Laufzeiten werden dann verglichen.

- **Weiteres Vorgehen:**
    - Animationen implementieren 
    - Objekte Drehen
    - **Probekapitel:** Arbeitsprobe z.B. Theorieteil zu Quaternionen oder ein Programm-Teil mit Beschreibung, wie es funktioniert.

- **Nächste Besprechung: 4.11.26 (nach den Herbstferien)**


## 14.09.26 – 11.10.26 

`Zeit: ...`

### Quellen:

–

### Was habe ich gemacht / Notitzen:

- **Code:**
    - ...

- **Probekapitel**
    - ...

- **Theorie**
    - ...