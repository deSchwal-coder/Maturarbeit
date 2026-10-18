# 3D-Transformationen mit Matrizen

Jeder Punkt $P(a|b|c)$ im 3D-Raum ( $\mathbb{R^3}$ ) wird mit einem **Vektor**

$$\vec{v}=\begin{pmatrix} a \\\\ b \\\\ c \end{pmatrix}$$

dargestellt.

$$\begin{pmatrix} a \\\\ b \\\\ c \end{pmatrix} = a\begin{pmatrix}1\\\\0\\\\0\end{pmatrix} + b\begin{pmatrix}0\\\\1\\\\0\end{pmatrix} + c\begin{pmatrix}0\\\\0\\\\1\end{pmatrix}$$

**Basisvektoren** von $\mathbb{R^3}$:

<img title="" src="Bilder\Einheitsvektoren.png" alt="Einheitsvektoren" width="400" style="zoom:150%;">

*https://www.math3d.org*

$$\begin{pmatrix}1\\\\0\\\\0\end{pmatrix} = \vec{e_1}, \begin{pmatrix}0\\\\1\\\\0\end{pmatrix} = \vec{e_2}, \begin{pmatrix}0\\\\0\\\\1\end{pmatrix} = \vec{e_3}$$

## Lineare Transformation/Abbildung $f: P(a|b|c) \rightarrow P'(a'|b'|c')$

Zuerst müssen die **Bilder der Basisvektoren** bestimmt werden:

$$\vec{e_1} \rightarrow \begin{pmatrix}2\\\\0\\\\1\end{pmatrix}, \vec{e_2} \rightarrow \begin{pmatrix}3\\\\-2\\\\2\end{pmatrix}, \vec{e_3} \rightarrow \begin{pmatrix}-3\\\\1\\\\4\end{pmatrix}$$

Nun können wir den **Bildpunkt** von $P$ berechnen:

$$\begin{pmatrix}a'\\\\b'\\\\c'\end{pmatrix} = a\begin{pmatrix}2\\\\0\\\\1\end{pmatrix} + b\begin{pmatrix}3\\\\-2\\\\2\end{pmatrix} + c\begin{pmatrix}-3\\\\1\\\\4\end{pmatrix} = \begin{pmatrix}2a+3b-3c\\\\-2b+c\\\\a+2b+4c\end{pmatrix} = \begin{pmatrix}2&3&-3\\\\0&-2&1\\\\1&2&4\end{pmatrix} \begin{pmatrix} a\\\\b\\\\c\end{pmatrix}$$

Die **Matrix**

$$M = \begin{pmatrix}2&3&-3\\\\0&-2&1\\\\1&2&4 \end{pmatrix}$$

beschreibt die lineare Transformation.

Um herauszufinden, wo ein beliebiger Vektor $\vec{v}$ nach dieser Transformation landet, multipliziert man die Matrix mit dem Vektor: $f(\vec{v}) = M \cdot \vec{v}$.

## Verkettung

Gegeben sind zwei Lineare Abbildungen: $f(\vec{v}) = M \cdot \vec{v}$ und $g(\vec{v}) = N \cdot \vec{v}$. Mit **Matrix-Multiplikation** können diese verkettet werden:

$$(f∘g)(\vec{v}) = M \cdot (N \cdot \vec{v}) = M \cdot N \cdot \vec{v}$$
(zuerst g, dann f)

**oder:**

$$(g∘f)(\vec{v}) = N \cdot (M \cdot \vec{v}) = N \cdot M \cdot \vec{v}$$
(zuerst f, dann g)

Die Matrix $M \cdot N$ entsteht, wenn zuerst die Abbildung $g$, dann die Abbildung $f$ angewendet wird. Für die Matrix $N \cdot M$ ist die Reihenfolge umgekehrt.

## Wichtige Transformationen

### Skalierung

$$S = \begin{pmatrix}s_x&0&0\\\\0&s_y&0\\\\0&0&s_z\end{pmatrix}$$

Die **x-, y- und z-Komponente eines Vektors** werden um die Faktoren $s_x$, $s_y$ und $s_z$ skaliert.

### Rotation

Um die **x-Achse**:

$$R_x(\phi) = \begin{pmatrix}1&0&0\\\\0&\cos{\phi}&-\sin{\phi}\\\\0&\sin{\phi}&\cos{\phi}\end{pmatrix}$$

Um die **y-Achse**:

$$R_y(\phi) = \begin{pmatrix}\cos{\phi}&0&\sin{\phi}\\\\0&1&0\\\\-\sin{\phi}&0&\cos{\phi}\end{pmatrix}$$

Um die **z-Achse**:

$$R_z(\phi) = \begin{pmatrix}\cos{\phi}&-\sin{\phi}&0\\\\\sin{\phi}&\cos{\phi}&0\\\\0&0&1\end{pmatrix}$$

Ein Vektor wird **um einen Winkel $\phi$ um einer der drei Richtungsachsen** rotiert. Diese Grundrotationen können kombiniert werden, um den Vektor um eine beliebige Achse zu drehen.

### Scherung

Parallel zur **xy-Ebene**:

$$H_{xy} = \begin{pmatrix}1&0&a_x\\\\0&1&a_y\\\\0&0&1\end{pmatrix}$$

Parallel zur **yz-Ebene**:

$$H_{yz} = \begin{pmatrix}1&0&0\\\\a_y&1&0\\\\a_z&0&1\end{pmatrix}$$

Parallel zur **xz-Ebene**:

$$H_{xz} = \begin{pmatrix}1&a_x&0\\\\0&1&0\\\\0&a_z&1\end{pmatrix}$$

Ein Vektor wird **parallel zu einer Koordinatenebene** verschoben. Dreidimensionale Formen werden durch diese Transformation verzerrt, **doch ihr Volumen bleibt erhalten**. $a_x$, $a_y$ und $a_z$ sind die **Scherungsgrade**.

### Translation

$$T = \begin{pmatrix}1&0&0&t_x\\\\0&1&0&t_y\\\\0&0&1&t_z\\\\0&0&0&1\end{pmatrix}$$

 Die x-, y- und z-Komponete des Vektors werden mit $t_x$, $t_y$ und $t_z$ addiert/subtrahiert. Eine Translation wird aber nicht als lineare Abbildung erkannt, da der Ursprung verschoben wird.

## Orientierung von Objekten im 3D-Raum

<img title="" src="Bilder\global_vs_lokal.png" alt="globales und lokales Koordinatensystem" width="300" style="zoom:150%;">

*Bild selber in Canva erstellt*

Das obrige Bild zeigt die Lage eines Würfel mit seinem eigenen **lokalen Koordinatensystem**  mit Basis $b_1, b_2, b_3$ im Bezug auf ein fixes, globales Koordinatensystem (**Weltkoordinatensystem**) mit der Standardbasis $e_1, e_2, e_3$. Wenn der Würfel im Raum nur verschoben wird, stimmt die lokale Basis mit der Standardbasis überein. Wird aber der Würfel rotiert...
