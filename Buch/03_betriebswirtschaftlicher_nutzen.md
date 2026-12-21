---
title: "Betriebswirtschaftlicher Nutzen"
---

## Branchenspezifische VR-Potenziale

### Übersicht relevanter Branchen für KMU

Kleine und mittlere Unternehmen (KMU) bilden das Rückgrat der deutschen Wirtschaft: Sie machen 99,5 % aller Unternehmen in Deutschland aus und beschäftigen rund 57,6 % aller sozialversicherungspflichtig Beschäftigten [@ifm2023]. Die Branchenverteilung verdeutlicht, dass VR-Investitionsentscheidungen nicht nach einem Einheitsmuster getroffen werden können:

- **Verarbeitendes Gewerbe (ca. 9,4 % aller KMU):** Stark exportorientiert und innovationsgetrieben, insbesondere im Maschinenbau, in der Zulieferindustrie und in der Elektrotechnik [@destatis2023; @bmwk2023]. Hohes Potenzial für virtuelles Prototyping, Design-Reviews und Maschinenschulungen [@berg2017].
- **Baugewerbe (ca. 12,5 % aller KMU):** Hoch- und Tiefbau sowie spezialisierte Ausbaugewerke [@destatis2023; @zdb2023]. Hohes Potenzial für Bauherrenbegehungen, BIM-Visualisierung und Arbeitssicherheit [@wang2014].
- **Handel (ca. 22,4 % aller KMU):** Groß- und Einzelhandel unter anhaltendem Wettbewerbsdruck durch den E-Commerce [@destatis2023; @hde2023]. Relevante Hebel sind Produktvisualisierung, Konfiguratoren und Reduktion von Retouren [@bonetti2018; @flavian2019impact].
- **Dienstleistungssektor (ca. 47,8 % aller KMU):** Größter und heterogenster Sektor, u. a. freiberufliche, wissenschaftliche und technische Dienstleistungen (14,8 %) [@destatis2023; @bfb2023], Information und Kommunikation (4,7 %) [@destatis2023; @bitkom2023] sowie Gastgewerbe und Tourismus (7,1 %) [@destatis2023; @dehoga2023]. Einsatzfelder reichen von Remote-Meetings und Fernwartung bis zu interaktiven Trainings [@grabowski2024metaverse; @wohlgenannt2020virtual].
- **Handwerk (Querschnittsbranche, ca. ein Drittel aller KMU):** Verbindet Fertigung, Bau und Dienstleistung und zeichnet sich durch hohe Ausbildungsleistung und regionale Verankerung aus [@zdh2023]. Relevante Anwendungsfelder sind die betriebliche Ausbildung, die Kundenberatung (z. B. Küchen- oder Badplanung) und die digitale Aufmaß- und Projektvisualisierung [@fehling2016].

Die Bereitschaft und Fähigkeit zur VR-Adoption variieren zwischen diesen Branchen erheblich — maßgeblich moderiert durch Innovationskultur, IT-Reifegrad, finanzielle Spielräume und wahrgenommenen relativen Vorteil [@ramdani2013; @ghobakhloo2011].

---

## Branchenspezifische Kosten-Nutzen-Analyse

### Identifikation relevanter Kosten

Die wirtschaftliche Bewertung einer VR-Initiative scheitert in der Praxis häufig daran, dass lediglich die Anschaffungskosten der Headsets kalkuliert werden. Eine realistische Total-Cost-of-Ownership-Betrachtung (TCO) trennt systematisch zwischen einmaligen und laufenden sowie direkten und indirekten Kosten [@berg2017; @bonetti2018]:

![Prinzip-Skizze: Der VR-Kosten-Eisberg (TCO) — warum die sichtbare Headset-Hardware meist nur den kleineren Teil der Gesamtkosten ausmacht](assets/charts/tco_kostenstruktur.svg){#fig-tco-eisberg fig-alt="Prinzip-Skizze eines Kosten-Eisbergs mit sichtbaren Hardwarekosten und darunterliegenden Software-, Content-, Support- und Change-Kosten"}

| Kostenart | Einmalige Kosten (Initial) | Laufende Kosten (Betrieb / Jahr) |
|-----------|---------------------------|----------------------------------|
| **Direkte Kosten** | Hardware-Anschaffung (Headsets, ggf. PCVR-Workstations, Hygiene-Zubehör) | Hardware-Wartung, Ersatzgeräte & Reinvestition (Zyklus ca. 3 Jahre) |
| | Software-Lizenzen oder individuelle Content-Erstellung | SaaS-Abos, Software-Updates, Cloud-/Server-Hosting |
| | Initiale Schulung und Onboarding | Fortlaufende Einweisung neuer Mitarbeitender |
| | Infrastrukturanpassungen (Wi-Fi 6, Raumfläche, Ladeschrank) | Energie-, Netzwerk- und Sicherheitsbetrieb |
| **Indirekte Kosten** | Prozessanpassungen (z. B. CAD-Export-Workflow) | Produktivitätseinbußen in der Einarbeitungsphase |
| | Change Management, Datenschutzprüfung, ggf. Betriebsrat | Interner IT-Support und Geräteverwaltung (MDM) |
| | Pilotprojekt-Steuerung und externe Beratung | Pflege und Aktualisierung der 3D-Inhalte |

#### Kostentreiber im Detail

1. **Hardware-Anschaffung:** Reicht von ca. 500–700 € pro Gerät (Consumer-Standalone) über 1.200–1.800 € (Enterprise-Standalone mit DSGVO-geeignetem Gerätemanagement) bis zu 4.000–6.000 €+ pro Arbeitsplatz für hochauflösende EU-Enterprise-PCVR-Systeme (inkl. Workstation) — Details und Datenschutzbewertung in Kap. 8.
2. **Software und Content-Erstellung:** Der größte Hebel liegt in der Wahl zwischen **Standard-/SaaS-Plattformen** (niedriger Einstieg, laufende Lizenzgebühren) und **individueller 3D-Entwicklung** (hohe Einmalkosten, typischerweise 15.000–80.000 € für maßgeschneiderte Simulationen).
3. **Schulung und Einarbeitung:** Hängt stark von der Technikaffinität (ATI) der Belegschaft ab (Kap. 7). Bei techniknahen Engineering-Teams fällt der Aufwand deutlich geringer aus als bei heterogenen Belegschaften ohne VR-Vorerfahrung [@fehling2016].
4. **Content-Pflege:** Ein häufig unterschätzter Posten: Ändern sich Maschinen, Produkte oder Sicherheitsvorschriften, müssen auch die zugehörigen VR-Szenen aktualisiert werden.

::: {.callout-tip title="Analogiemethode zur realistischen Kostenschätzung"}
KMU ohne eigene VR-Erfahrung sollten Kosten nicht im luftleeren Raum schätzen. Bewährt hat sich ein fünfstufiges Analogieverfahren: (1) Primären Anwendungsfall eng abgrenzen, (2) Vergleichsprojekte ähnlicher Größe heranziehen (Kap. 4), (3) alle TCO-Kategorien aus obiger Tabelle bepreisen, (4) zwei bis drei Anbieterangebote (SaaS vs. Dienstleister) einholen und (5) vor der Vollanschaffung einen kostenlosen Demonstrator (z. B. am Mittelstand-Digital Zentrum Schleswig-Holstein) testen [@mdz_sh_demonstratoren].
:::

### Quantifizierung potenzieller Vorteile

Während sich Kosten präzise erfassen lassen, entstehen viele VR-Vorteile indirekt (schnellere Entscheidungen, vermiedene Fehler, geringere Unfallrisiken). In der Fachliteratur und dokumentierten Praxisprojekten zeigen sich vor allem folgende Nutzenkategorien:

#### Interne Effizienz- und Qualitätsgewinne

- **Fertigung und Maschinenbau:** Reduzierung physischer Prototyping-Kosten um 25–50 % sowie Verkürzung von Entwicklungs- und Abstimmungszyklen durch frühzeitige Fehlererkennung im virtuellen Modell [@berg2017].
- **Architektur, Bau und Anlagenplanung:** Deutliche Reduzierung kostspieliger Planungs- und Schnittstellenfehler durch maßstabsgetreue 3D-Begehungen vor Baubeginn sowie beschleunigte Freigabeprozesse [@wang2014; @draeger_vr].
- **Ausbildung und Sicherheitstraining:** Simulationsbasiertes Training erzielt im Durchschnitt höhere Lernergebnisse — in der Metaanalyse von Sitzmann (65 Studien, N = 6.476) lagen deklaratives Wissen um 11 %, praktisches Handlungswissen um 14 % und die Selbstwirksamkeit um 20 % höher als bei klassischen Formaten, wobei Simulationen am stärksten als *Ergänzung* zu bestehenden Trainings wirken [@sitzmann2011; @radianti2020systematic]. In der PwC-Studie zu VR-Soft-Skills-Training lernten Teilnehmende bis zu viermal schneller als im Präsenzunterricht; ein wirtschaftlicher Break-even wurde dort ab etwa 375 Lernenden erreicht [@pwc2020vr]. Für KMU zeigt das Beispiel der Deutschen Bahn („EVE“, 500 Trainierte bei 4 Monaten Entwicklungszeit), wie standardisierte Abläufe skalierbar trainiert werden können [@db_eve_vr].
- **Produktion und Instandhaltung:** Keine Blockierung teurer Produktionsanlagen zu Schulungszwecken (z. B. im Reinraum- oder Rüsttraining) [@fette_vr]; Einsparung von Reisezeiten bei Remote-Inspektionen [@dnv2019survey].

#### Externe Wirkung (Vertrieb, Kundenbindung, Employer Branding)

- **Handel und Handwerk:** Immersive Produkt- und Raumvisualisierungen steigern die Kaufgewissheit, verbessern die Customer Experience und senken Retouren- bzw. nachträgliche Änderungswünsche [@bonetti2018; @flavian2019impact].
- **B2B-Vertrieb großskaliger Produkte:** Anlagen, Maschinen oder Sonderfahrzeuge lassen sich auf Messen oder direkt beim Kunden begehbar machen, ohne physische Exponate transportieren zu müssen [@berg2017; @meyerwerft_vr].
- **Arbeitgeberattraktivität:** Moderne, digitale Arbeits- und Ausbildungsformate stärken die Wahrnehmung als innovativer Arbeitgeber im regionalen Fachkräftewettbewerb.

---

## ROI- und Break-Even-Kalkulation: Zwei realistische KMU-Szenarien

Der Return on Investment (ROI) wird grundsätzlich berechnet als:

$$\text{ROI} = \frac{\text{Gesamtnutzen} - \text{Gesamtkosten}}{\text{Gesamtkosten}} \times 100\,\%$$

Da die Investitionsvolumina je nach Unternehmensgröße dramatisch differieren, stehen sich im Mittelstand typischerweise zwei völlig unterschiedliche Investitionsklassen gegenüber: das **niedrigschwellige Klein-KMU-Einstiegsszenario** und das **industrielle Mittelstands-Szenario**.

### Szenario A: Kleinbetrieb / Handwerk / Dienstleister (< 20 Mitarbeitende)

*Beispiel: Tischlerei, Architekturbüro, Fachbetrieb oder Gutachterbüro (z. B. 360°-Bestandsaufnahme oder CAD-/Raumvisualisierung für Kundenberatungen; 2 Enterprise-Headsets + SaaS-Visualisierungstool + 360°-Kamera).*

| Position | Jahr 1 | Jahr 2 | Jahr 3 | Summe (3 Jahre) |
|---|---:|---:|---:|---:|
| **Kosten** | | | | |
| 2 Enterprise-VR-Headsets + Hygiene-Set | 3.200 € | 200 € | 200 € | 3.600 € |
| 360°-Kamera / Software-Lizenzen (SaaS) | 2.400 € | 1.800 € | 1.800 € | 6.000 € |
| Onboarding, Einrichtung & Datenschutz-Check | 2.400 € | 500 € | 500 € | 3.400 € |
| **Gesamtkosten** | **8.000 €** | **2.500 €** | **2.500 €** | **13.000 €** |
| **Konservativer Nutzen** | | | | |
| Vermiedene Änderungs-/Nacharbeitskosten (z. B. 2–3 Fälle/Jahr) | 4.000 € | 6.000 € | 6.000 € | 16.000 € |
| Eingesparte Reise-/Vor-Ort-Termine | 2.000 € | 3.000 € | 3.000 € | 8.000 € |
| Zusätzlicher Deckungsbeitrag (höhere Abschlussquote) | 3.000 € | 4.500 € | 4.500 € | 12.000 € |
| **Gesamtnutzen** | **9.000 €** | **13.500 €** | **13.500 €** | **36.000 €** |
| **Kumulierter Netto-Effekt** | **+1.000 €** | **+12.000 €** | **+23.000 €** | **+23.000 €** |
| **Kumulierter ROI** | **+12,5 %** | **+114,3 %** | **+176,9 %** | **+176,9 %** |

*Einordnung:* Für Kleinst- und Kleinbetriebe ist ein eigener Software-Eigenbau wirtschaftlich fast nie darstellbar. Über schlüsselfertige Branchen-Apps (z. B. ArchiCAD/Revit-VR-Plugins, 360°-Rundgänge) oder die Nutzung geteilter Demonstratoren (MDZ SH, Innungen, Verbände) lässt sich der Break-even jedoch oft bereits innerhalb von **12 bis 18 Monaten** erreichen — schon zwei vermiedene kostspielige Kundenreklamationen oder ein gewonnener Zusatzauftrag decken die Anfangsinvestition.

### Szenario B: Mittelständisches Industrieunternehmen (50–250 Mitarbeitende)

*Beispiel: Sondermaschinenbau oder produzierendes KMU (CAD-zu-VR-Design-Reviews, virtuelles Prototyping, wiederkehrende Sicherheits- und Rüstschulungen).*

| Faktor | Jahr 1 | Jahre 2–3 | Jahre 4–5 | Summe (5 Jahre) |
|--------|---:|---:|---:|---:|
| **Kosten** | | | | |
| Hardware, Workstations & Software-Pipeline | 100.000 € | 20.000 € | 50.000 € | 170.000 € |
| Schulungen & Change Management | 30.000 € | 15.000 € | 15.000 € | 60.000 € |
| Wartung, Content-Pflege & IT-Support | 20.000 € | 40.000 € | 40.000 € | 100.000 € |
| **Gesamtkosten** | **150.000 €** | **75.000 €** | **105.000 €** | **330.000 €** |
| **Nutzen** | | | | |
| Reduzierung physischer Prototyping-Kosten | 80.000 € | 200.000 € | 250.000 € | 530.000 € |
| Effizienz- & Qualitätsgewinne (Training, Layout) | 50.000 € | 150.000 € | 200.000 € | 400.000 € |
| Vertriebsvorteile durch VR-Präsentationen | 30.000 € | 100.000 € | 150.000 € | 280.000 € |
| **Gesamtnutzen** | **160.000 €** | **450.000 €** | **600.000 €** | **1.210.000 €** |
| **Kumulierter ROI** | **+6,7 %** | **+171,1 %** | **+266,7 %** | **+266,7 %** |

*Hinweis:* Beide Tabellen sind **illustrative Kalkulationsgerüste** (keine garantierten Benchmarks). Vor einer Investition sollte jedes Unternehmen seine eigenen Annahmen einer **Sensitivitätsanalyse** (Best Case / Base Case / Worst Case mit −30 % Nutzen und +20 % Kosten) unterziehen.

![Kumulierte Kosten-Nutzen- und Break-Even-Verläufe im Vergleich: Klein-KMU-Einstieg (Szenario A, 3 Jahre) vs. Industrie-KMU (Szenario B, 5 Jahre)](assets/charts/roi_kurven_vergleich.svg){#fig-roi-vergleich fig-alt="Zwei nebeneinanderliegende Diagramme zum kumulierten Kosten-, Nutzen- und Break-Even-Verlauf in Szenario A und Szenario B"}

### Break-Even-Analyse und VR als Dienstleistungsmodell

Die Break-Even-Menge bzw. -Zeit ermittelt sich analog aus Fixkosten und periodischem Deckungsbeitrag:

$$\text{Break-Even-Punkt} = \frac{\text{Fixkosten (Initialinvestition)}}{\text{Netto-Nutzenbeitrag pro Periode oder Einsatzfall}}$$

Für kleine KMU, die allein die kritische Masse für einen positiven Break-even nicht erreichen (z. B. beim PwC-Richtwert für maßgeschneiderte Soft-Skills-Trainings [@pwc2020vr]), gewinnen **alternative Beschaffungs- und Geschäftsmodelle** an Bedeutung:

1. **Verbands- und Cluster-Kooperation:** Mehrere KMU derselben Branche (z. B. über Handwerkskammern, Innungen oder maritime Cluster) teilen sich Entwicklungskosten für standardisierte Trainingsmodule.
2. **VR-as-a-Service (Hardware- & Content-Miete):** Spezialisierte IT-Systemhäuser, Messebauer oder Kreativagenturen bieten Headsets inkl. Wartung, Hygiene, Software und Vor-Ort-Betreuung projektbezogen als Dienstleistung an — das senkt die Fixkosten drastisch und eliminiert das Obsoleszenzrisiko.
3. **Öffentliche Förderung und Demonstratoren:** Durch Landes- und Bundesprogramme (Anhang D) lässt sich der Eigenanteil von Pilotprojekten spürbar reduzieren.

---

## Einordnung & nächste Schritte im Handbuch

Dieses Kapitel klärt das wirtschaftliche **Ob** einer VR-Investition. Für eine belastbare Gesamtrechnung greifen vier weitere Kapitel direkt ineinander:

- **→ Kap. 4 (VR-Anwendungsszenarien):** Hilft Ihnen, die konkret passenden Einsatzfelder für Ihren Betrieb auszuwählen.
- **→ Kap. 7 (Person und Individuum):** Zeigt, wie stark der tatsächliche Schulungs- und Einführungsaufwand von Ihrer Belegschaft abhängt.
- **→ Kap. 8 (Technische Implementation):** Liefert die konkreten Hardware- und Datenschutzanforderungen hinter den Kostenpositionen.
- **→ Kap. 10 (Implementierungsleitfaden):** Überführt Ihre Wirtschaftlichkeitsabschätzung in ein strukturiertes Punkte-Scoring und ein risikoarmes Pilotprojekt.

---

## Belegte Praxisbeispiele zur Wirtschaftlichkeit

### VR-Prototyping in der Automobilindustrie — Ford Motor Company

| Eigenschaft | Wert |
|---|---|
| **Typ** | Pilotprojekt → dauerhafter Unternehmenseinsatz |
| **Organisation** | Ford Motor Company |
| **Branche** | Automobilbau / Verarbeitendes Gewerbe |
| **Region** | Dearborn, USA (global) |
| **Quelle** | Berg & Vance (2017), *Virtual Reality*, Springer [@berg2017] |
| **Rolle von VR** | Maßstabsgetreuer Review virtueller Fahrzeugprototypen vor der Fertigung physischer Clay- oder Blechmodelle |
| **Relevanz für BN** | ROI, Produktivitätssteigerungspotential, Invest in VR |

**Beschreibung & Erkenntnisse für KMU:** Ingenieure und Designer prüfen Ergonomie, Sichtlinien und Bauraum synchron am virtuellen Modell mit verteilten Teams. Berg und Vance dokumentieren für industrielle VR-Design-Reviews Prototyping-Kosteneinsparungen von 25–50 % sowie verkürzte Entwicklungszyklen [@berg2017]. Für mittelständische Maschinen- und Anlagenbauer ist das Prinzip direkt übertragbar, sobald bestehende 3D-CAD-Daten über standardisierte Export-Pipelines in VR visualisiert werden.

---

### Immersive Produktkonfiguration im Möbelhandel — IKEA

| Eigenschaft | Wert |
|---|---|
| **Typ** | Marktprodukt (B2C) |
| **Organisation** | IKEA / Ingka Group |
| **Branche** | Möbelhandel / Einzelhandel |
| **Region** | Schweden (global verfügbar) |
| **Quelle** | Flavián et al. (2019), *Journal of Business Research* [@flavian2019impact]; Bonetti et al. (2018) [@bonetti2018] |
| **Rolle von VR/AR** | Maßstabsgetreue Visualisierung von Möbeln und Küchen im realen bzw. virtuellen Raum vor der Kaufentscheidung |
| **Relevanz für BN** | Customer Experience, Wettbewerbsfähigkeit, Retourenreduktion |

**Beschreibung & Erkenntnisse für KMU:** Durch maßstabsgetreue Produkt- und Raumkonfiguration (von der frühen AR-App *IKEA Place* bis zur heutigen KI-gestützten Raumplanung *IKEA Kreativ* direkt in App und Browser) werden Unsicherheiten vor großen Kaufentscheidungen abgebaut. Die Forschung belegt für immersive Produktvisualisierungen signifikant positive Effekte auf Kaufintention, Kundenzufriedenheit und Retourenquoten [@flavian2019impact; @bonetti2018]. Für mittelständische Fachhändler und Handwerksbetriebe (Küchen, Bäder, Innenausbau) sind solche Funktionen heute über bezahlbare SaaS-Konfiguratoren zugänglich — ganz ohne eigene Softwareentwicklung.

---

### Skaliertes VR-Prozesstraining — Deutsche Bahn („EVE“) und PwC-Studie

| Eigenschaft | Wert |
|---|---|
| **Typ** | Unternehmensimplementierung & empirische Vergleichsstudie |
| **Organisation** | Deutsche Bahn AG / PricewaterhouseCoopers (PwC) |
| **Branche** | Verkehr & Logistik / Branchenübergreifendes Enterprise-Training |
| **Region** | Deutschland / International |
| **Quelle** | Deutsche Bahn „EVE“ [@db_eve_vr]; PwC Soft Skills Report (2020, graue Literatur) [@pwc2020vr] |
| **Rolle von VR** | Standardisiertes, wiederholbares Training kritischer Arbeits- und Kommunikationsabläufe in immersiver Umgebung |
| **Relevanz für BN** | Kompetenzentwicklungsmaßnahmen, Skaleneffekte, Break-Even-Schwelle |

**Beschreibung & Erkenntnisse für KMU:** Die Deutsche Bahn entwickelte innerhalb von vier Monaten ein VR-Trainingsmodul für Zugbegleiter (über 500 geschulte Mitarbeitende), das komplexe Situationen reproduzierbar abbildet [@db_eve_vr]. Ergänzend zeigt die PwC-Vergleichsstudie, dass sich die höheren Initialkosten von VR-Trainings gegenüber Präsenzschulungen ab höheren Teilnehmerzahlen rasch amortisieren [@pwc2020vr]. Für KMU folgt daraus eine klare strategische Konsequenz: Maßgeschneiderte Trainings-VR lohnt sich vor allem bei **hoher Wiederholungsfrequenz** (z. B. jährliche Pflichtunterweisungen, hohe Fluktuation) oder im **Branchenverbund**.
