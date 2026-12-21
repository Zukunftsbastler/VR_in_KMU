---
title: "Empirische Untersuchung"
---

Dieses Kapitel dokumentiert die eigenen empirischen Untersuchungen und Praxistests, die im Rahmen des Projekts an der Hochschule Flensburg durchgeführt bzw. aus eng verwandten Vorläuferprojekten übertragen wurden. Neben dem zentralen VR-Verhandlungsworkshop (Workshop I) werden bewusst auch **Negativbefunde** (Smartphone-LiDAR, Consumer-EEG) und **praxisnahe Alternativen** (360°-Fotografie, 3D Gaussian Splatting, virtueller Messestand) dokumentiert, um KMU vor kostspieligen Fehlentscheidungen zu bewahren. Abschließend wird die technische und methodische Architektur des Folge-Workshops mit **lokalem KI-Voice-Avatar (Workshop II)** vorgestellt.

::: {.callout-important title="Zeitstempel beachten: Warum der Zeitpunkt jedes Experiments entscheidend ist"}
Im Feld von VR und KI verändern sich die technischen Möglichkeiten derzeit im Halbjahresrhythmus. Deshalb sind alle hier dokumentierten Befunde strikt mit ihrem **Erhebungszeitpunkt** verortet (@fig-projekt-zeitstrahl). Insbesondere Fortschritte bei **3D-Raumverständnis neuer Frontier-KI-Modelle** (wie jüngste multimodale Generationen à la *GPT-6.3 Astra*) sowie bei **generativen 3D-Modellen** (wie dem großen Upgrade *Microsoft TRELLIS.2*) relativieren ältere Hürden der 3D-Inhaltserstellung aus 2024/2025 erheblich — während menschliche und rechtliche Befunde (Motion Sickness, Benutzerführung, Datenschutz) zeitlos relevant bleiben.
:::

![Chronologischer Projekt- und Technologiereife-Zeitstrahl (2024–2026+): Einordnung aller eigenen Experimente vor dem Hintergrund der rasanten KI- und 3D-Entwicklung](assets/charts/projekt_zeitstrahl.svg){#fig-projekt-zeitstrahl fig-alt="Chronologischer Zeitstrahl der Projekte und Experimente von 2024 bis Ende 2026 im Vergleich zur KI- und 3D-Technologiereife"}

---

## Hauptstudie (Workshop I): VR-Verhandlung im Principal-Agent-Setting

### Studiendesign, Stichprobe und Durchführung

Im Zeitraum vom **13. November bis 2. Dezember 2025** wurden fünf experimentelle Workshop-Durchgänge mit insgesamt **n = 15 Teilnehmenden** (5 Gruppen à 3 Personen) durchgeführt. Die Teilnehmenden übernahmen in einer selbst entwickelten Unity-VR-Multiplayer-Umgebung (Hardware: zwei Meta Quest Pro und eine Meta Quest 3) die Rollen eines Prinzipals (CEO) sowie zweier konkurrierender Agenten (Abteilungsleitungen) eines mittelständischen Technologieunternehmens.

- **Stichprobe:** BWL-Erstsemesterstudierende des Studiengangs *Digitale Wirtschaft* (freiwillige Teilnahme ohne monetäre Kompensation oder Prüfungsrelevanz). Bis auf eine Person verfügten alle Teilnehmenden über keinerlei VR-Vorerfahrung — dies gewährleistete eine homogene Ausgangslage. Die Gruppen wurden anhand ihrer Vorab-Werte zur Technikaffinität (ATI-S) bewusst heterogen zusammengestellt.
- **Räumliche Trennung:** Während der VR-Verhandlung saß jede Person allein in einem separaten physischen Raum, um reale geografische Distanz und akustische Trennung authentisch abzubilden.
- **Ablauf:** (1) Einwilligung & Pre-Test (ATI-S, FMS), (2) Briefing & quasi-zufällige Rollenzuweisung inkl. privater Nutzenfunktion (*Hidden Agenda*), (3) individuelles 1:1-VR-Onboarding, (4) mehrrundige VR-Verhandlung mit stochastischem Spielende und 3–5 Minuten Zeitdruck pro Runde, (5) Post-Test (FMS, UEQ-S) und (6) strukturiertes qualitatives Kurzinterview.

*Die vollständige operationale Dokumentation des Versuchsaufbaus findet sich im Kapitel [Workshop-Szenario](Workshop/workshop_szenario.md), das formale Verhandlungsmodell und der Hypothesenkatalog H1–H18 im Kapitel [Spieltheoretisches Modell](Workshop/spieltheorie.md).*

![Übersicht der selbst entwickelten VR-Verhandlungsumgebung (Glasbox im Coworking-Office mit Live-Ergebniswand und drei Sitzplätzen)](assets/screenshots/overview_coworking.jpg){#fig-vr-coworking fig-alt="Screenshot der Unity-VR-Umgebung mit gläsernem Konferenzraum, großem Ergebnisbildschirm und rundem Verhandlungstisch"}

![Perspektive am virtuellen Verhandlungstisch (Prinzipal-Sicht) mit Avataren, Live-Kennzahlen und rollenspezifischen Displays](assets/screenshots/ots_principal.jpg){#fig-vr-principal fig-alt="Über-die-Schulter-Perspektive des Prinzipals im VR-Meetingraum mit Avataren und individuellen Tischeinblendungen"}

---

### Ergebnisse: Technikaffinität der Stichprobe (ATI-S)

Die Technikaffinität wurde vor dem Experiment mit drei Items der ATI-Kurzskala (Skala 1–6) erhoben [@franke2019ati]. Die Ergebnisse (n = 15) zeigen eine mittlere Gesamtaffinität bei merklicher Streuung:

| Item | Formulierung | M | SD | Verteilungsmuster |
|---|---|---:|---:|---|
| ATI-1 | „Ich beschäftige mich gerne ausführlich mit technischen Systemen.“ | 2,73 | 1,53 | Eher gering, breit gestreut |
| ATI-2 | „Ich probiere gerne die Funktionen neuer technischer Systeme aus.“ | 4,07 | 1,53 | Überwiegend offen, heterogen |
| ATI-3 | „Ich teste gerne neue Technik, auch wenn sie noch nicht perfekt ist.“ | 4,07 | 1,62 | Offen, aber stark heterogen |

![Antwortverteilung der ATI-Kurzskala in der Workshop-Stichprobe (n = 15, Skala 1–6)](assets/charts/atis_distribution.svg){#fig-atis-chart fig-alt="Gestapeltes Balkendiagramm zur Technikaffinität ATI-S der 15 Workshop-Teilnehmenden"}

Auffällig ist die Diskrepanz zwischen Item 1 (tiefgehende Auseinandersetzung, M = 2,73) und den Items 2 und 3 (Ausprobierfreude, M = 4,07): Viele Teilnehmende sehen sich selbst nicht als Technikspezialisten, sind aber neugierig genug, neue Systeme auszuprobieren — ein Profil, das typischen KMU-Belegschaften sehr nahekommt.

---

### Ergebnisse: Simulator Sickness / Motion Sickness (FMS)

Die Fast Motion Sickness Scale (FMS, Skala 0–20) [@keshavarz2011fms] wurde vor und nach der VR-Session erhoben.

- **Pre-Test (Baseline, n = 12 auswertbar):** Der Median lag bei 0 (keine Ausgangssymptome). Zwei Teilnehmende gaben bereits vor Beginn leichte Vorbelastungen an (FMS = 8 in Gruppe 3; FMS = 4 in Gruppe 5).
- **Post-Test (n = 14 auswertbar; eine Person ohne Post-Angabe in Gruppe 5):** **9 Teilnehmende (64 %)** blieben völlig beschwerdefrei (FMS = 0), **5 Teilnehmende (36 %)** wiesen erhöhte Werte auf. Auffällig: Bei zwei der fünf Betroffenen lag bereits im Pre-Test eine Vorbelastung vor (Anstieg von 8 auf 20 in Gruppe 3 bzw. von 4 auf 6 in Gruppe 5).

| Gruppe | Betroffene Personen (Post FMS > 0) | Maximalwert | Auffälligkeiten |
|---|---|---:|---|
| 1 | 0 von 3 | 0 | Kein Befund |
| 2 | 0 von 3 | 0 | Kein Befund |
| 3 | 1 von 3 | **20** | Extremfall; Teilnehmende meldete starke Übelkeit erst nach Versuchsende |
| 4 | 2 von 3 | 10 | Zwei Personen betroffen (FMS = 10 und FMS = 5) |
| 5 | 2 von 3 | 6 | Zwei Personen betroffen (FMS = 6 und FMS = 2) |

![Veränderung der Motion-Sickness-Belastung (FMS) vor und nach dem VR-Workshop nach Gruppen](assets/charts/fms_pre_post.svg){#fig-fms-chart fig-alt="Vergleich der FMS-Werte vor und nach dem VR-Workshop mit Hervorhebung des Extremfalls FMS 20"}

::: {.callout-warning title="Praxiskonsequenz aus dem Extremfall (FMS = 20)"}
Selbst im sitzenden VR-Setting trat ein starker Fall von Motion Sickness auf — und die betroffene Person brach aus Pflichtgefühl **nicht** von sich aus ab. Für den betrieblichen Einsatz in KMU sind proaktive Kurz-Check-ins während der Session sowie explizit kommunizierte, stigmasfreie Ausstiegsmöglichkeiten (z. B. Wechsel auf 2D-Desktop) unverzichtbar.
:::

---

### Ergebnisse: User Experience (UEQ-S)

Der User Experience Questionnaire Short (UEQ-S, 8 Items, Skala 1–7) [@schrepp2017ueqs] wurde unmittelbar nach der VR-Session erhoben (n = 15) und trennt zwischen **pragmatischer Qualität** (Usability/Aufgabenerfüllung) und **hedonischer Qualität** (Stimulation/Erlebniswert):

| Dimension | Item (Pol 1 ↔ Pol 2) | M | SD | Einordnung |
|---|---|---:|---:|---|
| Pragmatisch | behindernd ↔ unterstützend | 5,67 | 0,90 | Klar unterstützend, homogen |
| Pragmatisch | kompliziert ↔ einfach | 5,53 | 1,41 | Tendenz zu einfach, heterogen |
| Pragmatisch | ineffizient ↔ effizient | 6,00 | 1,07 | Klar effizient |
| Pragmatisch | verwirrend ↔ übersichtlich | **4,93** | **1,79** | Polarisiert, **höchste Streuung** |
| Hedonisch | langweilig ↔ spannend | 6,00 | 1,20 | Klar spannend |
| Hedonisch | uninteressant ↔ interessant | 6,33 | 0,72 | Sehr interessant, homogen |
| Hedonisch | konventionell ↔ originell | 5,73 | 1,28 | Überwiegend originell |
| Hedonisch | herkömmlich ↔ neuartig | **6,67** | **0,49** | Nahezu einstimmig neuartig |

![UEQ-S-Ergebnisprofil der VR-Verhandlungsumgebung: Pragmatische Qualität (∅ 5,53) vs. Hedonische Qualität (∅ 6,18) bei n = 15](assets/charts/ueqs_profile.svg){#fig-ueqs-chart fig-alt="Balken- und Profildiagramm der acht UEQ-S-Items mit Mittelwerten und Standardabweichungen"}

**Interpretation:** Die **hedonische Qualität (Spaß-, Reiz- und Neuheitswert: ∅ 6,18/7)** überragt die **pragmatische Qualität (Bedienbarkeit und Aufgabenerfüllung: ∅ 5,53/7)** deutlich. Die höchste Streuung bei *verwirrend ↔ übersichtlich* (SD = 1,79) deckt sich unmittelbar mit den Beobachtungsprotokollen und Interviews: Nicht die VR-Brille verwirrte die Teilnehmenden, sondern die bewusst komplexen Variablenbezeichnungen der Simulation. Für KMU gilt daher: **Eine klare, selbsterklärende Benutzerführung ist wichtiger als beeindruckende Grafik.**

---

### Ergebnisse: Verhaltensbeobachtung (CIPD-Kodierung)

Über die Aufzeichnungen des Master-Clients wurden strukturierte Verhaltens- und Prozessdaten (CIPD) kodiert. In den vollständig auswertbaren Gruppen 3 bis 5 traten natürliche Kommunikationsmuster des Präsenzmeetings zuverlässig auf, obwohl die Personen physisch getrennt saßen:

| Gruppe | Deiktische Gesten (Zeigen) | Soziale Zuwendung (Kopf/Körper) | Annäherung | Emotionale Gesten | Controller-/HMD-Probleme | Fragen an Leitung |
|---|---:|---:|---:|---:|---:|---:|
| 1 | *n. a.* | *n. a.* | *n. a.* | *n. a.* | 4 | 3 |
| 2 | *n. a.* | *n. a.* | *n. a.* | *n. a.* | 0 | 3 |
| 3 | 7 | 9 | 4 | 3 | 0 | 2 |
| 4 | 3 | 10 | 3 | 3 | 2 | 3 |
| 5 | 2 | 6 | 1 | — | 1 | 1 |

*Hinweis: In den Gruppen 1 und 2 war die Gestik-Kodierung aufgrund technischer Aufzeichnungseinschränkungen nicht vollständig auswertbar.*

- **Flow- und Breakdown-Dynamik:** Flow entstand meist ab Runde 2–3 durch intensiven Wettbewerb zwischen den Agenten oder aktive Moderation durch den Prinzipal. Breakdowns gingen deutlich häufiger auf Verständnisfragen zur Simulationslogik als auf Hardware-Störungen zurück.

---

### Ergebnisse: Qualitative Inhaltsanalyse (Kurzinterviews)

Die Kurzinterviews aller 15 Teilnehmenden wurden mittels strukturierender qualitativer Inhaltsanalyse ausgewertet (**102 codierte Einzelaussagen** in sechs Kategorien):

| Kategorie | Anzahl (n) | Anteil | Zentrale Erkenntnis |
|---|---:|---:|---|
| **Immersion** | 29 | 28 % | Starkes Vergessen der realen Umgebung; körperliche Reflexe (*„Ich wollte meine Hände wirklich auf dem Tisch ablegen“*) |
| **Soziale Präsenz** | 20 | 20 % | Gemeinsames Raumgefühl klar stärker als im Videocall; fehlende Mimik bremst jedoch feine Überzeugungsarbeit |
| **Technische Umsetzung** | 19 | 19 % | Live-Grafiken gelobt; fehlende Notizfunktion, unklare Variablenlabels und „spielartige“ Optik kritisiert |
| **Praxispotenzial** | 17 | 17 % | Hoch für Kreativ-Workshops, Strategie-Meetings und Lernen; gering für Routine-Absprachen |
| **Diskussionsszenario** | 9 | 9 % | Wettbewerbs- und Rollendynamik wurde durch VR emotional verstärkt, nicht entpersonalisiert |
| **Vergleich Online-Meeting** | 8 | 8 % | Höherer Fokus (*„In Zoom kann man noch aufs Handy schauen, hier nicht“*), aber höhere Einstiegshürde |
| **Gesamt** | **102** | **100 %** | **Konsens: VR ergänzt Videokonferenzen — ersetzt sie aber nicht** |

![Verteilung der 102 codierten Aussagen aus den qualitativen Kurzinterviews nach Kategorien](assets/charts/qualitative_categories.svg){#fig-qual-chart fig-alt="Horizontales Balkendiagramm der sechs Kategorien der qualitativen Inhaltsanalyse mit absoluten und prozentualen Anteilen"}

### Zwischenfazit Workshop I für den KMU-Kontext

Workshop I belegt konvergent über Fragebögen, Verhaltensbeobachtung und Interviews: **VR funktioniert im betrieblichen Kontext als fokussierende Ergänzung, nicht als genereller Ersatz für Videokonferenzen.** Die Technologie erzeugt hohe Aufmerksamkeit, räumliche Ko-Präsenz und natürliche Interaktion, stellt aber klare Anforderungen an UI-Klarheit, Motion-Sickness-Prävention und den Ausschluss von Neuheitseffekten bei langfristiger Nutzung. Einschränkend ist die externe Validität der studentischen Erstsemester-Stichprobe (n = 15) zu beachten.

---

## Praxisexperiment H1: Smartphone-LiDAR (2024/2025, Negativbefund) & Ausblick 3DGS / TRELLIS.2

### Zielsetzung und Versuchsaufbau (Zeitpunkt: 2024/2025)

Im Rahmen des Projekts wurde geprüft, ob sich handelsübliche Consumer-Smartphones mit integriertem LiDAR-Sensor für einen niedrigschwelligen KMU-Workflow (*Scan → 3D-Mesh → VR*) eignen. Getestet wurden zwei Szenarien: (1) **virtuelle Produktvorstellung** kleiner Alltagsgegenstände (Tasse, Trinkglas, Kugelschreiber, Gitter-Stiftehalter, Telefonhörer) und (2) **virtuelle Gebäudetour** (Büroräume von 5–20 m²). Als Hardware dienten zwei **iPhone 15 Pro** mit der App *3D Scanner App* — bewusst gewählt, weil iPhones im Mittelstand weit verbreitet sind.

### Beobachtungen: Warum reines Smartphone-LiDAR scheiterte

In beiden Kategorien traten gravierende Qualitätsmängel auf, die einen direkten professionellen Einsatz verhinderten:

- **Detailverlust bei Feinstrukturen:** Feine Geometrien (z. B. Gitterstrukturen, Beschriftungen) überschreiten die räumliche Auflösung des Smartphone-LiDAR-Rasters.
- **Konkave Formen und Hohlräume:** Innenflächen (z. B. Tasseninneres, Henkel, verdeckte Kanten) wurden unvollständig oder stark verzerrt erfasst.
- **Loch-Artefakte und schwache Möbelqualität:** An glänzenden Oberflächen sowie Wand-Boden-Übergängen entstanden sichtbare Löcher im Mesh; Möbel wirkten verformt und nicht präsentationstauglich.
- **Physikalisches Transparenzproblem:** Glasscheiben, Fenster und Trinkgläser werden von Infrarot-LiDAR-Strahlen durchdrungen statt reflektiert — sie verschwinden im Scan oder erzeugen massive Artefakte.
- **Hoher Nachbearbeitungsaufwand:** Ohne manuelle Korrektur in 3D-Software (z. B. Blender) waren die Ergebnisse nicht vorzeigbar — damit war die Kernprämisse „einfach für Nicht-Spezialisten“ verfehlt.

::: {.callout-important title="Handlungsempfehlung (Negativbefund LiDAR-Mesh)"}
**Direktes Smartphone-LiDAR-Scanning ist für professionelle VR-Produkt- oder Raumpräsentationen derzeit nicht empfehlenswert.** Für grobe Grundriss-Aufmaße ist es brauchbar; für hochwertige 3D-Objekte benötigen KMU bislang dedizierte Photogrammetrie (z. B. RealityCapture, Metashape) oder professionelle 3D-Laserscan-Dienstleister.
:::

### Technologischer Wendepunkt 2025/2026: 3D Gaussian Splatting (3DGS) & Generative 3D-KI (TRELLIS.2)

Der Negativbefund aus 2024/2025 gilt spezifisch für klassische Polygon-Meshes aus dem Smartphone-LiDAR. Zwei technologische Durchbrüche der Jahre 2025/2026 verändern die Praxisbewertung jedoch grundlegend (@fig-lidar-vergleich):

1. **LiDAR + 3D Gaussian Splatting (3DGS):** 3DGS rekonstruiert Räume und Objekte KI-gestützt und fotorealistisch aus normalem Videomaterial. Der LiDAR-Sensor dient dabei nicht mehr als Endprodukt, sondern als **komplementäres Tiefengerüst** — er beschleunigt die Initialisierung (*Point Cloud Prior*), garantiert **absolute Maßstabstreue** und verankert kontrastarme weiße Wände, während die 48-MP-Kamera die fotorealistische Oberfläche liefert. Kommerzielle Lösungen wie *Zillow SkyTour* (Drohnenvideo zu 3D-Gebäude), native 3DGS-Unterstützung in *Chaos V-Ray 7* sowie Smartphone-Apps (*Luma AI*, *Splat Studio*) machen diesen Weg für KMU rasch zugänglich.
2. **Generative 3D-Asset-Modelle (z. B. Microsoft TRELLIS.2):** Parallel ermöglichen moderne Open-Source-3D-Generatoren wie das Ende 2025/2026 stark weiterentwickelte **TRELLIS.2** (4-Mrd.-Parameter-Modell auf *O-Voxel*-Basis) die Erzeugung vollwertiger 3D-Objekte aus einzelnen Fotos oder Textbeschreibungen binnen Sekunden bis einer Minute — inklusive realistischer Oberflächenmaterialien (*PBR*: Metall, Rauheit und sogar **Transparenz/Glas**, genau jener Schwachstelle, an der reines LiDAR physikalisch scheiterte!).
3. **Verbessertes 3D-Raumverständnis neuer KI-Modelle:** Jüngste multimodale KI-Generationen (wie *GPT-6.3 Astra* und vergleichbare Spatial-AI-Systeme) verstehen dreidimensionale Raumbeziehungen, Objektanordnungen und Perspektiven spürbar präziser — ein unmittelbarer Beschleuniger für interaktive VR-Assistenten und automatisierte Szenenaufbereitung.

![Prinzip-Vergleich: Vier Wege von der realen Umgebung ins VR-Erlebnis — Aufwand, Qualität, Bewegungsfreiheit und KMU-Reife (Stand Ende 2026)](assets/charts/lidar_vs_3dgs_vs_360.svg){#fig-lidar-vergleich fig-alt="Vergleichende Prinzip-Skizze der vier 3D-Erfassungsmethoden: Smartphone-LiDAR, 360°-Fotografie, LiDAR + 3DGS und Generative 3D-KI wie TRELLIS.2"}

---

## Methodenreflexion: Consumer-EEG zur Stressmessung (Muse S — Negativbefund)

Im Zuge der Versuchsplanung wurde geprüft, ob sich Stress und kognitive Belastung während VR-Verhandlungen objektiv über ein günstiges Consumer-EEG-Stirnband (**Muse S**, InteraXon) messen lassen. Nach systematischer Prüfung wurde dieser Ansatz **begründet verworfen**:

1. **Konzeptionelle Fehlanpassung:** Das Muse S ist auf Ruhe- und Meditationszustände kalibriert, nicht auf aktive, kognitiv komplexe Interaktionsaufgaben.
2. **Kanalzahl und Bewegungsartefakte:** Mit nur 4 Elektroden (Fp1, Fp2, TP9, TP10) statt der in der Stressforschung üblichen 32–64 Kanäle überlagern Kopfbewegungen und Muskelaktivität (EMG) im VR-Meeting das schwache EEG-Signal massiv.
3. **Fehlende synchrone VR-Anbindung:** Eine zeitsynchrone Kopplung von EEG-Daten und VR-Verhandlungsereignissen hätte erhebliche Middleware-Entwicklung bei unzureichender Signalqualität erfordert.

**Ausblick für KMU und Folgeforschung:** Für betriebliche VR-Evaluationen ist Consumer-EEG ungeeignet. Realistischere physiologische Alternativen sind **Herzratenvariabilität (HRV)** per Brustgurt sowie — künftig besonders vielversprechend — in Enterprise-Headsets **integriertes Eye-Tracking** (Pupillendurchmesser als Belastungsindikator ohne Zusatzhardware, z. B. Varjo XR-4), sofern datenschutz- und mitbestimmungsrechtliche Vorgaben (Kap. 8 & 10) gewahrt bleiben.

---

## Übertragene Praxisfallstudien aus Vorläuferprojekten (anonymisiert)

Ergänzend zu den Kernexperimenten dieses Projekts fließen zwei übertragbare Praxiserfahrungen aus vorangegangenen Transferprojekten am Standort Flensburg ein (Partnernamen vorbehaltlich abschließender Freigabe anonymisiert):

### Fallstudie A: 360°-Fotografie als niedrigschwellige Objekt- und Bootsinspektion

Als pragmatischer Gegenentwurf zum fehleranfälligen LiDAR-Scanning (H1) wurde gemeinsam mit einem **regionalen Sportbootgutachter aus Schleswig-Holstein** erprobt, wie sich ein Motorboot mittels sphärischer 360°-Fotografie (*Insta360*-Kamera) für VR-gestützte Ferninspektionen aufbereiten lässt.

- **Umsetzung in Unity:** Equirektangulare 360°-Aufnahmen verschiedener Positionen (u. a. Cockpit, Vorschiff, Maschinenraum) wurden als **Skybox** eingebunden. Über **Points of Interest (POI)** lassen sich Befunde, technische Details und Zustandsbewertungen direkt im Sichtfeld verankern; eine **Controller-Navigation nach dem Street-View-Prinzip** erlaubt das schrittweise Begehen der Aufnahmepositionen.
- **Erkenntnis für KMU:** Wo es um die visuelle Dokumentation eines realen Ist-Zustands geht (Schadensgutachten, Immobilien, Anlagenbegehungen, Onboarding), bietet 360°-Fotografie mit minimaler Hardware und ohne 3D-Modellierungs-Know-how einen sofort produktiv nutzbaren Einstieg. Die Grenze liegt dort, wo freie 3D-Bewegung um Objekte herum oder millimetergenaue Geometrieprüfung erforderlich ist.

### Fallstudie B: Virtuelles Messeszenario und Gestenperzeptionstest

In einem weiteren Transferprojekt mit **regionalen Industrie-, Marketing- und Medienpartnern aus dem Raum Flensburg** wurde eine Unity-basierte virtuelle Messehalle aufgebaut, in der Unternehmen Produkte anhand vorhandener 3D-Modelle an virtuellen Messeständen präsentierten.

Ein strukturiertes Begleitexperiment innerhalb der Messehalle untersuchte eine für VR-Messen und Meetings zentrale Praxisfrage: **Können Teilnehmende Gesten korrekt erkennen, wenn Consumer-VR-Avatare nur Kopf und zwei Hände darstellen (ohne Arme und Torso)?**

- **Versuchsprotokoll:** Fünf Personen in farbkodierten Minimal-Avataren führten in zwei Runden strukturierte Gestenbeschreibungen mit Bestätigungsschleife durch — systematisch variiert nach kurzer (~2,5 m) und größerer Distanz (~6,5 m) sowie mit Rollenwechsel zwischen Moderator und Beschreibendem.
- **Empirisches Ergebnis (N = 12 Auswertungsdurchläufe, 45 Gesten):** Alle 45 gezeigten Gesten wurden korrekt erkannt (**0 % Fehlerquote**).
- **Erkenntnis für KMU:** Selbst minimalistische Avatare (Kopf + Hände) transportieren räumliche Zeige- und Haltungsgesten über mehrere Meter hinweg überraschend zuverlässig. Für einfache Produkt- und Messepräsentationen ist daher kein teures Full-Body-Tracking erforderlich; entscheidend bleiben jedoch saubere 3D-Produktmodelle auf Ausstellerseite.

---

## Abschlussstudie (Workshop II, Ende 2026): Lokaler KI-Voice-Avatar als Verhandlungspartner

Aufbauend auf den Befunden aus Workshop I (November–Dezember 2025) wird die Unity-Verhandlungsplattform im abschließenden Experiment (**Durchführung Ende 2026**) um eine zentrale Innovation erweitert: **Die Rolle des Prinzipals (CEO) wird durch einen lokal betriebenen, multimodalen KI-Sprachagenten übernommen.** Damit adressiert das Projekt gezielt zwei KMU-relevante Zukunftsfragen: (1) Wie verändern KI-Avatare soziale Präsenz, Vertrauen und Verhandlungsstrategien im Vergleich zu menschlichen Gesprächspartnern? (2) Lässt sich ein reaktionsschneller Sprach-Avatar **vollständig lokal und DSGVO-konform** (ohne US-Cloud-APIs) betreiben?

*Zeitliche Einordnung:* Das hier dokumentierte Setup nutzt bewusste lokale Open-Weights-Modelle (Apple MLX) zur Sicherung voller Datenhoheit. Gleichzeitig versprechen neueste Frontier-KI-Modelle Ende 2026 (wie etwa *GPT-6.3 Astra* mit deutlich verbessertem 3D-Raum- und Kontextverständnis), dass KI-Avatare künftig nicht nur Sprache und strukturierte JSON-Werte verarbeiten, sondern virtuelle 3D-Räume, Gesten und Blickrichtungen der Teilnehmenden unmittelbar mitverstehen können. Workshop II liefert damit die empirische Basis genau an diesem technologischen Übergang.

### Technische Architektur: Episodischer Multi-User-VR-Voice-Agent

Um Datenschutz, geringe Latenz und stabile Mehrrunden-Verhandlungen mit zwei gleichzeitig anwesenden menschlichen Agenten zu gewährleisten, wurde ein vollständig lokaler Inferenz-Stack auf Apple Silicon (**Mac Studio M3 Ultra, 512 GB Unified Memory**) konzipiert:

![Systemarchitektur des lokalen KI-Voice-Agents für Workshop II: Unity-Client, FastAPI/Silero-VAD-Middleware, Mistral-Voxtral-24B und episodische Zustandssicherung via Llama-3-70B](assets/charts/ki_avatar_architecture.svg){#fig-ki-architektur fig-alt="Architekturdiagramm des lokalen Multi-User-VR-Voice-Agents mit Unity, FastAPI, Silero VAD, Voxtral-24B und Llama-3-70B"}

Die Architektur löst vier technische Kernherausforderungen produktiver KI-VR-Meetings:

1. **Multimodale Echtzeitverarbeitung (Audio + JSON):** Ein lokal laufendes End-to-End-Voice-Modell (`Mistral-Voxtral-24B-Instruct`, MLX-quantisiert) verarbeitet gesprochene Sprache der Teilnehmenden und strukturierte Spiel-/Maschinenzustände (JSON aus Unity) im selben Kontextfenster.
2. **Multi-Speaker-Trennung über Hardware-Kanäle:** Die Mikrofone von Agent A und Agent B werden getrennt gestreamt; `Silero VAD` (< 2 ms Latenz) in einer `FastAPI`-Middleware erkennt aktive Sprecher, unterdrückt Übersprechen und markiert Sprecherwechsel sauber.
3. **Aktive Unterbrechung (Preemption):** Meldet Unity ein kritisches Zustandsereignis (z. B. Gebotsabgabe oder Rundenende), bricht die Middleware laufende Audio-Generierung sofort ab (`StopGeneration`), damit der KI-Avatar verzögerungsfrei reagiert.
4. **Überlappendes episodisches Gedächtnis (Rolling 5-Minute Reset):** Um Latenzspitzen und Kontext-Aufblähung über 4–5 Verhandlungsrunden zu vermeiden, fasst ein parallel im Arbeitsspeicher gehaltenes Textmodell (`Meta-Llama-3-70B-Instruct`) ab Minute 4 den bisherigen Verlauf im Hintergrund zusammen und initialisiert den KV-Cache der Folgerunde nahtlos mit dem kompakten `STATE_INJECT`.

### Erweitertes Evaluationsdesign (Workshop II)

Gegenüber Workshop I werden zwei zentrale methodische Erweiterungen umgesetzt:

- **Direkter Vergleich Mensch-Prinzipal vs. KI-Prinzipal:** Überprüfung ausgewählter Hypothesen (H1–H18, insbesondere Vertrauen, Cheap Talk, soziale Präsenz und wahrgenommene Fairness) in Mensch–Mensch–KI-Konstellationen.
- **Vollständige UTAUT-Integration:** Da Zeitbudget und Ablauf nach Workshop I stabil erprobt sind, wird der Erhebungsrahmen um zentrale UTAUT-Konstrukte (Performance Expectancy, Effort Expectancy, Nutzungsintention) ergänzt.

::: {.callout-note title="Ergebnis-Slot Workshop II (in Auswertung)"}
**Status:** Die Durchführung und Datenaufbereitung des abschließenden KI-Avatar-Workshops befinden sich aktuell im Abschluss. Die quantitativen und qualitativen Auswertungen (Vergleich UEQ-S, FMS, UTAUT-Skalen, Verhaltensbeobachtung und Interview-Kategorien zwischen Workshop I und Workshop II) werden unmittelbar nach Finalisierung an dieser Stelle ergänzt und in der Online-Ausgabe unter [www.tillalbert.de/vr-handbuch/](https://www.tillalbert.de/vr-handbuch/) sowie in Version 1.0 des PDFs veröffentlicht.
:::

---

## Einordnung anhand externer Vergleichsstudien

| Studie / Projekt | Fokus & Stichprobe | Relevanz für unsere Empirie |
|---|---|---|
| **API-KMU (Teichmann et al., 2023)** [@teichmann2023vr] | BMBF-Feldstudie zur Gestaltung und Evaluation von VR-Weiterbildungsräumen in zwei deutschen KMU | Bestätigt praxisnah: Didaktische Einbettung, UI-Klarheit und organisatorische Unterstützung sind entscheidender als maximale Grafikpracht. |
| **Greenwald, Corning & Maes (2017)** [@greenwald2017multi] | Multi-User-VR-Kollaborationsframework (MIT Media Lab, CSCL 2017) | Belegt den Wert von räumlichem Audio, geteilten Objekten und spontaner Avatar-Gestik — deckt sich unmittelbar mit unseren CIPD-Befunden. |
| **Moser et al. (2020)** [@moser2020vr] | Experiment zu Gruppenentscheidungen in VR vs. Video vs. F2F (n = 174) | Bestätigt unsere Beobachtung, dass fehlende Avatar-Mimik die soziale Präsenz begrenzt, ohne die sachliche Entscheidungsqualität zu zerstören. |
| **Keshavarz & Hecht (2011) / Schrepp et al. (2017)** [@keshavarz2011fms; @schrepp2017ueqs] | Validierungsstudien zu FMS (0–20) und UEQ-S (8 Items) | Methodische Grundlage unserer kurzen, hochakzeptierten Erhebungsbatterie im Feldexperiment. |
