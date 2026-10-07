# Eulerwinkel

Unter Eulerwinkel versteht man eine Folge von drei Winkeln ( $\alpha$ , $\beta$ und $\gamma$ ), mit denen **die Orientierung eines Bezugssystems in Bezug auf ein anderes Bezugssystems (Referenzsystem)** bestimmt wird. Die drei Rotationen erfolgen nacheinander um je eine der drei Grundachsen.

 Im diesen Text sind die Winkel in der Reihenfolge der Drehung nummeriert: $\alpha$ ist die erste, $\beta$ die zweite und $\gamma$ die dritte Drehung.

### Beispiele

**"3 - 2 - 1"** $\rightarrow$ Drehung des Koordinatensystems um:
1. die globale z-Achse **("3")** um den Winkel $\alpha$
2. die lokale y-Achse **("2")** um den Winkel $\beta$
3. die lokale x-Achse **("1")** um den Winkel $\gamma$

<img title="" src="Bilder\Eulerwinkel313-0.png" alt="3-1-3(0)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel313-1.png" alt="3-1-3(1)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel313-2.png" alt="3-1-3(2)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel313-3.png" alt="3-1-3(3)" width="200" style="zoom:150%;">

*https://www.youtube.com/watch?v=gzliGOj9P7w&list=WL&index=9*

**"3 - 1 - 3"** $\rightarrow$ Drehung des Koordinatensystems um:
1. globale z-Achse **("3")** um den Winkel $\alpha$
2. die lokale x-Achse **("1")** um den Winkel $\beta$
3. die lokale z-Achse **("3")** um den Winkel $\gamma$

<img title="" src="Bilder\Eulerwinkel321-0.png" alt="3-2-1(0)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-1.png" alt="3-2-1(1)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-2.png" alt="3-2-1(2)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-3.png" alt="3-2-1(3)" width="200" style="zoom:150%;">

*https://www.youtube.com/watch?v=2Cwa6hfn2K0&list=WL&index=11*

Es handelt sich dabei um **intrinsische Rotationen**, bei denen sich die Achsen mitdrehen, im Gegensatz zu **extrinsischen Rotationen**, wo sich nur das Objekt um statische Achsen rotiert.

Streng genommen wird zwischen zwei Arten von Drehfolgen unterschieden:

- **Echte Eulerwinkel:** erste und dritte Achse sind gleich (z. B. 3-1-3, 2-3-2, ...)

- **Tait-Bryan-Winkel:** alle drei Achsen sind verschieden (z. B. 1-2-3, 3-2-1, ...)

<img title="" src="Bilder\global_vs_lokal.png" alt="globales und lokales Koordinatensystem" width="300" style="zoom:150%;">

*Bild selber in Canva erstellt*

## Roll-Nick-Gier-Winkel (beschreibt die Ausrichtung eines Flugzeugs)

<img title="" src="Bilder\Roll_Nick_Gier.png" alt="Roll_Nick_Gier" width="300" style="zoom:150%;">

*https://de.wikipedia.org/wiki/Roll-Nick-Gier-Winkel*

Die **Roll-Nick-Gier-Winkel** sind Tait-Bryan-Winkel mit der Drehfolge 3-2-1.

- **Gierwinkel $\psi$**: Drehung um die z-Achse (1. Drehung)

- **Nickwinkel $\theta$**: Drehung um die y-Achse (2. Drehung)

- **Rollwinkel $\varphi$**: Drehung um die x-Achse (3. Drehung)

Diese Winkel entsprechen $\alpha = \psi$, $\beta = \theta$ und $\gamma = \varphi$ .

## Umrechnung zwischen Eulerwinkeln und Matrizen

Jede Eulerwinkelfolge kann als Rotationsmatrix dargestellt werden, indem man die Rotationsmatrizen der einzelnen Achsen miteinander multipliziert. 

$R_x, R_y, R_z =$ Rotationen um die drei Grundachsen.

$$R_{321} = R_{z}(\gamma) \cdot R_{y}(\beta) \cdot R_{x}(\alpha)$$

$$R_{313} = R_{z}(\gamma) \cdot R_{x}(\beta) \cdot R_{z}(\alpha)$$

$$R_{231} = R_{y}(\gamma) \cdot R_{z}(\beta) \cdot R_{x}(\alpha)$$

$$...$$

**Reihenfolge der Multiplikation:** Bei intrinsischen Rotationen (wie in den oberen Beispielen) wird die Matrix der ersten Drehung ganz links geschrieben, bei extrinsischen Rotationen ganz rechts (die rechte Matrix wirkt zuerst auf den Vektor).

Die Matrizen beschreiben auch die extrinsischen Rotationen in umgekehrter Reihenfolge. $R_{321}$ entspricht zum Beispiel einer extrinsischen Rotation zuerst um x (mit $\gamma$ ), dann um y (mit $\beta$ ) und zuletzt um z (mit $\alpha$ ).

Die Spalten der resultierenden Matrix (Bilder der Einheitsvektoren) sind die **Achsen des neuen Bezugssystems** ausgedrückt durch die Koordinaten des Referenzsystems. Um die Koordinaten eines Punktes im neuen System zu erhalten, verwendet man die **inverse Matrix**, die bei Rotationsmatrizen der **transponierten Matrix** entspricht:
 
$$\vec{v}_{\text{neu}} = R^{T} \cdot \vec{v}_{\text{alt}} = R^{-1} \cdot \vec{v}_{\text{alt}}$$

Ebenfalls möglich ist es, aus einer beliebigen Rotationsmatrix die Eulerwinkel zu extrahieren. Die genauen Formeln sind jedoch für die einzelnen Eulerwinkelfolgen unterschiedlich (ein Beispiel folgt unten).

## Gimbal Lock

Wenn Eulerwinkel verwendet werden, um die Lage eines im Raum frei bewegbaren Objektes im Bezug auf ein fixes Koordinatensystem zu bestimmen, kann ein Phänomen namens **Gimbal Lock** auftreten. Dabei handelt es sich um eine **Singularität der Darstellung** durch Eulerwinkel, nicht um ein Problem der Drehung selbst.

### Gimbalsystem

<img title="" src="Bilder\Gimbalsystem.png" alt="Gimbalsystem" width="300" style="zoom:140%;">

*https://commons.wikimedia.org/wiki/File:No_gimbal_lock.png*

Ein **Gimbalsystem** (auch kardanische Aufhängung genannt), besteht aus **drei drehbaren und ineinander verschachtelten Ringen**, die es einem im Zentrum befestigten Objekt (im obigen Bild ein Flugzeug) ermöglichen, sich im Raum frei zu drehen. Die Drehungen der Ringe entsprechen den Eulerwinkeln für die Lage des Flugzeugs: 

- Der rote Ring  gibt den **Gierwinkel $\psi$** an.

- Der güne Ring gibt den **Nickwinkel $\theta$** an.

- Der blaue Ring gibt den **Rollwinkel $\varphi$** an.

Wenn nun der grüne Ring das Flugzeug um 90 Grad dreht, sodass es entweder nach oben oder nach unten schaut, fallen die Drehachsen des roten und des blauen Rings zusammen. Zwei der drei Ringe drehen das Flugzeug also um dieselbe Achse.

**$\rightarrow$ Ein Freiheitsgrad geht verloren!**

Welche Winkelstellung kritisch ist, hängt von der Drehfolge ab: Bei 3-2-1 tritt Gimbal Lock bei $\theta = \pm 90°$ auf, bei 3-1-3 bei $\beta = 0°$ bzw. $\beta = 180°$.

### Beispiel mit Matrizen:

Wir betrachten die Drehfolge 3-2-1 mit den Roll-Nick-Gier-Winkeln:

$$R = R_{z}(\psi) \cdot R_{y}(\theta) \cdot R_{x}(\varphi)$$
 
$$= \begin{pmatrix} \cos\theta\cos\psi & -\cos\varphi\sin\psi + \sin\varphi\sin\theta\cos\psi & \sin\varphi\sin\psi + \cos\varphi\sin\theta\cos\psi \\\\ \cos\theta\sin\psi & \cos\varphi\cos\psi + \sin\varphi\sin\theta\sin\psi & -\sin\varphi\cos\psi + \cos\varphi\sin\theta\sin\psi \\\\ -\sin\theta & \sin\varphi\cos\theta & \cos\varphi\cos\theta \end{pmatrix}$$

Die Winkel der einzelnen Rotationen lassen sich aus dieser Matrix wieder berechnen:

$$\varphi = \operatorname{atan2}(r_{32},\, r_{33})$$
 
$$\theta = -\arcsin(r_{31})$$
 
$$\psi = \operatorname{atan2}(r_{21},\, r_{11})$$

*($\operatorname{atan2}(a, \, b)$ wird statt $\arctan(\frac{a}{b})$ verwendet, damit der richtige Quadrant bestimmt wird)*

Wenn nun **der mittlere Drehwinkel ( $\theta$ ) 90° ergibt**, vereinfacht sich die Matrix $R$ zu:

$$\begin{pmatrix} 0 & -\cos\varphi\sin\psi + \sin\varphi\cos\psi & \sin\varphi\sin\psi + \cos\varphi\cos\psi \\\\ 0 & \cos\varphi\cos\psi + \sin\varphi\sin\psi & -\sin\varphi\cos\psi + \cos\varphi\sin\psi \\\\ -1 & 0 & 0 \end{pmatrix}$$
 
$$= \begin{pmatrix} 0 & \sin(\varphi-\psi) & \cos(\varphi-\psi) \\\\ 0 & \cos(\varphi-\psi) & -\sin(\varphi-\psi) \\\\ -1 & 0 & 0 \end{pmatrix}$$

$$(\text{Additionstheorem:} \sin(a-b) = \sin a\cdot\cos b - \cos a\cdot\sin b | \cos(a-b) = \cos a\cdot\cos b + \sin a\cdot\sin b)$$

Die Werte der Matrix hängen nur von der **Differenz $\varphi-\psi$** und nicht einzeln von $\varphi$ und $\psi$ ab. Wenn $\varphi$ und $\psi$ um denselben Betrag erhöht werden, ergibt sich dieselbe Rotation (Verlust eines Freiheitsgrades).

Beim **Extrahieren der Eulerwinkel** stösst man auch auf ein Problem. Für $\theta$ erhält man immer noch eindeutig 90°, doch die beiden anderen Winkel sind nicht mehr bestimmbar:
 
$$\varphi = \operatorname{atan2}(r_{32},\, r_{33}) = \operatorname{atan2}(0,\, 0) \qquad \psi = \operatorname{atan2}(r_{21},\, r_{11}) = \operatorname{atan2}(0,\, 0)$$

Beide Ausdrücke sind **nicht definiert**. Aus der Matrix lässt sich nur noch die Differenz ablesen:
 
$$\varphi - \psi = \operatorname{atan2}(r_{12},\, r_{22})$$

Es gibt also **unendlich viele Kombinationen** von $\varphi$ und $\psi$, die zur selben Rotationsmatrix führen. In der Praxis legt man deshalb einen der beiden Winkel willkürlich fest (z. B. $\psi = 0$ ) und berechnet den anderen daraus.

### Folgen in der Praxis:

- Schon in der Nähe von $\theta = \pm 90°$ ist die Berechnung **numerisch instabil**, weil $r_{11}$, $r_{21}$, $r_{32}$ und $r_{33}$ sehr klein werden.

- Kleine Änderungen der Lage können **grosse, 
sprunghafte Änderungen** von $\varphi$ und $\psi$ verursachen.

- Das Problem lässt sich mit Eulerwinkeln nicht vollständig vermeiden. Man kann den kritischen Bereich nur verschieben.

### Lösungen: 

In der 3D-Grafik werden die Rotationen oft direkt als **Rotationsmatrizen** oder als **Quaternionen** gespeichert und verknüpft. Eulerwinkel dienen dann nur noch zur Ein- und Ausgabe, weil sie für Menschen anschaulich sind
