# Eulerwinkel

Unter Eulerwinkel versteht man eine Folge von drei Winkeln ($\alpha$, $\beta$ und $\gamma$), mit denen **die Lage eines Bezugssystems im Bezug auf ein anderes Bezugssystems** bestimmt wird. Die drei Rotationen erfolgen um je eine der drei Grundachsen.

### Beispiele

**"3 - 2 - 1"** $\rightarrow$ Drehung des Koordinatensystems um:
1. die originelle z-Achse **("3")** um den Winkel $\alpha$
2. die lokale y-Achse **("2")** um den Winkel $\beta$
3. die lokale x-Achse **("1")** um den Winkel $\gamma$

<img title="" src="Bilder\Eulerwinkel313-0.png" alt="3-1-3(0)" width="200" style="zoom:300%;"> <img title="" src="Bilder\Eulerwinkel313-1.png" alt="3-1-3(1)" width="200" style="zoom:300%;"> <img title="" src="Bilder\Eulerwinkel313-2.png" alt="3-1-3(2)" width="200" style="zoom:300%;"> <img title="" src="Bilder\Eulerwinkel313-3.png" alt="3-1-3(3)" width="200" style="zoom:300%;">

*https://www.youtube.com/watch?v=gzliGOj9P7w&list=WL&index=9*

**"3 - 1 - 3"** $\rightarrow$ Drehung des Koordinatensystems um:
1. die originelle z-Achse **("3")** um den Winkel $\alpha$
2. die lokale x-Achse **("1")** um den Winkel $\beta$
3. die lokale z-Achse **("3")** um den Winkel $\gamma$

<img title="" src="Bilder\Eulerwinkel321-0.png" alt="3-2-1(0)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-1.png" alt="3-2-1(1)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-2.png" alt="3-2-1(2)" width="200" style="zoom:150%;"> <img title="" src="Bilder\Eulerwinkel321-3.png" alt="3-2-1(3)" width="200" style="zoom:150%;">

*https://www.youtube.com/watch?v=2Cwa6hfn2K0&list=WL&index=11*

(Es handelt sich dabei um **intrinsische Rotationen**, wo die Achsen sich auch mitdrehen, im Gegnsatz zu **extrinsischen Rotationen**, wo sich nur das Objekt um statische Achsen rotiert.)


## Roll-Nick-Gier Winkel (beschreibt die Ausrichtung eines Flugzeugs)

<img title="" src="Bilder\Roll_Nick_Gier.png" alt="Roll_Nick_Gier" width="300" style="zoom:150%;">

*https://de.wikipedia.org/wiki/Roll-Nick-Gier-Winkel*

### $\rightarrow$ Diese Rotationen können als Matrizen geschrieben werden!

$R_{x}, R_{y}, R_{z} =$ Rotation um eine der drei Grundachsen um einen Winkel.

$$R_{321} = R_{z} \cdot R_{y} \cdot R_{x}$$

$$R_{313} = R_{z} \cdot R_{x} \cdot R_{z}$$

$$R_{231} = R_{y} \cdot R_{z} \cdot R_{x}$$

$$...$$


## Gimbal Lock

Wenn man mit Eulerwinkel arbeitet, kann ein Phänomen namens **Gimbal Lock** auftreten.

### Gimbalsystem

<img title="" src="Bilder\Gimbalsystem.png" alt="Gimbalsystem" width="300" style="zoom:140%;">

*https://commons.wikimedia.org/wiki/File:No_gimbal_lock.png*

Ein **Gimbalsystem** (auch genannt als eine kardanische Aufstellung), besteht aus **drei drehbaren und ineinander verschachtelten Ringen**, die ein im Zentrum befestigtes Objekt (in obrigen Bild ein Flugzeug) ermöglichen, sich im Raum frei zu drehen. Die Drehungen der Ringe entsprechen die Eulerwinkel für die Lage des Flugzeugs: Der rote Ring  gibt den **Gierwinkel** (Drehung um die z-Achse) an, der güne Ring den **Nickwinkel** (Drehung um die y-Achse) und der blaue Ring den **Rollwinkel** (Drehung um die x-Achse).

Wenn nun der grüne Ring das Flugzeug um 90 Grad dreht, sodass es entweder nach oben oder nach unten schaut, überlappen sich dann die Rotationen des roten und des blauen Rings. Zwei der drei Ringe rotieren also das Flugzeug um dieselbe Achse. 

**$\rightarrow$ Ein Freiheitsgrad geht verloren!**
