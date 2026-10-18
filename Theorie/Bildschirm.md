# Bildschirm

<img title="" src="Bilder\Bildschirmebene.png" alt="Bildschirmebene" width="600" style="zoom:300%;">

*Bild selber in OneNote gezeichnet*

<br>

**$O$: Ursprung**

**$P$: beliebiger Punkt, der auf die Bildschirmebene projiziert wird**

**$A$: Augenpunkt**

**$M$: Mittelpunkt der Bildschirmebene**

**$d$: Abstand zwischen M und A (in Richtung von $\vec{n}$)**

**$\vec{n}$: Normalvektor zur Bildschirmebene**

**$\vec{u}, \vec{v}$: Einheitsvektoren der Bildschirmebene (stehen senkrecht zueinander)**

**$g$: Gerade, die durch $A$ und $P$ verläuft (Sehstral von A)**

**$B$: Bildpunkt von $P$**

<br>

## Herleitung der Bildpunktformel

Gleichung der Gerade $g$ mit Ortsvektor $\overrightarrow{OA}$ und Richtungsvektor $\overrightarrow{AP}$:

$${\vec{r} = \overrightarrow{OA} + t \cdot \overrightarrow{AP}} \tag{1}$$

$\vec{OA}$ und $\vec{AP}$ können durch $M$ ausgedrückt werden.

$$\vec{OA} = \overrightarrow{OM} - d \cdot \vec{n}$$

$$\vec{AP} = d \cdot \vec{n} + \overrightarrow{MP}$$

$$\Rightarrow \vec{r} = \overrightarrow{OM} - d \cdot \vec{n} + t \cdot (d \cdot \vec{n} + \overrightarrow{MP})$$

<br>

Gleichung der Ebene, die durch $M$, $\vec{u}$ und $\vec{v}$ gespannt wird:

$$\boxed{\vec{r} = \overrightarrow{OM} + x \cdot \vec{u} + y \cdot \vec{v}} \tag{2}$$

Der Schnittpunkt der Geraden $g$ und der Ebene ist der Bildpunkt $B$:

$$\overrightarrow{OM} - d \cdot \vec{n} + t \cdot (d \cdot \vec{n} + \overrightarrow{MP}) = \overrightarrow{OM} + x \cdot \vec{u} + y \cdot \vec{v}$$

$$\boxed{-d \cdot \vec{n} + t \cdot (d \cdot \vec{n} + \overrightarrow{MP}) = x \cdot \vec{u} + y \cdot \vec{v}} \tag{3}$$

Nun multipliziert man beide Seiten der Gleichung skalar mit $\vec{n}$:

$$-d \cdot \vec{n} \cdot \vec{n} + t \cdot (d \cdot \vec{n} \cdot \vec{n} + \overrightarrow{MP} \cdot \vec{n}) = x \cdot \vec{u} \cdot \vec{n} + y \cdot \vec{v} \cdot \vec{n}$$

Diese Gleichung kann man vereinfachen, da $\vec{n} \cdot \vec{n} = 1$ ist und $\vec{n}$ senkrecht zu $\vec{v}$ und $\vec{u}$ steht.

$$-d + t \cdot (d + \overrightarrow{MP} \cdot \vec{n}) = 0$$

$$\boxed{t = \frac{d}{d + \overrightarrow{MP} \cdot \vec{n}}} \tag{4}$$

Dieser $t$-Wert kann man in die Geradengleichung einsetzen, um die Koordinaten des Bildpunkts $B$ zu bestimmen.

Wir können auch die Werte von $x$ und $y$ berechnen, um die Koordinaten des Bildpunktes in der 2D-Ebene zu finden. Wir müssen dafür die Gleichung $\text{(3)}$ skalar mit $\vec{u}$ bzw. mit $\vec{v}$ multiplizieren:

$$-d \cdot \vec{n} \cdot \vec{u} + t \cdot (d \cdot \vec{n} \cdot \vec{u} + \vec{MP} \cdot \vec{u}) = x \cdot \vec{u} \cdot \vec{u} + y \cdot \vec{v} \cdot \vec{u}$$

$$\boxed{x = t \cdot \overrightarrow{MP} \cdot \vec{u}} \tag{5}$$

<br>

$$-d \cdot \vec{n} \cdot \vec{v} + t \cdot (d \cdot \vec{n} \cdot \vec{v} + \overrightarrow{MP} \cdot \vec{v}) = x \cdot \vec{u} \cdot \vec{v} + y \cdot \vec{v} \cdot \vec{v}$$

$$\boxed{y = t \cdot \overrightarrow{MP} \cdot \vec{v}} \tag{6}$$

## Orientierung des Bildschirms im 3D-Raum

...
