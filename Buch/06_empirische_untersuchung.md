---
title: "Empirische Untersuchung"
---

Dieses Kapitel dokumentiert die eigenen empirischen Untersuchungen und Praxistests, die im Rahmen des Projekts an der Hochschule Flensburg durchgeführt bzw. aus eng verwandten Vorläuferprojekten übertragen wurden. Im Zentrum stehen zwei aufeinander aufbauende VR-Verhandlungsstudien — **Workshop I (2025, menschlicher Prinzipal, n = 15)** und **Workshop II (2026, KI-gesteuerter Prinzipal via OpenAI Realtime, n = 11)** — ergänzt um ehrliche **Negativbefunde** (Smartphone-LiDAR, Consumer-EEG) und **praxisnahe Alternativen** (360°-Fotografie, 3D Gaussian Splatting, virtueller Messestand). Allen Tests liegt ein gemeinsames Praxisprinzip zugrunde: Wir haben gezielt **bezahlbare, im Mittelstand verbreitete oder in Belegschaften bereits bekannte Consumer- und Prosumer-Hardware** (iPhone 15 Pro, Meta Quest 2/3/Pro, Pico, Insta360, Muse S sowie einen lokalen Mac Studio) eingesetzt, um auszuloten, **wie weit sich VR- und KI-Prozesse lokal im eigenen Betrieb ausführen lassen** — und so sensible Unternehmensdaten wirksamer schützen als bei leistungsfähigeren, aber datenschutzsensiblen kommerziellen Cloud-Anbietern.

::: {.callout-important title="Zeitstempel beachten: Warum der Zeitpunkt jedes Experiments entscheidend ist"}
Im Feld von VR und KI verändern sich die technischen Möglichkeiten derzeit im Halbjahresrhythmus. Deshalb sind alle hier dokumentierten Befunde strikt mit ihrem **Erhebungszeitpunkt** verortet (@fig-projekt-zeitstrahl). Insbesondere Fortschritte bei **3D-Raumverständnis neuer Frontier-KI-Modelle** (wie jüngste multimodale Generationen à la *GPT-6.3 Astra*) sowie bei **generativen 3D-Modellen** (wie dem großen Upgrade *Microsoft TRELLIS.2*) relativieren ältere Hürden der 3D-Inhaltserstellung aus 2024/2025 erheblich — während menschliche und rechtliche Befunde (Motion Sickness, Benutzerführung, Datenschutz) zeitlos relevant bleiben.
:::

![Chronologischer Projekt- und Technologiereife-Zeitstrahl (2024–2026+): Einordnung aller eigenen Experimente vor dem Hintergrund der rasanten KI- und 3D-Entwicklung](assets/charts/projekt_zeitstrahl.svg){#fig-projekt-zeitstrahl fig-alt="Chronologischer Zeitstrahl der Projekte und Experimente von 2024 bis Ende 2026 im Vergleich zur KI- und 3D-Technologiereife"}

---

## Hauptstudie (Workshop I): VR-Verhandlung im Principal-Agent-Setting

### Studiendesign, Stichprobe und Durchführung

Im Zeitraum vom **13. November bis 2. Dezember 2025** wurden fünf experimentelle Workshop-Durchgänge mit insgesamt **n = 15 Teilnehmenden** (5 Gruppen à 3 Personen) durchgeführt. Die Teilnehmenden übernahmen in einer selbst entwickelten Unity-VR-Multiplayer-Umgebung (Hardware: zwei Meta Quest Pro und eine Meta Quest 3; ergänzende Geräte- und Kompatibilitätstests liefen im Projekt auch auf verbreiteten Einstiegs-Headsets wie Meta Quest 2 und Pico) die Rollen eines Prinzipals (CEO) sowie zweier konkurrierender Agenten (Abteilungsleitungen) eines mittelständischen Technologieunternehmens. Bewusst wurde auf erschwingliche, in Belegschaften zunehmend bekannte Consumer-/Prosumer-Headsets und eine eigenständig kontrollierbare Unity-Anwendung mit lokalem Master-Client gesetzt — statt auf proprietäre Meeting-Clouds —, um die Grenze eines bezahlbaren, datensparsamen KMU-Setups realistisch auszuloten.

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

Im Rahmen des Projekts wurde geprüft, ob sich handelsübliche Consumer-Smartphones mit integriertem LiDAR-Sensor für einen niedrigschwelligen KMU-Workflow (*Scan → 3D-Mesh → VR*) eignen. Getestet wurden zwei Szenarien: (1) **virtuelle Produktvorstellung** kleiner Alltagsgegenstände (Tasse, Trinkglas, Kugelschreiber, Gitter-Stiftehalter, Telefonhörer) und (2) **virtuelle Gebäudetour** (Büroräume von 5–20 m²). Als Hardware dienten zwei **iPhone 15 Pro** mit der App *3D Scanner App* — bewusst gewählt, weil iPhones im Mittelstand weit verbreitet und vertraut sind und sich damit prüfen ließ, ob sich 3D-Raum- und Produktscans **vollständig lokal auf dem eigenen Gerät** erstellen lassen, ohne sensible Betriebs- oder Kundenbilder an externe Cloud-Scan-Dienste zu übertragen.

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

Im Zuge der Versuchsplanung wurde geprüft, ob sich Stress und kognitive Belastung während VR-Verhandlungen objektiv über ein erschwingliches, lokal per Bluetooth auslesbares Consumer-EEG-Stirnband (**Muse S**, InteraXon) messen lassen — bewusst als niedrigschwellige, für KMU bezahlbare Alternative zu teurer Labor-Sensorik oder cloudgebundener Biometrie. Nach systematischer Prüfung wurde dieser Ansatz **begründet verworfen**:

1. **Konzeptionelle Fehlanpassung:** Das Muse S ist auf Ruhe- und Meditationszustände kalibriert, nicht auf aktive, kognitiv komplexe Interaktionsaufgaben.
2. **Kanalzahl und Bewegungsartefakte:** Mit nur 4 Elektroden (Fp1, Fp2, TP9, TP10) statt der in der Stressforschung üblichen 32–64 Kanäle überlagern Kopfbewegungen und Muskelaktivität (EMG) im VR-Meeting das schwache EEG-Signal massiv.
3. **Fehlende synchrone VR-Anbindung:** Eine zeitsynchrone Kopplung von EEG-Daten und VR-Verhandlungsereignissen hätte erhebliche Middleware-Entwicklung bei unzureichender Signalqualität erfordert.

**Ausblick für KMU und Folgeforschung:** Für betriebliche VR-Evaluationen ist Consumer-EEG ungeeignet. Realistischere physiologische Alternativen sind **Herzratenvariabilität (HRV)** per Brustgurt sowie — künftig besonders vielversprechend — in Enterprise-Headsets **integriertes Eye-Tracking** (Pupillendurchmesser als Belastungsindikator ohne Zusatzhardware, z. B. Varjo XR-4), sofern datenschutz- und mitbestimmungsrechtliche Vorgaben (Kap. 8 & 10) gewahrt bleiben.

---

## Übertragene Praxisfallstudien aus Vorläuferprojekten (anonymisiert)

Ergänzend zu den Kernexperimenten dieses Projekts fließen zwei übertragbare Praxiserfahrungen aus vorangegangenen Transferprojekten am Standort Flensburg ein (Partnernamen vorbehaltlich abschließender Freigabe anonymisiert):

### Fallstudie A: 360°-Fotografie als niedrigschwellige Objekt- und Bootsinspektion

Als pragmatischer Gegenentwurf zum fehleranfälligen LiDAR-Scanning (H1) wurde gemeinsam mit einem **regionalen Sportbootgutachter aus Schleswig-Holstein** erprobt, wie sich ein Motorboot mittels einer erschwinglichen Consumer-360°-Kamera (*Insta360*) für VR-gestützte Ferninspektionen aufbereiten lässt — mit **vollständig lokaler Weiterverarbeitung in Unity** auf gängigen Standalone-Headsets (z. B. Quest oder Pico), sodass sensible Schadens- und Kundenaufnahmen das eigene Unternehmen nicht verlassen müssen.

- **Umsetzung in Unity:** Equirektangulare 360°-Aufnahmen verschiedener Positionen (u. a. Cockpit, Vorschiff, Maschinenraum) wurden als **Skybox** eingebunden. Über **Points of Interest (POI)** lassen sich Befunde, technische Details und Zustandsbewertungen direkt im Sichtfeld verankern; eine **Controller-Navigation nach dem Street-View-Prinzip** erlaubt das schrittweise Begehen der Aufnahmepositionen.
- **Erkenntnis für KMU:** Wo es um die visuelle Dokumentation eines realen Ist-Zustands geht (Schadensgutachten, Immobilien, Anlagenbegehungen, Onboarding), bietet 360°-Fotografie mit minimaler Hardware und ohne 3D-Modellierungs-Know-how einen sofort produktiv nutzbaren Einstieg. Die Grenze liegt dort, wo freie 3D-Bewegung um Objekte herum oder millimetergenaue Geometrieprüfung erforderlich ist.

### Fallstudie B: Virtuelles Messeszenario und Gestenperzeptionstest

In einem weiteren Transferprojekt mit **regionalen Industrie-, Marketing- und Medienpartnern aus dem Raum Flensburg** wurde eine Unity-basierte virtuelle Messehalle aufgebaut, in der Unternehmen Produkte anhand vorhandener 3D-Modelle an virtuellen Messeständen präsentierten — umgesetzt auf erschwinglicher, weit verbreiteter Consumer-VR-Hardware (Quest/Pico) und mit **lokal kontrollierbarer Szenenhaltung** statt Bindung an eine kommerzielle Messe-Cloud.

Ein strukturiertes Begleitexperiment innerhalb der Messehalle untersuchte eine für VR-Messen und Meetings zentrale Praxisfrage: **Können Teilnehmende Gesten korrekt erkennen, wenn Consumer-VR-Avatare nur Kopf und zwei Hände darstellen (ohne Arme und Torso)?**

- **Versuchsprotokoll:** Fünf Personen in farbkodierten Minimal-Avataren führten in zwei Runden strukturierte Gestenbeschreibungen mit Bestätigungsschleife durch — systematisch variiert nach kurzer (~2,5 m) und größerer Distanz (~6,5 m) sowie mit Rollenwechsel zwischen Moderator und Beschreibendem.
- **Empirisches Ergebnis (N = 12 Auswertungsdurchläufe, 45 Gesten):** Alle 45 gezeigten Gesten wurden korrekt erkannt (**0 % Fehlerquote**).
- **Erkenntnis für KMU:** Selbst minimalistische Avatare (Kopf + Hände) transportieren räumliche Zeige- und Haltungsgesten über mehrere Meter hinweg überraschend zuverlässig. Für einfache Produkt- und Messepräsentationen ist daher kein teures Full-Body-Tracking erforderlich; entscheidend bleiben jedoch saubere 3D-Produktmodelle auf Ausstellerseite.

---

## Abschlussstudie (Workshop II, 2026): KI-gesteuerter Prinzipal als Verhandlungspartner

### Studiendesign, Stichprobe und Forschungsfragen

Die **Workshop-Serie 2026** knüpft direkt an das Principal-Agent-Verhandlungsszenario aus 2025 an, nimmt jedoch eine gezielte technologische Veränderung vor: **Die Rolle des Prinzipals (CEO) wurde nicht mehr von einer menschlichen Person übernommen, sondern von einem Sprachmodell mit Echtzeit-Sprachschnittstelle (OpenAI Realtime API).** Die KI war als Avatar am Kopf des virtuellen Verhandlungstisches repräsentiert und verhandelte live per Sprache mit den Teilnehmenden. Entsprechend saßen pro Durchgang zwei statt drei Menschen im Raum, die beide die Rolle der konkurrierenden Agenten übernahmen.

::: {.callout-note title="Warum wir VR und KI kombiniert haben (Erweiterung gegenüber dem Projektantrag)"}
Die Verknüpfung von Virtual Reality und generativer KI war im ursprünglichen Förderantrag (2023) noch nicht vorgesehen. Angesichts des rasanten Fortschritts von Echtzeit-Sprachmodellen und KI-Agenten ab 2024/25 erschien uns diese Erweiterung jedoch unverzichtbar: Gerade im Mittelstand scheitern interaktive VR-Trainings-, Beratungs- oder Verhandlungsszenarien im Alltag oft daran, dass für jede Übungs- oder Kundensitzung zusätzliches Fachpersonal als menschliches Gegenüber gebunden wird. Ein KI-gesteuerter Avatar macht räumliche VR-Szenarien erstmals flexibel, jederzeit verfügbar und wirtschaftlich skalierbar — weshalb eine empirische Prüfung seiner Wirkung auf Verhandlungsverhalten, Präsenz und Akzeptanz zwingend in dieses Handbuch gehört.
:::

Zusätzlich zur Leitfrage nach dem KMU-Nutzen von VR-Meetings standen zwei KI-spezifische Teilfragen im Fokus:

1. **Verändert ein KI-Avatar das Verhandlungsverhalten der menschlichen Teilnehmenden?**
2. **Wird der KI-Avatar als (gleichwertiger) Verhandlungspartner wahrgenommen?**

- **Stichprobe (n = 11):** Es fanden **sechs Workshops** mit Studierenden der Studiengänge *Wirtschaftsinformatik* und *Medieninformatik* statt (2025: BWL-Erstsemester). Da für Workshop 5 nur eine teilnehmende Person erschien, übernahm ein Mitglied der Versuchsleitung die zweite Agentenrolle; dessen Fragebogen- und Interviewdaten (Datensatz `E2`) wurden methodisch sauber ausgeschlossen, sodass **n = 11 auswertbare Teilnehmende** verblieben.
- **Erhebung & Vergleichbarkeit:** Zur Sicherung der Vergleichbarkeit wurden sämtliche Erhebungsinstrumente (ATI-Kurzskala, FMS Pre/Post, UEQ-S, Verhaltensbeobachtung sowie derselbe vierteilige Interviewleitfaden) und das Kategoriensystem nach @mayring2022 **unverändert aus 2025 übernommen** und deduktiv angewendet. Die Interviews wurden 2026 als Paarinterviews geführt und erstmals personenbezogen protokolliert.

---

### Quantitative Ergebnisse im Jahrgangsvergleich (2026 vs. 2025)

Aufgrund der explorativen Stichprobengröße werden alle Kennwerte bewusst deskriptiv (ohne Inferenzstatistik) berichtet. Die UEQ-S-Skala wird sowohl auf der Rohskala (1–7, konsistent mit Workshop I) als auch auf der standardisierten Transformationsskala (−3 bis +3; Werte > +0,8 gelten nach @schrepp2017ueqs als positiv) ausgewiesen:

| Kennwert | Workshop II · 2026 (KI-Prinzipal, n = 11) | Workshop I · 2025 (Mensch-Prinzipal, n = 15) | Veränderung / Einordnung |
|---|---:|---:|---|
| **Technikaffinität (ATI-S, Personenmittelwert, 1–6)** | **5,03** (SD 0,75) | 3,62 (SD 1,36) | **+1,41** (deutlich technikaffiner & homogener) |
| **UEQ-S Pragmatische Qualität** *(Roh 1–7 / transf. −3 bis +3)* | **5,02** / **+1,02** (SD 0,84) | 5,53 / +1,53 (SD 0,94) | **−0,51** — *Usability-Paradoxon* trotz hoher ATI-S |
| — davon größter Abfall: *behindernd ↔ unterstützend* | **4,64** (SD 1,12) | 5,67 (SD 0,90) | **−1,03** (filigrane UI, KI-Verwechslung, Tracking) |
| **UEQ-S Hedonische Qualität** *(Roh 1–7 / transf. −3 bis +3)* | **6,27** / **+2,27** (SD 0,43) | 6,18 / +2,18 (SD 0,64) | **+0,09** (in beiden Jahren sehr hoch & homogen) |
| **Motion Sickness (FMS Post, 0–20): M / Median** | **3,18 / 2,0** | 3,00 / 0,0 ¹ | 2026: 5/11 Anstieg Pre→Post; 5/11 bereits Pre > 0 |
| **Personen mit starker Belastung (FMS ≥ 10 nach VR)** | **2 von 11** *(Werte: 10 & 12)* | 1 von 11 ¹ *(Wert: 20)* | Proaktive Check-ins & 2D-Fallback bleiben Pflicht |

*¹ 2025 nur Teilnehmende mit vollständigen Pre-Post-Paaren (n = 11); über alle 14 gültigen Post-Werte 2025 lagen 5 von 14 (36 %) über FMS = 0.*

![Jahrgangsvergleich Workshop I (2025, Mensch-Prinzipal, n = 15) vs. Workshop II (2026, KI-Prinzipal, n = 11): UEQ-S-Detailprofil und Kernkennwerte](assets/charts/workshop_vergleich_2025_2026.svg){#fig-workshop-vergleich fig-alt="Zweiteiliges Balkendiagramm zum Vergleich von UEQ-S, Technikaffinität ATI-S und Motion Sickness FMS zwischen Workshop I 2025 und Workshop II 2026"}

**Schlüsselbefund — das „Usability-Paradoxon“:** Obwohl die Informatik-Studierenden 2026 deutlich technikaffiner waren als die BWL-Erstsemester 2025 (ATI-S 5,03 vs. 3,62), bewerteten sie die **pragmatische Qualität (Bedienbarkeit)** um einen halben Skalenpunkt schlechter (+1,02 vs. +1,53) — am deutlichsten beim Item *behindernd ↔ unterstützend* (4,64 vs. 5,67). Hohe Technikaffinität kompensiert folglich **keine** Unzulänglichkeiten in Benutzeroberfläche, Controller-Tracking oder KI-Gesprächssteuerung. Gleichzeitig erreichten erneut zwei von elf Personen hohe Motion-Sickness-Werte (FMS = 10 bzw. 12; 5 von 11 zeigten einen Anstieg von Pre zu Post, wenngleich 5 Personen bereits leichte Ausgangswerte > 0 mitbrachten).

---

### Verhaltensbeobachtung & beobachtete KI-Strategien (6 Workshops)

Die standardisierte Verhaltensbeobachtung auf Gruppenebene dokumentiert lebhafte nonverbale Kommunikation und — erstmals 2026 — **explizit auf die KI zugeschnittene Verhandlungsstrategien**:

| Beobachtete Kategorie | WS 1 | WS 2 | WS 3 | WS 4 | WS 5 ¹ | WS 6 | Summe |
|---|---:|---:|---:|---:|---:|---:|---:|
| Deiktische Gesten (Zeigen) | 11 | 6 | 5 | 7 | 2 | 0 | **31** |
| Soziale Zuwendung (Kopf/Körper) | 9 | 3 | 7 | 5 | 2 | 1 | **27** |
| Annäherung an Avatar / Tisch | 2 | 1 | 0 | 3 | 1 | 0 | **7** |
| Emotionale Gesten | 5 | 2 | 3 | 4 | 5 | 1 | **20** |
| Controller-Probleme | 0 | 0 | 0 ² | 3 | 2 | 0 | **5** |
| Fragen an Versuchsleitung | 2 | 2 | 3 | 1 | 2 | 4 | **14** |
| HMD-Probleme (VR-Brille) | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

*¹ WS 5 unter Beteiligung eines Mitglieds der Versuchsleitung (eingeschränkt interpretierbar). ² In WS 3 wurden zu Beginn die linken Controller vertauscht und anschließend ohne sie weitergespielt.*

Die **Qualitative Triangulation der Beobachtungsprotokolle** fördert drei hochrelevante Muster für den Praxiseinsatz von KI-Avataren zutage:

1. **Strategische Anpassung an die KI (Teilfrage 1):** In zwei Workshops richteten die Teilnehmenden ihre Verhandlungstaktik gezielt an Eigenheiten der KI aus — in Workshop 1 ließen sie die KI *„nicht wirklich zu Wort kommen, damit keine Entscheidung gefällt wird“*, und in Workshop 4 gingen sie dazu über, *„nicht zu versuchen, die KI zu überzeugen, sondern nur zu geben, was sie will“*. Vergleichbare Strategien traten 2025 gegenüber menschlichen Prinzipalen nicht auf.
2. **Ernsthaftes Engagement trotz Spielcharakter (Teilfrage 2):** Obwohl die Befragten das Szenario im Nachhinein als „eher spielerisch“ einstuften, zeigten die Protokolle hitzige Wortgefechte (Spontanäußerung an die KI in WS 1: *„Dann kündige mich doch, wenn dir mein Vorschlag nicht gefällt“*), Flow in WS 4 und deutlichen Frust über die „Sturheit“ der KI in WS 5. Die KI wurde als ernstzunehmendes Gegenüber adressiert — aber eher als **System mit erkennbaren Regeln** behandelt denn als sozial gleichwertiger Partner.
3. **Szenarioverständnis entscheidet über Flow oder Rückzug:** Workshop 1 wies die höchste Gesten- und Interaktionsdichte auf; in Workshop 6 dagegen gingen Verwirrung und die meisten Rückfragen an die Leitung (4) mit fast vollständigem Verstummen und fehlendem Flow einher. **Hardware-Probleme an den VR-Brillen selbst traten kein einziges Mal auf (0 HMD-Probleme).**

---

### Qualitative Inhaltsanalyse im Vergleich (131 vs. 102 Aussagen)

Aus den Kurzinterviews der Serie 2026 wurden **131 sinntragende Aussagen** deduktiv in das sechsstufige Kategoriensystem aus 2025 kodiert (sieben reine Skalenangaben zur kognitiven Belastung blieben gemäß Kodierregeln unkodiert):

| Kategorie | 2026 (n / %) | 2025 (n / %) | Zentrale Befunde & Verschiebungen 2026 |
|---|---:|---:|---|
| **Soziale Präsenz (B)** | **35** (26,7 %) | 20 (19,6 %) | Gemeinsamer Raum einstimmig bejaht (8/8); Körpersprache gespalten (5 ja / 5 nein, fehlende Mimik); **Vertrauen kritisch** (4 pro / 5 contra, teils „zu stark gamifiziert“) |
| **Immersion (A)** | **34** (26,0 %) | 29 (28,4 %) | Spaß 11/11 bejaht; Stress deutlich niedriger (7/11 kein/geringer Stress); aber auch Überforderung durch Neuheit (*„Zu viel war zu neu“*) |
| **Praxispotenzial (D)** | **29** (22,1 %) | 17 (16,7 %) | **Neu 2026 explizit als No-Gos genannt:** **Datensicherheit**, **Gerätehygiene** (kranke Kollegen) und **Arzt-/Personalgespräche**; Chancen in Remote-Assistenz, internationalen/taktischen Meetings & gamifiziertem Lernen |
| **Technische Umsetzung (E)** | **21** (16,0 %) | 19 (18,6 %) | Erneut fehlende **Notizfunktion** & Wunsch nach realistischeren Avataren; neu: **Internet/Latenz** und **KI-Sprecherverwechslung** → Vorschlag einer **Rederechtvergabe** |
| **Diskussionsszenario (F)** | **7** (5,3 %) | 9 (8,8 %) | Lerneffekt über die Runden; *„schwer, die KI zu überzeugen“*; Verwirrung in WS 6 bremste Interaktion |
| **Vergleich Online-Meeting (C)** | **5** (3,8 %) | 8 (7,8 %) | *„In Zoom ist man weit weg, in VR sitzt man zusammen“* — aber **„persönlicher, jedoch weniger professionell“** wegen der Avatare |
| **Summe** | **131** (100 %) | **102** (100 %) | **Kernkonsens bestätigt: Funktionale Ergänzung, kein universeller Ersatz** |

![Qualitative Inhaltsanalyse im Jahresvergleich: Verteilung der 102 (2025) vs. 131 (2026) kodierten Aussagen nach Mayring-Kategorien und Kernaussagen 2026](assets/charts/qualitative_vergleich_2025_2026.svg){#fig-qual-vergleich fig-alt="Gruppiertes horizontales Balkendiagramm zum Vergleich der sechs qualitativen Interviewkategorien zwischen Workshop I 2025 und Workshop II 2026"}

::: {.callout-tip title="Praxistreffer: Teilnehmende bestätigen zentrale KMU-No-Gos eigenständig"}
Bemerkenswert für mittelständische Entscheider: Während Risiken wie sensible Personalgespräche, **Datensicherheit** und **Gerätehygiene bei gemeinsam genutzten Headsets** in Workshop I (2025) noch aus dem Fachkontext abgeleitet werden mussten, benannten die Befragten 2026 genau diese drei Punkte **spontan und eigenständig als No-Go-Kriterien**. Und die wiederkehrende Kritik beider Jahrgänge an **fehlender Notizfunktion** und **zu spielerischen Avataren** markiert exakt die Schwelle zwischen „Ausprobieren“ und produktivem Büroalltag.
:::

---

### Technische Architektur & Datenschutz: Cloud-Realtime vs. On-Premise

**Warum in Workshop II bewusst eine Cloud-Lösung genutzt wurde — und warum zeitnah lokale Alternativen folgen:** Obwohl unser Projekt leitmotivisch darauf ausgerichtet war, möglichst viele Verarbeitungsschritte auf erschwinglicher, lokaler Hardware (im KI-Bereich u. a. einem leistungsfähigen **Mac Studio** mit großem Unified Memory) abzubilden, kam für die reale Feldstudie von Workshop II (2026) mit fiktiven Szenariodaten bewusst die **OpenAI Realtime API** (Pfad A in @fig-ki-architektur) zum Einsatz. Der Grund ist rein technischer Natur: Eine natürlich klingende, unterbrechbare Echtzeit-Sprachverhandlung mit zwei menschlichen Gesprächspartnern gleichzeitig war zum Erhebungszeitpunkt mit lokalen Open-Source-Modellen noch deutlich schwieriger und störanfälliger umzusetzen als über kommerzielle Cloud-Echtzeit-APIs. Angesichts des extremen Entwicklungstempos bei offenen Sprach- und Multimodalen Modellen ist jedoch **zeitnah mit einer praxistauglichen, vollständig lokalen KMU-Lösung** auf bezahlbarer Büro-Hardware (wie einem Mac Studio) zu rechnen — genau für diesen Übergang wurde die lokale Referenzarchitektur (Pfad B) bereits mitkonzipiert.

Zugleich deckte der Cloud-Realbetrieb in Workshop II genau zwei Schwachstellen auf, die für produktive KMU-Anwendungen kritisch sind:

1. **Sprecherverwechslung & Latenz:** Bei zwei gleichzeitig anwesenden menschlichen Agenten verwechselte die Cloud-KI in Workshop 1 vereinzelt die Sprechenden und bevorzugte inhaltlich eine Person; zudem wurden Internet- und Latenzprobleme als Hürde benannt.
2. **Datenschutz bei echten Geschäftsdaten:** Sobald ein KI-Avatar im Unternehmen über vertrauliche Kalkulationen, Personal- oder Kundendaten spricht (Schutzstufe 2 oder 3, vgl. Kap. 8), scheidet eine ungeschützte US-Cloud-API regelmäßig aus.

Aus den Erkenntnissen des Projekts ergibt sich daher für den Mittelstand eine **zweigleisige Referenzarchitektur** (@fig-ki-architektur):

![Systemarchitektur für KI-Voice-Avatare im VR-Meeting: Realisierte Feldstudie 2026 (Pfad A: OpenAI Realtime API) vs. DSGVO-konforme KMU-Zielarchitektur (Pfad B: 100 % lokal auf Apple Silicon / MLX)](assets/charts/ki_avatar_architecture.svg){#fig-ki-architektur fig-alt="Zweigleisiges Architekturdiagramm eines VR-KI-Voice-Avatars: Unity VR-Client und Audio-Middleware angebunden an Pfad A OpenAI Realtime API (Workshop II) sowie Pfad B lokale Apple-MLX-Pipeline"}

- **Pfad A — Cloud-Echtzeit-API (wie in Workshop II 2026 realisiert):** Geeignet für **interne Trainings-, Rollen- und Übungsszenarien mit fiktiven Fällen** (z. B. Vertriebs-, Einwandbehandlungs- oder Verhandlungstraining in geschütztem Rahmen ohne echte Kunden- oder Personaldaten). Pflichtbaustein aus unserer Empirie: eine **hardwareseitige Sprechertrennung / Rederecht-Steuerung**, damit die KI keine Teilnehmenden verwechselt.
- **Pfad B — Lokale On-Premise-Zielarchitektur (Apple Silicon / MLX, im Projekt konzipiert):** Für produktive KMU-Szenarien mit schützenswerten Daten lässt sich derselbe Unity-Client über eine `FastAPI`-Middleware mit `Silero VAD` (< 2 ms Latenz, explizite Mikrofonkanal-Trennung), *Active Preemption* (`StopGeneration` bei kritischen Spiel- oder Prozess-Events) und einem lokalen Open-Weights-Stack (z. B. `Mistral-Voxtral-24B` + `Llama-3-70B` im überlappenden 5-Minuten-Reset-Zyklus auf einem Mac Studio mit Unified Memory) **ohne externe Cloud-API** betreiben.

*Zeitliche Einordnung:* Mit der Ende 2026 verfügbaren Generation multimodaler KI-Modelle (z. B. *GPT-6.3 Astra* mit deutlich stärkerem 3D-Raum- und Kontextverständnis) rücken künftig sogar KI-Avatare in Reichweite, die neben Sprache auch Zeigegesten und räumliche Blickrichtungen der Teilnehmenden im 3D-Raum mitverstehen.

---

### Methodische Limitationen und Gesamtfazit über beide Workshop-Serien (n = 26)

Für eine faire wissenschaftliche und praktische Einordnung der Ergebnisse aus Workshop II (2026) sind vier zentrale Grenzen klar festzuhalten:

- **Konfundierte Faktoren zwischen 2025 und 2026:** Gegenüber Workshop I änderten sich gleichzeitig der Prinzipal (KI statt Mensch), die Gruppengröße (zwei statt drei Menschen) und die Stichprobe (Informatik statt BWL). Unterschiede zwischen den Jahrgängen lassen sich daher keinem einzelnen Faktor kausal isoliert zuschreiben.
- **Kleine, technikaffine Stichprobe:** n = 11 Studierende (Wirtschafts-/Medieninformatik, ATI-S = 5,03) sind nicht repräsentativ für typische KMU-Belegschaften; weniger technikaffine Mitarbeitende dürften Bedienhürden noch deutlicher erleben.
- **Leitfaden & Protokollierung:** Die bewusste Beibehaltung des Leitfadens aus 2025 sicherte die Vergleichbarkeit, enthielt aber keine expliziten KI-Fragen (KI-Aussagen fielen daher nur spontan). Die Interviews wurden als stichwortartige Paarprotokolle geführt (mögliche Konformitätseffekte) und KI-gestützt erstkodiert (mit manueller Prüfung durch die Versuchsleitung, ohne unabhängige Zweitkodierung).
- **Workshop 5:** Durch die Teilnahme der Versuchsleitung als zweiter Agent wurden dessen Selbstauskünfte ausgeschlossen; Beobachtungsdaten dieses Durchgangs sind entsprechend als beeinflusst gekennzeichnet.

**Gesamtfazit aus beiden Workshop-Serien (2025 & 2026, gesamt n = 26):** Beide Erhebungswellen konvergieren in einer für KMU klaren Botschaft: **VR-Meetings schaffen zuverlässig räumliche Ko-Präsenz, hohe Aufmerksamkeit und Spaß — scheitern im produktiven Alltag aber rasch an pragmatischer Bedienbarkeit (fehlende Notizfunktion, filigrane UI), mangelnder Professionalität spielerischer Avatare, Motion Sickness sowie offenen Datenschutz- und Hygienefragen.** KI-Avatare eröffnen insbesondere für **geschützte Trainings- und Verhandlungssimulationen** einen vielversprechenden neuen Anwendungsraum, erfordern jedoch zwingend klare Sprecherzuordnung, eine verständliche Einführung und — sobald echte Betriebsdaten im Spiel sind — DSGVO-konforme (lokale oder EU-gehostete) KI-Architekturen.

---

## Einordnung anhand externer Vergleichsstudien

| Studie / Projekt | Fokus & Stichprobe | Relevanz für unsere Empirie |
|---|---|---|
| **API-KMU (Teichmann et al., 2023)** [@teichmann2023vr] | BMBF-Feldstudie zur Gestaltung und Evaluation von VR-Weiterbildungsräumen in zwei deutschen KMU | Bestätigt praxisnah: Didaktische Einbettung, UI-Klarheit und organisatorische Unterstützung sind entscheidender als maximale Grafikpracht. |
| **Greenwald, Corning & Maes (2017)** [@greenwald2017multi] | Multi-User-VR-Kollaborationsframework (MIT Media Lab, CSCL 2017) | Belegt den Wert von räumlichem Audio, geteilten Objekten und spontaner Avatar-Gestik — deckt sich unmittelbar mit unseren CIPD-Befunden. |
| **Moser et al. (2020)** [@moser2020vr] | Experiment zu Gruppenentscheidungen in VR vs. Video vs. F2F (n = 174) | Bestätigt unsere Beobachtung, dass fehlende Avatar-Mimik die soziale Präsenz begrenzt, ohne die sachliche Entscheidungsqualität zu zerstören. |
| **Keshavarz & Hecht (2011) / Schrepp et al. (2017)** [@keshavarz2011fms; @schrepp2017ueqs] | Validierungsstudien zu FMS (0–20) und UEQ-S (8 Items) | Methodische Grundlage unserer kurzen, hochakzeptierten Erhebungsbatterie im Feldexperiment. |
