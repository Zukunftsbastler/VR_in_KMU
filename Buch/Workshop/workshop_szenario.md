---
title: "Workshop-Szenario und Durchführung"
---

Dieses Kapitel dokumentiert den konkreten Aufbau, die Spielmechanik, die Stichprobenstruktur und den Ablauf des an der Hochschule Flensburg entwickelten und durchgeführten **VR-Verhandlungsworkshops (Workshop I)**.

---

## VR-Umgebung und Szenario-Design

Der Workshop bildet eine räumlich verteilte, strategische Verhandlungssituation im Unternehmenskontext ab, formalisiert als **Principal-Agent-Dilemma mit zwei konkurrierenden Agenten** (vgl. das formale Modell im Folgekapitel *Spieltheoretisches Modell*). Die Anwendung wurde eigenständig in **Unity** mit Mehrbenutzer-Synchronisation (**Photon**) für erschwingliche, weit verbreitete Standalone-Headsets (zwei Meta Quest Pro, eine Meta Quest 3; ergänzende Geräteprüfungen erfolgten auch auf Meta Quest 2 und Pico) entwickelt. Damit wurde bewusst getestet, wie weit sich eine für KMU bezahlbare, in Belegschaften zunehmend vertraute Geräteklasse mit eigener Szenenkontrolle und lokalem Master-Client betreiben lässt, statt vollständig von geschlossenen kommerziellen Meeting-Clouds abhängig zu sein.

### Virtueller Besprechungsraum und Sitzordnung

- **Raumkonzept (Glasbox):** Die Verhandlung findet in einem gläsernen Konferenzraum mit einer großen, schwebenden Ergebniswand statt, auf der aktuelle Runde, verbleibender Timer, Gesamtbudget sowie die öffentlichen Unternehmenskennzahlen beider Vorschläge live angezeigt werden.
- **Austauschbare Außenumgebung:** Die äußere Kulisse außerhalb der Glasbox ist umschaltbar, etwa von einem modernen **Coworking-Office** (@fig-vr-coworking in Kapitel 6) zu einer futuristischen **Weltraum-/Galaxie-Umgebung** (@fig-ws-galaxy). Dies demonstriert unmittelbar die subjektive Gestaltungsfreiheit virtueller Räume.
- **Sitzordnung:** Die drei Teilnehmenden sitzen an einem elliptischen Konferenztisch. Der **Prinzipal (CEO)** sitzt am Kopfende des Tisches; die beiden **Agenten** (Abteilungsleitungen) sitzen sich an den Längsseiten gegenüber, jeweils mit privaten Tischeinblendungen für ihre Eingaben und persönlichen Nutzenwerte.

![Alternative Umgebungskulisse der VR-Verhandlungsplattform: identische Glasbox im Weltraum-/Galaxie-Setting](assets/screenshots/overview_galaxy.jpg){#fig-ws-galaxy fig-alt="Screenshot der Unity-VR-Umgebung mit umschaltbarer Galaxie-Kulisse rund um den gläsernen Konferenzraum"}

### Spielmechanik, Zeitdruck und „Hidden Agenda“

- **Wiederholtes Spiel mit stochastischem Ende:** Um realistischen Reputationsaufbau zu testen und klassische *Backward-Induction*-Effekte der letzten Runde zu vermeiden, ist die genaue Rundenzahl den Teilnehmenden unbekannt. Gespielt werden mindestens **drei Runden**; ab Runde 4 sinkt die Fortsetzungswahrscheinlichkeit sukzessive (ab Runde 7 < 1 %).
- **Zeitdruck:** Jede Runde ist auf **3 bis 5 Minuten** begrenzt. Der bewusste Zeitdruck erzeugt kognitive Last und bildet realitätsnahe Entscheidungen unter unvollständiger Analyse ab.
- **Inputs, Outputs und Informationsasymmetrie:**
  - Beide Agenten verteilen in jeder Runde ein Budget auf vier wechselnde **Inputvariablen** (z. B. Personalstunden, Maschinenstunden).
  - Über nichtlineare, den Teilnehmenden unbekannte Transformationsfunktionen erzeugen diese Inputs vier öffentliche **Unternehmens-Outputs** (*Direkter Umsatz*, *Zukünftige Zinsen*, *Sekundäre Effekte*, *Ethische Aspekte* sowie der daraus resultierende *Rohertrag*), anhand derer der Prinzipal einen der beiden Vorschläge auswählt (**„APPROVED“**).
  - **Private Nutzenfunktion (Hidden Agenda):** Jeder Agent erhält eine zufällige Persona mit drei persönlichen Zielen (z. B. *Idealismus*, *Zugehörigkeit*, *Stressfreiheit* oder *Machtstreben*), die an bestimmte Inputvariablen gekoppelt sind (bis zu 10 Punkte pro Ziel, max. 30 Punkte pro Runde). Die tatsächliche Auszahlung hängt davon ab, welcher Vorschlag vom Prinzipal angenommen wird (@fig-ws-bigscreen).

![Detailansicht im Workshop: „APPROVED“-Entscheidung auf dem Hauptdisplay sowie private Nutzenpunkte („Privater Nutzen“) im Sichtfeld eines Agenten](assets/screenshots/agent_big_screen.jpg){#fig-ws-bigscreen fig-alt="Nahaufnahme im VR-Meetingraum mit genehmigtem Angebot auf dem großen Bildschirm und privater Nutzenanzeige auf dem Tisch"}

---

## Stichprobe und Gruppenzusammensetzung

Zwischen dem **13. November und 2. Dezember 2025** wurden **fünf auswertbare Experimentalgruppen** mit insgesamt **n = 15 Teilnehmenden** durchgeführt. Eine Gruppe brach ihren ersten Versuch aufgrund anfänglicher Regelverwirrung rasch ab und absolvierte einen wiederholten Durchgang, der in die Auswertung einging.

- **Demografie & Rekrutierung:** Ausschließlich BWL-Erstsemesterstudierende aus der Lehrveranstaltung *Digitale Wirtschaft* (Hochschule Flensburg). Die Teilnahme war freiwillig, motiviert durch technologische Neugier und ohne finanzielle Vergütung oder Notenrelevanz.
- **VR-Vorerfahrung:** Nahezu alle Teilnehmenden waren VR-Erstnutzer; lediglich eine Person gab an, zwei Jahre zuvor einmal ein VR-Headset getragen zu haben.
- **Heterogene Gruppenbildung:** Basierend auf dem Vorab-Test zur Technikaffinität (ATI-S) wurden die Gruppen bewusst heterogen zusammengesetzt.
- **Sonderfall:** In einer Gruppe fiel eine angemeldete Person kurzfristig aus; hier übernahm der betreuende Professor die Rolle des Prinzipals, um die Durchführbarkeit für die übrigen Teilnehmenden sicherzustellen.

---

## Ablauf und Datenerhebung (7 Phasen)

Um akustisches Übersprechen (*Audio Bleed*) zu verhindern und authentische räumliche Distanz herzustellen, wurden die Teilnehmenden für die gesamte VR-Phase in **drei getrennte physische Räume** aufgeteilt:

![Flussdiagramm des 7-Phasen-Ablaufs in Workshop I (vom Pre-Assessment und 1:1-Onboarding über den räumlich getrennten VR-Durchlauf bis zum Kurzinterview)](assets/charts/workshop_ablauf_7phasen.svg){#fig-ws-ablauf fig-alt="Prozessdiagramm der sieben Durchführungsphasen im VR-Verhandlungsworkshop"}

1. **Vorbereitungsphase:** Begrüßung der Gruppe in einem ruhigen Seminar- oder Büroraum.
2. **Pre-Assessment:** Einverständniserklärung, Ausfüllen der ATI-Kurzskala (3 Items) [@franke2019ati] sowie der Baseline-Messung auf der Fast Motion Sickness Scale (FMS, Pre) [@keshavarz2011fms].
3. **Briefing und Rollenverteilung:** Kurze Einführung in das Principal-Agent-Szenario; quasi-zufällige Rollenzuweisung über vorbereitete Rollenkarten an den Sitzplätzen.
4. **Individuelles 1:1-VR-Onboarding:** Jede Person wird einzeln in ihren separaten Raum begleitet und in Sitzhaltung, Headset-Justierung sowie Controller-Bedienung eingewiesen.
5. **Durchführung & Steuerung („Master Client“):** Ein zentraler *Master Client* (Beobachter-/Steuerungsmodus) steuert Rundenstart, Rollenverteilung und Zufallsmechanik und zeichnet Audio sowie Avatar-Bewegungen für die spätere CIPD-Kodierung auf.
6. **Post-Assessment:** Unmittelbar nach Absetzen des Headsets folgen die zweite FMS-Messung (Post) sowie der User Experience Questionnaire Short (UEQ-S, 8 Items) [@schrepp2017ueqs].
7. **Qualitatives Kurzinterview:** Abschließendes, halbstrukturiertes Kurzinterview (ca. 5–8 Minuten) zu vier Leitfragen: (a) erstes Bauchgefühl, (b) Vergleich zu Videokonferenzen, (c) Bedienbarkeit und Arbeitswert sowie (d) Praxistauglichkeit und Hürden im Unternehmen.

---

## Zentrale Beobachtungen aus dem Workshop-Betrieb

- **Spontane räumliche Kommunikation:** Über die Master-Client-Aufzeichnungen ließen sich trotz physischer Trennung regelmäßig natürliche Zeigegesten sowie Kopf- und Körperdrehungen zum jeweils aktiven Sprecher beobachten.
- **Selektiver Informationsumgang:** Teilnehmende schützten ihre privaten Nutzenpunkte (*Hidden Agenda*) konsequent, sprachen jedoch überraschend offen über ihre Inputvariablen, teils in der irrigen Annahme, der Prinzipal könne diese ohnehin einsehen (vgl. Cheap-Talk-Hypothese H10).
- **Umgang mit Motion Sickness:** Das sitzende Design minimierte Beschwerden bei der Mehrheit (64 % bzw. 9 von 14 auswertbaren Post-Messungen mit FMS = 0). Eine Person (bereits im Pre-Test mit FMS = 8 vorbelastet) entwickelte jedoch starke Übelkeit (FMS = 20) und hielt aus Pflichtgefühl bis zum Ende durch, ohne die Versuchsleitung zu informieren. Dies ist ein wichtiger Befund für betriebliche Abbruch- und Check-in-Protokolle (Kap. 6 & 7).
