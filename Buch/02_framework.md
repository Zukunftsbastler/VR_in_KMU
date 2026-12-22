---
title: "Das Forschungsframework"
---

## Überblick

Das **Sieben-Domänen-Framework** ist das strukturierende Fundament dieses Handbuchs und das zentrale konzeptionelle Ergebnis des Forschungsprojekts. Es führt betriebswirtschaftliche, anwendungsbezogene, wissenschaftliche, empirische, individuelle, technische und zukunftsgerichtete Faktoren in einem kohärenten Bezugsrahmen zusammen.

Anstatt VR isoliert als IT-Beschaffungsthema zu betrachten, macht das Framework sichtbar, warum VR-Projekte im Mittelstand häufig nicht an der Hardware scheitern, sondern an fehlender Passung zwischen **Anwendungsszenario**, **Belegschaft**, **Datenschutzrahmen** und **Wirtschaftlichkeitsrechnung**.

![Übersicht des Sieben-Domänen-Frameworks mit den wichtigsten Wechselwirkungen zwischen den Domänen](assets/framework/framework_overview.svg){#fig-framework-overview fig-alt="Schematische Übersicht der sieben Domänen des VR-KMU-Frameworks und ihrer zentralen Wechselwirkungen"}

::: {.callout-note title="Vollständiges Detailmodell (Anhang E — Digitale Zoom-Ansicht)"}
Das vollständige, tief verzweigte Knoten-und-Kanten-Modell (`Framework_v2`) mit sämtlichen Unterkategorien und Wirkbeziehungen steht auf einer eigenen Seite in [Anhang E: Vollständiges Framework](Anhang/E_framework_gesamtuebersicht.md) als verlustfrei zoombare Vektorgrafik (im Online-Buch unter [www.tillalbert.de/vr-handbuch/](https://www.tillalbert.de/vr-handbuch/) sowie im digitalen PDF) zur Verfügung.
:::

## Die sieben Domänen im Überblick

### Betriebswirtschaftlicher Nutzen (BN — Kap. 3)

Bewertet Investitionskosten, laufende Aufwände, Effizienzgewinne, Umsatzpotenziale und strategische Effekte (z. B. Customer Experience, Employer Branding). Enthält branchenspezifische Kosten-Nutzen-Analysen sowie ROI- und Break-Even-Modelle für mittelständische und kleine Betriebe.

### VR-Anwendungsszenarien (VA — Kap. 4)

Systematisiert konkrete Einsatzfelder nach Meeting-Typen (facettierte Taxonomie mit acht Dimensionen) und Branchen — von virtuellen Besprechungen über Sicherheits- und Prozesstrainings bis zu Design-Reviews, Fernwartung und Kundenpräsentationen, ergänzt durch empirisch belegte Praxisfälle.

### Wissenschaftliche Basis (WB — Kap. 5)

Verankert das Handbuch in etablierten Theorien und Metaanalysen: Technologieakzeptanzmodelle (UTAUT/UTAUT2), Präsenz- und Immersionsforschung, nonverbale Kommunikation in virtuellen Umgebungen, Wirksamkeitsstudien zu VR-Training sowie methodische Einordnung der eingesetzten Erhebungsinstrumente.

### Empirische Untersuchung (EU — Kap. 6)

Dokumentiert die eigenen experimentellen Studien und Feldversuche an der Hochschule Flensburg: den VR-Verhandlungsworkshop nach dem Principal-Agent-Paradigma (n = 15), das Praxisexperiment zu Smartphone-LiDAR und 3D Gaussian Splatting, die Methodenreflexion zu Consumer-EEG-Sensoren, übertragene Fallstudien (360°-Inspektion, VR-Messestand) sowie den konzeptionellen Rahmen des Folge-Workshops mit lokalem KI-Voice-Avatar.

### Person und Individuum (P — Kap. 7)

Untersucht individuelle Erfolgs- und Hemmnisfaktoren der VR-Nutzung: Technikaffinität (ATI), Vorerfahrung und Lernkurve, Motion Sickness (FMS), Alters- und Erfahrungsunterschiede, ergonomische und körperliche Anforderungen sowie psychologische Sicherheit im Team.

### Technische Implementation (TI — Kap. 8)

Klärt die technischen und rechtlichen Grundlagen für den Unternehmenseinsatz: Headset-Kategorien, Display- und Tracking-Technologien, Entwicklungsplattformen, Netzwerk- und 3D-Datenpipelines sowie — als für KMU zentrales Entscheidungskriterium — **DSGVO-Compliance, Berufsgeheimnisschutz, Hygiene-Konzepte und einen praxisorientierten Hardware-Entscheidungsbaum**.

### Trends und Zukunft (T — Kap. 9)

Ordnet mittel- und langfristige Entwicklungen entlang technischer, wirtschaftlicher und sozio-kultureller Trends ein (Spatial Computing, KI-Avatare, 3D Gaussian Splatting, Digital Twins, OpenXR/WebXR) und leitet Empfehlungen für zukunftssichere KMU-Roadmaps ab.

## Anwendung des Frameworks als Bewertungsinstrument

Das Framework erfüllt im Handbuch eine doppelte Funktion:

1. **Orientierungs- und Strukturmodell:** Es stellt sicher, dass KMU bei der Planung einer VR-Initiative keine kritische Perspektive übersehen — etwa wenn ein technisch überzeugendes Szenario an der DSGVO-Einordnung (TI) oder an hoher Motion-Sickness-Anfälligkeit (P) scheitert.
2. **Grundlage für das Eignungs-Assessment (Kap. 10):** Die Kriterien aus den Domänen BN, VA, P und TI fließen direkt in das Scoring-Modell und die Entscheidungsmatrix ein. Unternehmen können die Gewichtung der Domänen an ihre eigene Branche und Risikoneigung anpassen.

---

## Beziehungen zwischen den Domänen

Das Framework ist kein lineares Phasenmodell, sondern ein vernetztes Wirkungsgefüge. Zwei Beziehungstypen strukturieren die Verbindungen zwischen den Knoten:

- **„hat“** — hierarchische Teil-Ganzes-Beziehung (z. B. *BN hat ROI als Sub-Knoten*)
- **„beeinflusst“** — gerichtete Wechselwirkung zwischen Domänen

Die nachfolgende Übersicht fasst die wichtigsten domänenübergreifenden Abhängigkeiten zusammen:

| Von | → Nach | Beziehung | Erklärung |
|-----|--------|-----------|-----------|
| **BN** (Kap. 3) | **VA** (Kap. 4) | *beeinflusst* | Das Usecase-Portfolio bestimmt, welche Anwendungsszenarien für ein Unternehmen prioritär sind. |
| **BN** (Kap. 3) | **P** (Kap. 7) | *hat* | *Individuelle VR-Adaptionsfähigkeit* ist Teil der Personalressourcen (BN) und zugleich Kern von Kap. 7. |
| **BN** (Kap. 3) | **TI** (Kap. 8) | *hat* | Hardware-Infrastruktur und Softwareanforderungen erscheinen als Kostenpositionen in BN und als technische Spezifikationen in TI. |
| **BN** (Kap. 3) | **Kap. 10** | *beeinflusst* | Die wirtschaftliche Bewertung mündet direkt in das Scoring und die Implementierungsempfehlung. |
| **VA** (Kap. 4) | **P** (Kap. 7) | *beeinflusst* | *VR-Adaptionsfähigkeit* verbindet szenariobezogene Eignung (VA) mit personenbezogenen Voraussetzungen (P). |
| **VA** (Kap. 4) | **EU** (Kap. 6) | *beeinflusst* | CIPD-Variablen und Meeting-Rollen aus VA werden im empirischen Workshop operationalisiert. |
| **VA** (Kap. 4) | **TI** (Kap. 8) | *hat* | Jede VR-Applikation (VA) setzt konkrete Hardware-, Netzwerk- und Software-Module (TI) voraus. |
| **WB** (Kap. 5) | **EU** (Kap. 6) | *beeinflusst* | Theoretisch abgeleitete Hypothesen (WB) werden empirisch getestet; Befunde fließen in die Wissensbasis zurück. |
| **P** (Kap. 7) | **VA** (Kap. 4) | *beeinflusst* | Individuelle VR-Eignung und Technikaffinität bestimmen die tatsächlich erreichbare Wirksamkeit eines Szenarios. |
| **P** (Kap. 7) | **EU** (Kap. 6) | *beeinflusst* | Studienteilnehmende werden nach personenbezogenen Merkmalen (ATI-S, Vorerfahrung) charakterisiert und gruppiert. |
| **TI** (Kap. 8) | **VA** (Kap. 4) | *beeinflusst* | Technische Module und Datenschutzgrenzen (TI) determinieren, welche Anwendungsszenarien praktisch umsetzbar sind. |
| **T** (Kap. 9) | **TI / BN / VA** | *beeinflusst* | Technologische, wirtschaftliche und sozio-kulturelle Trends verschieben fortlaufend Hardware-Standards, ROI-Rechnungen und neue Meeting-Formate. |

## Geteilte Schlüsselkonzepte

Fünf zentrale Konzepte treten als Brückenknoten in mehreren Domänen zugleich auf:

| Schlüsselkonzept | Domänen | Bedeutung für die Entscheidungspraxis |
|---|---|---|
| **VR-Adaptionsfähigkeit** | VA + P | In VA: Eignung des Szenarios für VR. In P: Individuelle Fähigkeit der Nutzenden. Beide Seiten müssen zusammenpassen. |
| **CIPD-Variablen** | VA + EU | In VA als Indikatoren der Meeting-Qualität definiert; in EU im Workshop durch strukturierte Verhaltensbeobachtung erhoben. |
| **Technologieakzeptanz & UX** | EU + WB | In WB theoretisch über UTAUT gerahmt; in EU über validierte Kurzinstrumente (ATI-S, FMS, UEQ-S) empirisch erfasst. |
| **Hardware- & Datenschutz-Infrastruktur** | BN + TI | In BN als Investitions- und Betriebsbudget; in TI als technische Architektur und DSGVO-Anforderung. |
| **Implementierungsempfehlung** | BN + Kap. 10 | In BN als wirtschaftliches Zwischenergebnis; in Kap. 10 als vollständiger Umsetzungs- und Risikoleitfaden. |

---

## Kritische Einordnung des Frameworks: Stärken, Grenzen und praktischer Nutzen

Ein Entscheidungsmodell ist im Mittelstand nur so gut wie die Ehrlichkeit über seine Grenzen. Bei einer kritischen Prüfung unseres Sieben-Domänen-Frameworks zeigen sich **fünf methodische und praktische Punkte**, die wir teilweise bereits im Aufbau dieses Handbuchs behoben haben — und teilweise bewusst offenlegen, damit Sie die Ergebnisse realistisch einordnen können.

![Zwei-Ebenen-Architektur für die KMU-Praxis: Vorgeschalteter K.o.-Prüffilter, fünf betriebliche Entscheidungsdomänen und zwei wissenschaftliche Evidenz-Stützpfeiler](assets/charts/framework_entscheidung_vs_forschung.svg){#fig-framework-ebenen fig-alt="Prinzip-Skizze der zwei Ebenen des Frameworks mit vorgeschaltetem DSGVO-K.o.-Filter, fünf KMU-Entscheidungsdomänen und zwei Forschungsdomänen"}

### Drei Punkte, die im Handbuch gezielt ausgeräumt wurden

1. **Vermischung von Betriebs- und Forschungsebene:** Im ursprünglichen Strukturmodell stehen alle sieben Domänen optisch gleichberechtigt nebeneinander. Für einen KMU-Entscheider führt das leicht zur Frage, ob er selbst empirische Studien oder Literaturanalysen durchführen muss. **Unsere Lösung:** Dieses Handbuch trennt klar zwischen **fünf betrieblichen Entscheidungsdomänen**, die Sie für Ihren eigenen Betrieb prüfen (*Nutzen, Szenarien, Mensch, Technik, Trends*), und **zwei Evidenz-Stützpfeilern** (*Wissenschaftliche Basis* und *Empirische Untersuchung*), die wir als Forschungsteam zuliefern (@fig-framework-ebenen).
2. **Recht und Datenschutz als versteckter Unterknoten:** Im Basismodell sind Datenschutz, Berufsgeheimnis und Mitbestimmung nicht als eigene Domäne abgebildet, sondern lediglich Teil der technischen Implementation. In der Praxis kann jedoch ein einziges rechtliches Hindernis (z. B. § 203 StGB in Kanzleien/Praxen oder fehlende DSGVO-Konformität einer Plattform) einen hohen wirtschaftlichen Score sofort kippen. **Unsere Lösung:** Wir schalten dem Scoring-Modell (Kap. 10) und der Hardware-Wahl (Kap. 8) einen **verbindlichen K.o.-Prüffilter** vor, bevor Budget kalkuliert wird.
3. **Statische Momentaufnahme trotz rasanter KI-Dynamik:** Ein Strukturmodell besitzt von sich aus kein Verfallsdatum. Gerade 2025/2026 verschieben neue KI-Modelle mit starkem 3D-Raumverständnis und generative 3D-Verfahren (z. B. 3D Gaussian Splatting, TRELLIS.2) die technischen Grenzen innerhalb weniger Monate. **Unsere Lösung:** Alle eigenen Experimente und Marktbewertungen sind in diesem Handbuch mit **klaren Zeitstempeln** versehen (vgl. Projekt-Zeitstrahl in Kap. 6), sodass Sie sofort erkennen, welche Aussagen zeitlos gelten und welche in 12 Monaten neu zu prüfen sind.

### Zwei strukturelle Grenzen — und was sie für Ihre Entscheidung bedeuten

| Grenze des Frameworks | Hintergrund | Konsequenz für KMU-Entscheider |
|---|---|---|
| **Expertenbasierte statt ökonometrisch geeichte Gewichte** | Die Gewichtungen im Eignungs-Scoring (Kap. 10) beruhen auf Literatur und Projekterfahrung, nicht auf einer statistischen Langzeiterhebung über Hunderte KMU. | Nutzen Sie das Scoring als **strukturiertes Gesprächs- und Priorisierungswerkzeug**, um blinde Flecken zu vermeiden — **nicht** als mechanischen Entscheidungsautomaten. |
| **Begrenzte Übertragbarkeit der Pilotstichproben** | Unsere eigene Workshop-Empirie (Workshop I 2025: n = 15 BWL-Studierende; Workshop II 2026: n = 11 Informatik-Studierende; gesamt n = 26) bildet reale Erstreaktionen gut ab, ersetzt aber keine mehrjährige Feldstudie im KMU-Alltag (Neuheitseffekt!). | Treffen Sie keine große Einmalinvestition allein auf Papierbasis, sondern testen Sie Ihren Top-Anwendungsfall **zuerst kostenlos am Demonstrator** und in einem **3–6-monatigen Pilotprojekt** (Kap. 10). |

::: {.callout-tip title="Fazit für die Aussagekraft"}
Die genannten Grenzen schränken die wissenschaftliche Generalisierbarkeit ein, mindern aber **nicht** den praktischen Wert für Ihre Investitionsentscheidung — im Gegenteil: Gerade die Kombination aus klarer Struktur (5 Prüffelder), vorgeschaltetem K.o.-Filter (Datenschutz), ehrlichen Zeitstempeln und verpflichtender Pilotprüfung schützt mittelständische Betriebe zuverlässiger vor Fehlentscheidungen als jedes scheinpräzise Prozentmodell.
:::

*Hinweis:* Die vollständige Detailansicht aller Domänen, Einzelknoten und gerichteten Beziehungen steht als zoombare Vektorgrafik auf einer eigenen Seite in [Anhang E: Vollständiges Framework](Anhang/E_framework_gesamtuebersicht.md) bereit.
