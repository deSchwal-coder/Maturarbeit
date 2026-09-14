# Quaternionen

Quaternionen sind eine Erweiterung der komplexen Zahlen in **vier Dimensionen ($\mathbb{R^4}$)**:

$$\text{komplexe Zahl: }a + bi$$

$$\text{Quaternion: }a + bi + cj + dk$$

$$(a, b, c, d\in \mathbb{R})$$

Eine Quaternion besteht aus einem **Realteil (a)** und einem **Imaginärteil aus drei Komponenten (bi + cj + dk)**. $i$, $j$ und $k$ sind die **imaginäre Basiseinheiten**.

### Multiplikationsregeln:

$$i^2=j^2=k^2=-1$$

$$ijk = -1$$

$$ij=-ji=k$$

$$jk=-kj=i$$

$$ki=-ik=j$$

**$\rightarrow$ NICHT kommutativ!**

Mit dem **Distributivgesetz** können zwei beliebige Quaternionen multipliziert werden:

$$(w + xi + yj + zk)(a + bi + cj + dk) = $$

$$wa + wbi + wcj + wdk + xai - xb + xck - xdj + yaj - ybk - yc + ydi + zak + zbj - zci - zd = $$

$$(wa - xb - yc - zd) + (wb + xa + yd - zc)i + (wc - xd + ya + zb)j + (wd + xc - yb + za)k$$

## Wichtige Begriffe

**Gegeben ist eine Quaternion $q = w + xi + yj + zk$ mit $\Re(q) = w$ und $\Im(q) = xi + yj + zk$**

### Skalar- und Vektorteil:

Der Realteil und der Imaginärteil von $q$ werden auch jeweils als **Skalarteil** bzw. als **Vektorteil** bezeichnet. Der Vektorteil wird oft mit dem Vektor

$$\vec{q} = \begin{pmatrix}x\\\\y\\\\z\end{pmatrix} \in \mathbb{R^3}$$

dargestellt.

### Konjugation

**Die konjugierte Quaternion** $\overline{q}$ zu $q$ ist $w - xi - yj - zk =\Re(q) - \Im(q)$.

### Betrag

Der Betrag $|q|$ von $q$ ist $\sqrt{w^2 + x^2 + y^2 + z^2}$ und entspricht der Länge des Vektors 

$$\begin{pmatrix}w\\\\x\\\\y\\\\z\end{pmatrix} \in \mathbb{R^4}$$

### Inverse

Das Inverse $q^{-1}$ von $q$ ist $\frac{\overline{q}}{|q|^2}$.

### Reine Quaternion

Eine Quaternion $p = xi + yj + zk$, **deren Realteil 0 ist**, wird als reine Quaternion bezeichnet. Die Menge aller reinen Quaternionen ist ein **dreidimensionaler Vektorraum**, in dem $i$, $j$ und $k$ die Basis bilden.

### Einheitsquaternion

Eine Quaternion, deren Betrag 1 ist, heisst Einheitsquaternion. Die Menge aller Einheitsquaternionen ist eine **Sphäre im vierdimensionalen Raum $\mathbb{R^4}$**, da alle Vektoren die Länge 1 vom Abstand haben. Eine solche Sphäre wird auch als **"3-Sphäre"** bezeichnet, da die Oberfläche dreidimensional wäre (im weiteren Sinne gilt die Sphäre einer 3D-Kugel als eine **"2-Sphäre"**). Die normierte Form der Quaternion $q$ (der Betrag von $q$ wird auf 1 gesetzt) ist:

$$\frac{q}{|q|} = \frac{w}{|q|} + \frac{x}{|q|}i + \frac{y}{|q|}j + \frac{z}{|q|}k$$

### Polarform

Jede Quaternion kann auch in **Polarform** geschrieben werden.

Beispiel mit $q$:

$$q = |q|(\cos{\theta} + \hat{u}\sin{\theta})$$

$$|q|: \text{Betrag von q}$$

$$\theta: \text{Rotationswinkel}$$

$$\hat{u}: \text{normierte Form vom Vektor} \begin{pmatrix}x\\\\y\\\\z\end{pmatrix}$$

**Polarform einer reinen Einheitsquaternion** (Betrag = 1, Realteil = 0): $\cos{\theta} + \sin{\theta}(xi + yj + zk)$

<br>

# Quaternionen und Rotationen in 3D

## **Vorwissen:** Multiplikation von komplexen Zahlen

Anhand der folgenden Beispiele erkennt man, dass eine Multiplikation mit einer komplexen Zahl analog zu einer **Transformation in der komplexen Zahlenebene** ( $\mathbb{R}^{2}$ ) ist.

<img title="" src="Bilder\Multiplikation_mit_i.png" alt="Multiplikation mit i" width="300" style="zoom:120%;">

*https://www.desmos.com/geometry?lang=de (Das Bild ist in MS Word beschriftet worden.)*

Multiplikation mit einer komplexen Zahl  der Form

$$e^{i\phi} = \cos{\phi} + i \cdot \sin{\phi}$$

$$\text{ (Betrag = 1)}$$

resultiert in eine **reine Rotation** (der Betrag bleibt gleich) um den Winkel $\phi$. 

**Beispiele:** 
- Multiplikation mit $i$ $\rightarrow$ Drehung um 90° im Gegenuhrzeigersinn
- Multiplikation mit $-1$ $\rightarrow$ Drehung um 180°
- Multiplikation mit $\frac{\sqrt{3}}{2} + \frac{1}{2}i$ $\rightarrow$ Drehung um 30° im Gegenuhrzeigersinn

<br>

<img title="" src="Bilder\Multiplikation_komplexe_Zahl.png" alt="Multiplikation mit einer beliebigen komplexen Zahl" width="300" style="zoom:140%;">

*https://www.desmos.com/geometry?lang=de (Das Bild ist in MS Word beschriftet worden.)*

Multiplikation mit einer beliebigen komplexen Zahl

$$r \cdot e^{i\phi}$$

$$\text{ (r ist der Betrag)}$$

resultiert in eine **Rotation um den Winkel $\phi$** und eine **Sklarierung um den Faktor $r$**. 

**Als 2x2-Matrix geschrieben:**

$$r \cdot e^{i\phi} = \begin{pmatrix}r\cdot\cos\phi&-r\cdot\sin\phi \\\\ r\cdot\sin\phi&r\cdot\cos\phi \end{pmatrix}$$

### $\rightarrow$ Eine Multiplikation von Quaternionen steht also für eine Transformation im vierdimensionalen Raum!

## Die Projektion

Da wir uns nur drei Dimensionen vorstellen können, muss der gesamte 4D-Raum auf 3D projiziert werden.

<img title="" src="Bilder\4D_Kugel.png" alt="Repräsentation einer vierdimensionalen Kugel als eine dreidimensionale Kugel" width="500" style="zoom:300%;">

*https://youtu.be/jTgdKoQv738?si=RI01SNXnGWI6PcWf&t=445 (Das originelle Bild ist auf Englisch. In MS-Paint habe ich die englischen Textstellen durch deutsche ersetzt.)*

Die obere Grafik zeigt eine 4D-Kugel ("3-Sphäre") als eine 3D-Kugel ("2-Sphäre"), wobei die rote Äquatorebene den 3D-Raum mit der Basis $i$, $j$ und $k$ repräsentiert. Der Äquator repräsentiert eine 2-Sphäre auf der 4D-Kugel. Die reelle Achse steht senkrecht zu den drei Achsen des 3D-Raums. Jeder Punkt auf der Kugel ist eine Einheitsquaternion (angenommen, der Radius der Kugel ist 1).

<img title="" src="Bilder\3D_Raum.png" alt="Projektion des 4D-Raums" width="400" style="zoom:140%;">

*https://www.geogebra.org/3d?lang=de*

Das obere Bild zeigt den dreidimensionalen Vektorraum mit i, j und k als Basis. Der Punkt 1  liegt in der vierten Achse mit einem Abstand von 1 vom Ursprung, doch er scheint in der Projektion am Ursprung zu liegen.

## Quaternionenmultiplikation grafisch verstehen

Eine Multiplikation von Quaternionen lässt sich, wie bei komplexen Zahlen, grafisch darstellen. Sie verursacht nämlich eine Rotation und eine Skalierung des 4D-Raums. Doch wenn nur mit einer Einheitsquaternion multipliziert wird, geschieht keine Skalierung; die 3-Sphäre rotiert, sodass der Punkt 1 zum Punkt der Quaternion wandert, mit der multipliziert wird. Doch im dreidimensionalen Vektorraum sieht das anders aus: Es passieren zwei Rotationen gleichzeitig.

## Rotationen