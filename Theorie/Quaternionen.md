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
