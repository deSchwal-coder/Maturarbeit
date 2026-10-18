# Maturitätsarbeit

## Autor

**Prajwal Joshi**, 2026

Betreut durch **Michael Anderegg**

## Thema

**3D-Grafiken**, also die Darstellungen von Objekten und Szenen im dreidimensionalen Raum, sind in der heutigen Zeit allgegenwärtig, sei es in Form von Bildern, Videos oder Spielen.
Doch wie die Geometrie hinter diesen erst ermöglicht wird, geht auf **Überlegungen und Berechnungen in der Mathematik** zurück.

## Ziel der Arbeit

### **Programmieren einer eigenen 3D-Simulation**

Dabei muss ich auf die folgenden Bedingungen achten:

- Das Programm soll **selber** die Lage von sämtlichen dreidimensionalen Formen sowie deren Änderungen im Raum (hauptsächlich in Form von Translationen und Rotationen) möglichst präzis berechnen und darstellen können.

- Für die geometrischen Berechnungen werden sämtliche Ansätze verwendet und verglichen:
  - **3x3-Matrizen**
  - **Eulerwinkel**
  - **Quaternionen**

- Für die Animationen und Steuerung wird **pygame** verwendet.

- Auf die spezifischen 3D-Funktionen (von matplotlib), die die eigentlichen Berechnungen und Projektionen selber durchführen, wird verzichtet.

- Eine weitere Python-Bibliothek, die verwendet wird (hauptsächlich um die Daten der Vektoren und Matrizen zu speichern) ist **numpy**.

- Was wird untersucht?
  - Effizienz von den unterschiedlichen Rechnungsarten (z.B nur mit Quaternionen rechnen oder diese zuerst in 3x3-Matrizen umzuwandeln) bestimmen und vergleichen
  - Gimbal Lock: In welchen Situationen wird das probelmatisch?
  - 

## Ordnerstruktur

- *`Theorie`*: beinhaltet Notitzen und zusätzliche Dateien zu allen **theoretischen Grundlagen**

- *`Dokuementation`*: **Dokumentation meines Arbeitsprozesses**, beinhaltet auch Protokolle/Zusammenfassungen der Gespräche mit meiner Betreuungsperson sowie verworfene Ideen und Konzepte

- *`Zeitplan`*: **Planung des Arbeitsprozesses**, zeitliche Reihenfolge der einzlenen Arbeitsschritte (im Idealfall soll dieser Plan eingehalten werden)

- *`Code`*:
