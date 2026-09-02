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

Da wir uns im Raum nur drei Dimensionen vorstellen können, muss der gesamte 4D-Raum auf 3D projizieren.

<img title="" src="Bilder\4D_Kugel.png" alt="Repräsentation einer vierdimensionalen Kugel als eine dreidimensionale Kugel" width="500" style="zoom:300%;">

*https://youtu.be/jTgdKoQv738?si=RI01SNXnGWI6PcWf&t=445 (Das originelle Bild ist auf Englisch. In MS-Paint habe ich die englischen Textstellen durch deutsche ersetzt.)*

Die obere Grafik zeigt eine 4D-Kugel ("3-Sphäre") als eine 3D-Kugel ("2-Sphäre"), wobei die rote Äquatorebene den 3D-Raum mit der Basis $i$, $j$ und $k$ repräsentiert. Der Äquator repräsentiert eine 2-Sphäre Die reelle Achse steht senkrecht zu den drei Achsen des 3D-Raums. Jeder Punkt auf der Kugel steht für eine Einheitsquaternion (angenommen, der Radius der Kugel ist 1).

<img title="" src="Bilder\3D_Raum.png" alt="Projektion des 4D-Raums" width="400" style="zoom:140%;">

*https://www.geogebra.org/3d?lang=de*

Das obrere Bild zeigt den dreidimensionalen Vektorraum, der als eine Äquatorebene in der Kugel   i, j und k liegen jeweils in der x-, y- und z-Achse. Der Punkt 1  liegt in dieser vierten Achse mit einem Abstand von 1, doch es scheint wegen unserer begrenzter Ansicht am Ursprung zu liegen.

## Quaternionenmultiplikation grafisch verstehen

## Rotationen
