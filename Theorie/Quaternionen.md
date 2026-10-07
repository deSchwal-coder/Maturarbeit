# Quaternionen

## Grundlagen

Quaternionen sind eine Erweiterung der komplexen Zahlen in **vier Dimensionen ($\mathbb{R^4}$)**:

$$\text{komplexe Zahl: }a + bi$$

$$\text{Quaternion: }a + bi + cj + dk$$

$$(a, b, c, d\in \mathbb{R})$$

Eine Quaternion besteht aus einem **Realteil ($a$)** und einem **Imaginärteil aus drei Komponenten ($bi + cj + dk$)**. $i$, $j$ und $k$ sind die **imaginären Basiseinheiten**.

### Multiplikationsregeln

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

### Skalar- und Vektorteil

Der Realteil und der Imaginärteil von $q$ werden auch jeweils als **Skalarteil** bzw. als **Vektorteil** bezeichnet. Der Vektorteil wird oft mit dem Vektor

$$\vec{q} = \begin{pmatrix}x\\\\y\\\\z\end{pmatrix} \in \mathbb{R^3}$$

dargestellt.

### Konjugation

**Die konjugierte Quaternion** $\overline{q}$ zu $q$ ist $w - xi - yj - zk =\Re(q) - \Im(q)$.

### Betrag

Der Betrag $|q|$ von $q$ ist $\sqrt{w^2 + x^2 + y^2 + z^2}$ und entspricht der Länge des Vektors

$$\begin{pmatrix}w\\\\x\\\\y\\\\z\end{pmatrix} \in \mathbb{R^4}$$

### Inverse

Das Inverse $q^{-1}$ von $q$ ist $\dfrac{\overline{q}}{|q|^2}$. Wegen $q \cdot \overline{q} = |q|^2$ gilt dann $q \cdot q^{-1} = q^{-1} \cdot q = 1$.

### Reine Quaternion

Eine Quaternion $p = xi + yj + zk$, **deren Realteil 0 ist**, wird als reine Quaternion bezeichnet. Die Menge aller reinen Quaternionen ist ein **dreidimensionaler Vektorraum**, in dem $i$, $j$ und $k$ die Basis bilden.

### Einheitsquaternion

Eine Quaternion, deren Betrag 1 ist, heisst Einheitsquaternion. Die Menge aller Einheitsquaternionen ist eine **Sphäre im vierdimensionalen Raum $\mathbb{R^4}$**, da alle Vektoren die Länge 1 vom Abstand haben. Eine solche Sphäre wird auch als **"3-Sphäre"** bezeichnet, da die Oberfläche dreidimensional ist. Die Oberfläche einer gewöhnlichen Kugel im $\mathbb{R}^3$ ist dagegen zweidimensional und heisst deshalb **"2-Sphäre"**.

Die **normierte Form** der Quaternion $q$ (der Betrag wird auf 1 gesetzt) ist:

$$\frac{q}{|q|} = \frac{w}{|q|} + \frac{x}{|q|}i + \frac{y}{|q|}j + \frac{z}{|q|}k$$

### Polarform

Jede Quaternion kann auch in **Polarform** geschrieben werden.

Beispiel mit $q$:

$$q = |q|(\cos{\theta} + \hat{u}\sin{\theta})$$

- $|q|$: Betrag von $q$

- $\theta$ : Winkel in der Polarform mit $\cos\theta = \frac{w}{|q|}$. Dieser Winkel ist **nicht** der Drehwinkel einer 3D-Rotation, sondern wie sich später zeigt, dessen Hälfte.

- $\hat{u}$ : normierter Vektorteil $\rightarrow \hat{u} = \dfrac{xi + yj + zk}{\sqrt{x^2+y^2+z^2}}$. Es ist eine reine Einheitsquaternion mit $\hat{u}^2 = -1$.

Bei einer **Einheitsquaternion** (Betrag = 1) vereinfacht sich das zu:

$$q = \cos\theta + \hat{u}\sin\theta$$

Diese Form ist analog zu $e^{i\phi} = \cos\phi + i\sin\phi$, weshalb es die alternative Schreibweise $q = e^{\hat{u}\theta}$ auch gibt.

Eine **reine Einheitsquaternion** (Realteil 0) hat $\cos\theta = 0$, ist also einfach $\hat{u}$ selbst.

## Quaternionen und Rotationen in 3D

### **Vorwissen:** Multiplikation von komplexen Zahlen

Anhand der folgenden Beispiele erkennt man, dass die Multiplikation mit einer komplexen Zahl einer **Transformation in der komplexen Zahlenebene** ( $\mathbb{R}^{2}$ ) entspricht.

<img title="" src="Bilder\Multiplikation_mit_i.png" alt="Multiplikation mit i" width="300" style="zoom:120%;">

*https://www.desmos.com/geometry?lang=de (Das Bild ist in MS Word beschriftet worden.)*

Die Multiplikation mit einer komplexen Zahl  der Form

$$e^{i\phi} = \cos{\phi} + i \cdot \sin{\phi}$$

$$\text{ (Betrag = 1)}$$

resultiert in einer **reinen Rotation** (der Betrag bleibt gleich) um den Winkel $\phi$.

**Beispiele:**

- Multiplikation mit $i$ $\rightarrow$ Drehung um 90° im Gegenuhrzeigersinn
- Multiplikation mit $-1$ $\rightarrow$ Drehung um 180°
- Multiplikation mit $\frac{\sqrt{3}}{2} + \frac{1}{2}i$ $\rightarrow$ Drehung um 30° im Gegenuhrzeigersinn

<br>

<img title="" src="Bilder\Multiplikation_komplexe_Zahl.png" alt="Multiplikation mit einer beliebigen komplexen Zahl" width="300" style="zoom:140%;">

*https://www.desmos.com/geometry?lang=de (Das Bild ist in MS Word beschriftet worden.)*

Die Multiplikation mit einer beliebigen komplexen Zahl

$$r \cdot e^{i\phi}$$

$$\text{ (r ist der Betrag)}$$

resultiert in einer **Rotation um den Winkel $\phi$** und einer **Skalierung um den Faktor $r$**.

**Als 2x2-Matrix geschrieben:**

$$r \cdot e^{i\phi} = \begin{pmatrix}r\cdot\cos\phi&-r\cdot\sin\phi \\\\ r\cdot\sin\phi&r\cdot\cos\phi \end{pmatrix}$$

**$\rightarrow$ Die Multiplikation mit einer Quaternion steht also für eine Transformation im vierdimensionalen Raum**

### Die Projektion

Da wir uns nur drei Dimensionen vorstellen können, muss der gesamte 4D-Raum auf 3D projiziert werden.

<img title="" src="Bilder\4D_Kugel.png" alt="Repräsentation einer vierdimensionalen Kugel als eine dreidimensionale Kugel" width="500" style="zoom:300%;">

*https://youtu.be/jTgdKoQv738?si=RI01SNXnGWI6PcWf&t=445 (Das Originalbild ist auf Englisch. In MS-Paint habe ich die englischen Textstellen durch deutsche ersetzt.)*

Die obere Grafik zeigt eine Analogie: Die 4D-Kugel ("3-Sphäre") wird, eine Dimension tiefer, als gewöhnliche 3D-Kugel dargestellt. Die reelle Achse steht **senkrecht** zu den drei Achsen $i$, $j$ und $k$ des 3D-Raums. Der **"Nordpol"** ist der Punkt $1$. Der **Äquator** (alle Punkte mit Realteil 0) besteht aus den reinen Einheitsquaternionen und bildet eine 2-Sphäre auf der 3-Sphäre. Jeder Punkt auf der 3-Sphäre ist eine Einheitsquaternion (der Radius ist 1).

<img title="" src="Bilder\3D_Raum.png" alt="Projektion des 4D-Raums" width="400" style="zoom:140%;">

*https://www.geogebra.org/3d?lang=de*

Das obere Bild zeigt den **dreidimensionalen Vektorraum** mit $i$, $j$ und $k$ als Basis. Der Punkt $1$ liegt auf der vierten (reellen) Achse im Abstand 1 vom Ursprung, scheint aber in der Projektion im Ursprung zu liegen. Die Projektion lässt nämlich die reelle Achse weg: Aus $w + xi + yj + zk$ wird einfach der Punkt $(x, y, z)$. Infolgedessen liegen die Punkte $w + xi + yj + zk$ und $-w + xi + yj + zk$ in der Projektion übereinander (die "nördliche" und die "südliche" Hälfte der 3-Sphäre überlappen sich).

#### Quaternionenmultiplikation grafisch verstehen

Eine Multiplikation von Quaternionen lässt sich wie bei komplexen Zahlen grafisch darstellen. Sie verursacht eine Rotation und eine Skalierung des 4D-Raums. Wird nur mit einer Einheitsquaternion multipliziert, geschieht nur die Rotation: Die 3-Sphäre rotiert so, dass der Punkt $1$ zur Quaternion wandert, mit der multipliziert wird.

Im dreidimensionalen Vektorraum sieht das anders aus: Es passieren **zwei Rotationen gleichzeitig**:

<img title="" src="Bilder\Doppelrotation.png" alt="Projektion des 4D-Raums" width="400" style="zoom:140%;">

*https://youtu.be/jTgdKoQv738?si=Rdz6tKGBx1no_e7p&t=565*

1. In der **Ebene, die von der reellen Achse $1$ und der Achse $\hat{u}$ aufgespannt wird**, bewegt sich der Punkt $1$ in Richtung $\hat{u}$. In der Projektion ist das keine sichtbare Drehung, sondern ein Wandern der Punkte entlang von $\hat{u}$.

2. In der **dazu senkrechten Ebene** dreht sich der 3D-Raum um die Achse $\hat{u}$.

Beide Drehungen haben denselben Winkel $\theta$. Da die Multiplikation nicht kommutativ ist, unterscheiden sich Links- und Rechtsmultiplikation ($q \cdot p$ und $p \cdot q$) in der Drehrichtung der zweiten Rotation.

### Rotationen

Nun können wir Quaternionen nutzen, um einen Vektor $\vec{v} = \begin{pmatrix} v_x \\\\ v_y \\\\ v_z \end{pmatrix} \in \mathbb{R}^3$ um eine Achse zu drehen.

#### Vorgehen

Gegeben sind die Drehachse als Einheitsvektor $\hat{u} = u_x i + u_y j + u_z k$ und der Drehwinkel $\varphi$.

1. Der Vektor wird als **reine Quaternion** geschrieben:

$$p = v_x i + v_y j + v_z k$$

2. Die **Rotationsquaternion** ist eine Einheitsquaternion mit dem **halben** Drehwinkel (Polarform mit $\theta = \varphi/2$):

$$q = \cos\frac{\varphi}{2} + \hat{u}\,\sin\frac{\varphi}{2}$$

3. Der Vektor wird mit $q$ von links und mit $q^{-1}$ von rechts multipliziert:

$$p' = q \cdot p \cdot q^{-1} = q \cdot p \cdot \overline{q}$$

4. $p'$ ist wieder eine reine Quaternion. Ihre Komponenten sind der gedrehte Vektor $\vec{v}'$.

Die Multiplikation $q \cdot p$ allein genügt nicht: Sie dreht den 4D-Raum, und das Ergebnis hat im Allgemeinen einen Realteil $\neq$ 0. Der Punkt würde den 3D-Raum der reinen Quaternionen also verlassen. Die zweite Multiplikation mit $q^{-1}$ von rechts macht die Rotation in der Ebene $(1, \hat{u})$ wieder rückgängig und **verdoppelt** die Rotation in der dazu senkrechten Ebene.

Das lässt sich direkt nachrechnen. Man zerlegt $\vec{v}$ in einen Anteil parallel und einen Anteil senkrecht zur Achse $\hat{u}$:

- **Parallel zu $\hat{u}$:** $p_{\parallel}$ ist ein Vielfaches von $\hat{u}$ und vertauscht daher mit $q$. Es folgt $q\,p_{\parallel}\,q^{-1} = p_{\parallel}$. Die Achse bleibt also unverändert.
- **Senkrecht zu $\hat{u}$:** Für zwei zueinander senkrechte reine Quaternionen gilt $\hat{u}\,p_{\perp} = -p_{\perp}\,\hat{u}$. Daraus folgt $p_{\perp}\,q^{-1} = q\,p_{\perp}$ und somit

$$q\,p_{\perp}\,q^{-1} = q^2\,p_{\perp} = \left(\cos\varphi + \hat{u}\sin\varphi\right)p_{\perp} = \cos\varphi\;p_{\perp} + \sin\varphi\;(\hat{u} \times p_{\perp})$$

Das ist genau die Drehung von $p_{\perp}$ um den Winkel $\varphi$ um die Achse $\hat{u}$ (Formel von Rodrigues).
Da der Faktor $q$ zweimal auftritt (einmal links, einmal rechts), wirkt der Winkel $\theta = \varphi/2$ zweimal. Daher braucht man den **halben Winkel**.

Ausserdem bleibt die Länge erhalten:

$$|q\,p\,q^{-1}| = |q|\,|p|\,|q^{-1}| = |p|$$

#### Eigenschaften

- **Umkehrung:** $q^{-1} = \overline{q}$ beschreibt die Drehung um $-\varphi$ um dieselbe Achse.

- **Verkettung:** Wird zuerst mit $q_1$ und danach mit $q_2$ gedreht, gilt $q_2\,(q_1\,p\,q_1^{-1})\,q_2^{-1} = (q_2 q_1)\,p\,(q_2 q_1)^{-1}$
Die Gesamtrotation wird also durch die Quaternion $q = q_2 \cdot q_1$ beschrieben. Wie bei Rotationsmatrizen darf die Reihenfolge nicht vertauscht werden.

- **Doppelte Überdeckung:** $q$ und $-q$ beschreiben dieselbe Rotation, denn $(-q)\,p\,(-q)^{-1} = q\,p\,q^{-1}$. Auf der 3-Sphäre gehören also je zwei gegenüberliegende Punkte zur selben Rotation. Eine Drehung um $n°$ ergibt $q \to -q$, erst nach $2n°$ kommt man zur selben Quaternion zurück.

- **Identität:** $q = 1$ (und $q = -1$) ist die Drehung um $0°$.

#### Umrechnung in eine Rotationsmatrix

Für eine beliebige Quaternion $q = w + xi + yj + zk$ ist die zugehörige Rotationsmatrix:

$$R = \begin{pmatrix} w^2 + x^2 - y^2 - z^2 & 2(xy - wz) & 2(xz + wy) \\\\ 2(xy + wz) & w^2 - x^2 + y^2 - z^2 & 2(yz - wx) \\\\ 2(xz - wy) & 2(yz + wx) & w^2 - x^2 - y^2 + z^2 \end{pmatrix}$$

Wenn $q$ eine Einheitsquaternion ist, sodass $w^2 + x^2 + y^2 + z^2 = 1$ , lassen sich die Hauptdiagonalelemente der Matrix vereinfachen:

$$R = \begin{pmatrix} 1-2(y^2+z^2) & 2(xy - wz) & 2(xz + wy) \\\\ 2(xy + wz) & 1-2(x^2+z^2) & 2(yz - wx) \\\\ 2(xz - wy) & 2(yz + wx) & 1-2(x^2+y^2) \end{pmatrix}$$
