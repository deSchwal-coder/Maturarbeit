# Quaternionen

Quaternionen sind eine Erweitererung der komplexen Zahlen in **vier Dimensionen**:

$$\text{komplexe Zahl: }a + bi$$

$$\text{Quaternion: }a + bi + cj + dk$$

$$(a, b, c, d\in \mathbb{R})$$

Eine Quaternion besteht aus einem **Realteil (a)** und einem **Imaginärteil aus drei Komponenten (bi, cj, und dk)**. i, j und k sind die **imaginäre Einheiten**.

### Multiplikationsregeln:

$$i^2=j^2=k^2=1$$

$$ij=-ji=k$$

$$jk=-kj=i$$

$$ki=-ik=j$$

**$\rightarrow$ NICHT kommutativ!**

Mit diesen Regeln kann man zwei beliebige Quaternionen multiplizieren:

$$(w + xi + yj + zk)(a + bi + cj + dk) = $$

$$wa + wbi + wcj + wdk + xai - xb + xck - xdj + yaj - ybk - yc + ydi + zak + zbj - zci - zd = $$

$$(wa - xb - yc - zd) + (wb + xa + yd - zc)i + (wc - xd + ya + zb)j + (wd + xc - yb + za)k$$

## Vorwissen: Multiplikation von komplexen Zahlen

Anhand der folgenden Beispiele erkennt man, dass eine Multiplikation mit einer komplexen Zahl analog zu einer **Transformation in der komplexen Zahlenebene** ist.

<img title="" src="Multiplikation_mit_i.png" alt="Multiplikation mit i" width="300" style="zoom:120%;">

*https://www.desmos.com/geometry?lang=de*

Multiplikation mit einer komplexen Zahl  der Form

$$e^{i\phi} = \cos{\phi} + i \cdot \sin{\phi}$$

$$\text{ (Betrag = 1)}$$

resultiert in eine **reine Rotation** (der Betrag bleibt gleich) um den Winkel $\phi$.

<img title="" src="Multiplikation_komplexe_Zahl.png" alt="Multiplikation mit einer beliebigen komplexen Zahl" width="300" style="zoom:140%;">

*https://www.desmos.com/geometry?lang=de*

Multiplikation mit einer beliebigen komplexen Zahl

$$r \cdot e^{i\phi}$$

$$\text{ (r ist der Betrag)}$$

resultiert in eine **Rotation um den Winkel $\phi$** und eine **Sklarierung um den Faktor $r$**.

## Multiplikationen von Quaternionen als Transformationen im vierdimensionalen Raum *(noch nicht vervollständigt)*

Der gesamte 4d-Raum bleibt uns Wir können uns nur drei Dimensionen räumlich vorstellen.

<img title="" src="3D_Raum.png" alt="Dreidimensionaler Teil eines vierdimesnionalen Raums" width="300" style="zoom:140%;">

*https://www.geogebra.org/3d?lang=de*

i, j und k liegen jeweils in der x-, y- und z-Achse. Die reelle Achse steht senkrecht zu den anderen drei Achsen. Der Punkt 1  liegt in dieser vierten Achse mit einem Abstand von 1, doch es scheint wegen unserer begrenzter Ansicht am Ursprung zu liegen. 


