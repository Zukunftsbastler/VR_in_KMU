# Publikationsplan & Qualitäts-Audit: „VR im Mittelstand“

> **Erstellt:** Dezember 2026 · **Projekt:** VR-Leitfaden (LandSH, FKZ III 504-15449/2023)  
> **Autoren:** Prof. Dr. Till Albert, Robin Grebe & Phillip Jatzke · Jackstädt-Zentrum / Hochschule Flensburg  
> **Zielkanäle:** Web-Publikation über `www.TillAlbert.de` + E-Mail-Versand (optimiertes PDF)  
> **Hinweis:** Die Auswertung des abschließenden KI-Avatar-Workshops wird im Verlauf der Woche nachgereicht und über einen fest vorgesehenen Platzhalter-Abschnitt nahtlos integrierbar gemacht.

---

## 1. Gesamtdiagnose: Was vor der Publikation zwingend behoben werden muss

Das Manuskript in `Buch/` verfügt über eine starke Grundstruktur entlang des 7-Domänen-Frameworks, substanzielle eigene Empirie (Workshop n = 15, Feldexperimente) und eine große Sammlung norddeutscher Praxisfälle. Für eine öffentliche, zitierfähige Publikation unter dem Namen von Prof. Dr. Till Albert (und mit Förderbezug LandSH) wurden im Voll-Audit jedoch **kritische Qualitäts-, Technik- und Quellenmängel** identifiziert:

### 🚨 A. Kritische Blocker (wissenschaftliche & technische Publikationsreife)

1. **Verifikation der Literaturdatenbank (`Buch/literatur.bib`) — Halluzinierte Altzitate erkannt**
   - Mehrere Einträge aus der frühen LaTeX-Entwurfsphase sind nach Web-Gegenprüfung **nicht existent oder falsch zugeordnet**:
     - `eckhardt2023` (*„Virtual Reality in Management: A Bibliometric Review…“, TFSC 186, 122146*) existiert nicht (Artikel 122146 ist Broccardo et al., 2023 zu Sustainable Business Models). Wird derzeit >15× zitiert und hat einen eigenen Fallstudien-Kasten in Kap. 05 („2.847 Publikationen“).
     - `langer2020we` (*„We are using the wrong assessment metrics for virtual reality“*), `fei2020virtual` und `kang2020let` ließen sich nicht verifizieren; `li2019improving` (Deep Learning Medical Diagnosis) und `torner2019study` (Architektur-VR) werden inhaltlich völlig fachfremd zitiert (für KI-Meetings bzw. anonyme Bewerbungsgespräche).
     - In `Anhang/C_messinstrumente.md` ist der FMS fälschlich Weech et al. (2019) statt **Keshavarz & Hecht (2011)** zugeordnet; in `Anhang/D_ressourcen.md` wird Eckhardt et al. (2012) als „2023“ geführt.
   - **Maßnahme:** Vollständiges Quellen-Audit aller 80 Einträge in `Buch/literatur.bib`, Streichung/Ersetzung nicht belegbarer Altquellen durch echte, DOI-verifizierte Standardwerke (z. B. Radianti et al. 2020, Slater & Sanchez-Vives 2016, Keshavarz & Hecht 2011, Franke et al. 2019, Schrepp et al. 2017, Wohlgenannt et al. 2020, Elia et al. 2021), Bereinigung der 4 doppelten BibTeX-Keys (`bmwk2023`, `bonetti2018`, `eckhardt2013/2023`, `ramdani2013`) und Ergänzung der 7 fehlenden Keys (`franke2019`, `schrepp2017`, `slater2016`, `radianti2020systematic`, `ruthenbeck2013`, `bonetti2018augmented`, `plechatá2019immersive`).

2. **Zitationssyntax im gesamten Manuskript fehlerhaft**
   - Alle 59 Zitationsstellen nutzen das Rohformat `(QUELLE: key)` statt Quarto/Pandoc-Syntax `[@key]`. Beim Rendering würden wörtlich `(QUELLE: berg2017)` und **kein** Literaturverzeichnis ausgegeben.
   - **Maßnahme:** Umstellung sämtlicher Zitate auf `[@key]` + deutsches CSL-Stylesheet (APA 7 deutsch) + eigenes Kapitel `Literaturverzeichnis`.

3. **Quarto-Konfiguration (`Buch/_quarto.yml`) derzeit nicht lauffähig**
   - Verweist auf `Workshop/workshop_szenario.md`, die Datei heißt jedoch `Workshop/workshop_scenario.md`.
   - Verweist auf `Anhang/C_utaut_fragebogen.md` statt auf das aktuelle `Anhang/C_messinstrumente.md`.
   - Verweist auf `bibliography: ../literatur.bib`, die Datei liegt aber in `Buch/literatur.bib` (`literatur.bib`).

4. **Englischer KI-Rohentwurf in `Buch/Workshop/workshop_scenario.md`**
   - Die Datei ist komplett auf Englisch, ohne YAML-Frontmatter und beginnt wörtlich mit dem LLM-Antwortvorsatz: *„Here is the highly precise description of the VR workshop setup…“*.
   - **Maßnahme:** Vollständige deutsche Neufassung als `Buch/Workshop/workshop_szenario.md` mit konsistenter Terminologie, sauberer Struktur und eingebetteten VR-Screenshots.

5. **Fehlendes Vorwort (`Buch/index.md`) & fehlendes Impressum/Kolophon**
   - `Buch/index.md` enthält nur `*Dieses Vorwort ist noch zu verfassen.*`
   - Für den Publikationscharakter fehlen: Geleit-/Vorwort, Förderhinweis LandSH (FKZ III 504-15449/2023), Autoreninfo (Prof. Dr. Till Albert, Robin Grebe, Phillip Jatzke — Jackstädt-Zentrum, Hochschule Flensburg), Zitiervorschlag, Lizenz (CC BY-SA 4.0) und Versionierung.

6. **Interne Arbeitsvermerke, Inkonsistenzen & veraltete Technik-/Förderangaben**
   - **Interne Leaks im Fließtext:** `Datenbasis: Dokumente_von_Robin/Auswertung/` (Kap. 06), interne Aufgaben-IDs `(→ Kap. 08, I1/I2)` (Kap. 04), Autor-Notizen wie *„kann als Einstiegsargument im Vorwort genutzt werden“* (Kap. 05), 7 rohe `> **Bildprompt (Nanobanana 2):**`-Blöcke (Kap. 04).
   - **Inkonsistente Bezeichnungen & Daten:** `UIQ` statt `UEQ-S` in Kap. 02 & Kap. 06; Workshop-Datum teils „April 2026“ statt korrekt **November–Dezember 2025** (Auswertung Frühjahr 2026); `01_einfuehrung.md` wiederholt die Zielsetzung dreifach (Einleitung + Zielsetzung + SCQA) und kündigt eine veraltete Kapitelreihenfolge an.
   - **Veraltete Markt-/Förderangaben (Stand Ende 2026):** Amazon Sumerian (eingestellt 2023), Mozilla Hubs Hosted (eingestellt Mai 2024), Google Cardboard (eingestellt), Windows Mixed Reality (abgekündigt), Oculus SDK (heute Meta XR SDK), `go-digital` (ausgelaufen 31.12.2024), `BMWi` (heute BMWK/BMWE), `Universität Flensburg` statt `Hochschule Flensburg / Jackstädt-Zentrum`.
   - **Glossar (`Anhang/A_glossar.md`):** Doppeleintrag „Motion Tracking“ (#12 und #30), nicht alphabetisch sortiert; wichtige Begriffe aus dem Buch fehlen (z. B. ATI-S, UEQ-S, FMS, 3D Gaussian Splatting, OpenXR, WebXR, Passthrough, Spatial Computing).

---

## 2. Inhaltliche Vollständigkeit & sinnvolle Erweiterungen

### ✅ Bereits ausgearbeitete Entwürfe zur direkten Integration
| Quelle | Zielkapitel | Inhalt |
|---|---|---|
| `Buch/Entwuerfe/H1_lidar_scanning.md` | Kap. 06 | Praxisexperiment H1: iPhone-15-Pro-LIDAR-Negativbefund + 3D Gaussian Splatting (3DGS) Ausblick |
| `Buch/Entwuerfe/K2_muse_s_eeg_negativbefund.md` | Kap. 06 | Methodenreflexion Muse S EEG (Negativbefund) + Wearable-Ausblick (HRV, EDA, Eye-Tracking) |
| `Buch/Entwuerfe/K5_berufsgeheimnisschutz.md` | Kap. 08 | Berufsgeheimnisschutz (§ 203 StGB, § 43a BRAO, § 30 AO) — Plattformwahl statt VR-Verbot |
| `Buch/Entwuerfe/K5_betriebsrat.md` | Kap. 10 | Mitbestimmung / Betriebsrat (§ 87 Abs. 1 Nr. 6 BetrVG) bei VR-Einführung |

### ➕ Hochwertige Erweiterungen zur Schließung kritischer Deckungslücken (aus `testcases_coverage.md` & `AdditionalUseCases.md`)
1. **Kap. 08 — DSGVO-Analyse Meta Quest + Hardware-Entscheidungsbaum + ULD SH** *(🔴 Kritisch)*
   - Klare Einordnung: Meta Quest (CLOUD Act, Biometrie, Werbemodell) vs. datenschutzkonforme Alternativen (HTC Vive Focus Vision / Enterprise, Varjo XR-4 [EU/Finnland], PC-VR/OpenXR lokal, selbst gehostetes WebXR) inkl. **visuellem Entscheidungsbaum** und Verweis auf das **ULD Schleswig-Holstein**.
2. **Kap. 08 — Hygiene- & Geräte-Sharing-Konzept für KMU** *(🟡 Praxis-Quick-Win)*
   - Kompakter Praxiskasten: auswechselbare PU-Leder-/Silikon-Faceplates, UV-C-Desinfektionsboxen (z. B. Cleanbox), Brillenträger-Abstandshalter, 5-Minuten-Übergabeprotokoll (relevant für Messen, Schulungen, Berufsschulen, Praxen).
3. **Kap. 03 — Realistische KMU-Einstiegskalkulation (Kleinst- & Kleinbetriebe < 20 MA)** *(🟡 Praxis-Quick-Win)*
   - Derzeit zeigt die einzige ROI-Tabelle in Kap. 03 ein 150.000-€-Szenario für große Fertiger. Ergänzung einer **zweiten, kompakten Vergleichstabelle für kleine KMU** (3.000–15.000 € Einstieg: 2–4 Headsets, SaaS-Software, 360°-Kamera oder MDZ-SH-Demonstrator) + Hinweis auf **VR als Dienstleistungsmodell** (Agenturen/Systemhäuser).
4. **Kap. 04 — Kuratierte Norddeutschland-Fallstudien aus `AdditionalUseCases.md`**
   - Ausgewählte, hochrelevante SH-/Norddeutschland-Perlen aus dem Staging-Dokument einweben (z. B. **Drägerwerk Lübeck**, **Fette Compacting Schwarzenbek**, **HellermannTyton Tornesch / HAW**, **MDZ Schleswig-Holstein**, **Team Malizia Hamburg**, **Jungheinrich Hamburg**, **ELEMENTS Norddeutschland**, **Arthur Technologies** als DSGVO-starke deutsche VR-Meeting-Plattform) — als kompakte, scannbare Übersichtstabelle + 3–4 Highlights, ohne Kap. 04 aufzublähen.
5. **Kap. 06 — Feldexperimente aus Vorläuferprojekt (S3: 360°-Bootsgutachten & S4: VR-Messestand / Gestenperzeptionstest)**
   - S3 und S4 sauber als **übertragene Praxisfallstudien** einbauen (optional anonymisiert, solange Partner-Einverständnisse von Stefan Bruns / Orion / Omnicon / Neox noch ausstehen!).
   - In `Workshop/spieltheorie.md` Abschnitt 3.10 sauber als explorative Pilotstudie rahmen (Option A aus `PROJEKTSTATUS.md`: qualitative Validierung abgeschlossen, quantitative Überprüfung im Anschluss-Experiment).
6. **Kap. 06 — Vorbereiteter Abschnitt für den abschließenden KI-Avatar-Workshop („Workshop II“)**
   - Aus `Konversations-KI.md` und `Zwischenbericht/06_ausblick.md` lässt sich **bereits jetzt** der technische & konzeptionelle Rahmen (Architektur: lokaler KI-Voice-Agent auf Mac Studio M3 Ultra mit Apple MLX, FastAPI, Silero VAD, episodischem State-Reset und Unity-Anbindung; Forschungsfragen Mensch–KI-Verhandlung; erweiterte UTAUT-Messung) sauber ausformulieren, mit einem klar markierten, druck-/webtauglichen **Ergebnis-Slot** (*„Auswertung folgt — Datenintegration nach Abschluss von Workshop II“*), in den nächste Woche nur noch die Tabellen, Charts und Interpretation eingesetzt werden!
7. **Anhang D — Aktuelle Förderprogramme & Anlaufstellen in SH / Norddeutschland**
   - Aktualisierung statt `go-digital`: **Mittelstand-Digital Zentrum Schleswig-Holstein (MDZ SH)**, **WTSH** (Innovationsberatung / Betriebliche Innovationen), **IB.SH** (Digitalisierungs- & Förderprogramme), **Interreg Deutschland–Danmark** (Grenzraum), **Hochschule Flensburg / Jackstädt-Zentrum**, **IHK Flensburg**, **ULD SH**, **WiREG**.
8. **Executive Summary / Management-Kurzfassung (neu, direkt nach Vorwort)**
   - 2-seitige „Entscheidung auf einen Blick“-Zusammenfassung (Kernbotschaft *„Investieren oder abwarten?“*, Ampel-Übersicht nach Anwendungsfall, 5 goldene Regeln für KMU) — perfekt für vielbeschäftigte Geschäftsführer und als Basis für den E-Mail-Versand!

---

## 3. Visuelles Konzept: Layout, Design & Bilder

### 🎨 Design-System („Nordic Editorial“)
Einheitliche visuelle Identität für **Web (HTML)** und **PDF (Typst)**:
- **Farbpalette:** Tiefes Nordsee-Marineblau (`#102A43`, Primärfarbe), Petrol/Teal (`#0F766E`, Akzent für Empfehlungen/VR), Schiefergrau (`#334E68` / `#627D98`, Fließtext/Labels), Warmes Hellgrau (`#F4F7FA`, Callout-Boxen & Tabellenköpfe), Signal-Amber (`#B45309`, Warnhinweise/DSGVO).
- **Typografie:** Klare humanistische Sans-Serif für Überschriften & UI (`Inter` oder `Source Sans 3`) + hervorragend lesbare Textschrift (Web: Sans-Serif; Print-PDF: elegante Serif wie `Source Serif 4` oder moderne Sans `Inter` mit großzügigem Zeilenabstand).
- **Strukturelemente:** Einheitliche Callout-Boxen (`Praxis-Tipp`, `Datenschutz-Hinweis`, `Wissenschaftlicher Befund`, `Kernbotschaft`), kompakte Kennzahlen-Leisten, saubere Tabellen mit Zebra-Zeilen, lebende Kolumnentitel im PDF, Kapitel-Einstiegsseiten.

### 🖼️ Bild- und Grafik-Inventar (3 Säulen)

#### Säule 1: Authentische Fotos/Screenshots aus dem eigenen VR-Workshop *(bereits vorhanden!)*
Aus `Dokumente_von_Robin/Screenshots/` (32 hochauflösende Unity-Aufnahmen) werden **5–6 kuratierte Aufnahmen** für `Buch/assets/screenshots/` ausgewählt und optimiert:
1. `Overview_Coworking_Office.jpg` — Der virtuelle Konferenzraum (Glasbox im Coworking-Office) → Kap. 06 & Workshop
2. `Overview_Galaxy.jpg` — Austauschbare Umgebung (Weltraum-Setting) als Beleg für subjektive/freie Raumgestaltung → Kap. 04 oder Workshop
3. `OTS_Principal_01.jpg` — Perspektive am Verhandlungstisch mit Avataren, Live-Screen & individuellen Displays → Kap. 06
4. `AgentB_LA_Big_Screen.jpg` — Detailansicht „APPROVED“-Entscheidung + privater Nutzen („Hidden Agenda“) → Workshop/Spieltheorie
5. `Persona_AgentA.jpg` / `Principal_Button_Press_01.jpg` — Rollen-/Interaktionsansicht → Workshop

#### Säule 2: Publikationsreife Datenvisualisierungen & Diagramme *(neu als gestochen scharfe SVGs/PNGs aus Rohdaten generiert)*
Ersetzt die abgeschnittenen Neon-Google-Sheets-Charts und ergänzt fehlende Schlüsselgrafiken:
1. **Das 7-Domänen-Framework** (`Buch/02_framework.md`): Saubere, hochlesbare Einbindung von `Framework_v2.drawio.svg` (plus kompakte Übersichts-SVG-Grafik der 7 Domänen und ihrer Wirkbeziehungen, da das Original 2032×2944 px sehr kleinteilig ist — Überblicksgrafik im Text, Detail-Framework als zoombare Ansicht / Anhang!).
2. **ATI-S-Verteilung (n = 15)** (`Buch/06_empirische_untersuchung.md`): Diverging / Stacked Horizontal Bar Chart im Editorial-Design aus `Teil_1_ FMS _ ATI.csv`.
3. **UEQ-S Profil (Pragmatische vs. Hedonische Qualität, n = 15)** (`Buch/06_empirische_untersuchung.md`): Sauberes Profil- & Verteilungsdiagramm mit vollständigen deutschen Pol-Labels (nichts abgeschnitten!) aus `Teil_2_ FMS_UEQ.csv`.
4. **FMS Motion Sickness Pre vs. Post (n = 13–15)** (`Buch/06_empirische_untersuchung.md`): Punkt-/Slope-Chart pro Gruppe, zeigt den Extremfall (FMS = 20) und die 62 %/38 %-Verteilung unmittelbar.
5. **Qualitative Inhaltsanalyse (102 Aussagen, 6 Kategorien)** (`Buch/06_empirische_untersuchung.md`): Horizontaler Balkenchart mit Anteilen & Kernzitaten.
6. **Meeting-Eignungs-Portfolio (5 Meeting-Typen)** (`Buch/04_anwendungsszenarien.md`): Kompakte Visualisierung Räumlicher Bedarf vs. Kollaborationsintensität.
7. **DSGVO-Hardware-Entscheidungsbaum** (`Buch/08_technische_implementation.md`): Visuelle Entscheidungshilfe (*„Welches VR-Setup für welches Datenschutzniveau?“*).
8. **KI-Voice-Agent-Architektur (Workshop II)** (`Buch/06_empirische_untersuchung.md`): Sauberes Architekturdiagramm aus `Konversations-KI.md` (Unity ↔ FastAPI/VAD ↔ Voxtral-24B + Llama-3-70B Episodic Summary).
9. **5-Phasen-Implementierungs-Roadmap** (`Buch/10_implementierungsleitfaden.md`): Visueller Ablauf von Eignungs-Assessment bis Skalierung.

#### Säule 3: Redaktionelle Illustrationen & Buch-Cover *(KI-generiert im einheitlichen Vektor-/Editorial-Stil)*
- **Buch-Cover** (für PDF-Titelseite, Website-Hero und E-Mail-Vorschaubild): Seriöses, norddeutsch-modernes Fachbuch-Design (Marineblau/Petrol/Weiß, klare Typografie).
- **7 Fallstudien-Illustrationen** für die bereits vorbereiteten Prompts in Kap. 04 (*Beat the Bot*, *Simulated Thoughts*, *Meyer Werft*, *PALFINGER VR1*, *MARLA*, *DNV Maritime*, *Moser et al.*) — in einem durchgängig einheitlichen, ruhigen Editorial-Illustrationsstil (ersetzen die rohen `> Bildprompt`-Blöcke).

---

## 4. Publikations- & Distributionskonzept (`www.TillAlbert.de` + E-Mail)

Aus **einer einzigen Quelle (`Buch/`)** erzeugt Quarto automatisiert **drei perfekt abgestimmte Ausgaben**:

| Ausgabe | Format | Zweck & Einsatz |
|---|---|---|
| **1. Online-Handbuch** | Statisches Quarto-HTML-Buch (`Buch/_book/`) | Hosting direkt unter z. B. `www.tillalbert.de/vr-handbuch/` (oder eigene Subdomain `vr.tillalbert.de`). Volltextsuche, Inhaltsverzeichnis, klickbare Fußnoten/Quellen, Dark/Light-lesbar, responsiv (Smartphone/Tablet), prominenter **„Als PDF herunterladen“**-Button, Zitierhinweis & LandSH-Förderlogo/Hinweis. |
| **2. Vollständiges Publikations-PDF** | Quarto + Typst (`VR-im-Mittelstand-Handbuch.pdf`) | Hochwertig gesetztes Buch-PDF (Cover, Inhaltsverzeichnis, Kolophon, lebende Kopfzeilen, Vektorgrafiken, komprimierte Bilder → **Zielgröße < 6–8 MB** für direkten E-Mail-Versand als Anhang + Download auf `www.TillAlbert.de`). |
| **3. Kompaktes E-Mail-Begleitpaket** *(optional)* | 2-seitige Executive Summary PDF + fertige E-Mail-Vorlage | Für den Versand an KMU-Entscheider, Rotary, IHK, Praxispartner & Fördermittelgeber: kurze E-Mail mit direktem Link auf `www.tillalbert.de/vr-handbuch/` + wahlweise Voll-PDF oder 2-Seiten-Summary im Anhang. |

---

## 5. Vorgeschlagener Umsetzungsplan (Phasen)

1. **Phase 1 — Quellen-, Struktur- & Technik-Bereinigung:** `literatur.bib` vollständig verifizieren & bereinigen, alle `(QUELLE: ...)` auf `[@key]` umstellen, `_quarto.yml` reparieren, `workshop_szenario.md` sauber auf Deutsch erstellen, interne Leaks & veraltete Tool-/Förderangaben korrigieren.
2. **Phase 2 — Inhaltliche Vervollständigung & redaktioneller Feinschliff:** Vorwort (`index.md`) & Executive Summary verfassen; Entwürfe (H1 LIDAR+3DGS, K2 Muse S, K5 Berufsgeheimnisschutz, K5 Betriebsrat) integrieren; Meta Quest DSGVO + Hardware-Matrix + ULD SH + Hygiene ergänzen; KMU-Kleinbetrieb-ROI & kuratierte Norddeutschland-Cases einpflegen; Workshop-II-Rahmen + Ergebnis-Platzhalter anlegen; Glossar & Anhang D aktualisieren; Kap. 01 entdoppeln.
3. **Phase 3 — Bilder, Datencharts & Editorial-Illustrationen:** Workshop-Screenshots kuratieren; alle Datencharts (ATI-S, UEQ-S, FMS, Qualitativ) & Diagramme (Entscheidungsbaum, KI-Architektur, Framework-Übersicht, Roadmap) im einheitlichen Design erzeugen; Buch-Cover & Kap.-04-Illustrationen erstellen und sauber einbinden.
4. **Phase 4 — Typst-PDF & HTML-Web-Design + Qualitätskontrolle:** Custom Typst-Template (Cover, Impressum, Typografie, Callouts) + Custom HTML/SCSS-Theme (passend zu `www.TillAlbert.de`), vollständiges Rendering testen, PDF-Dateigröße für E-Mail optimieren, jede Seite visuell prüfen, Deployment-Anleitung für `www.TillAlbert.de` und E-Mail-Versandvorlage bereitstellen.
5. **Phase 5 — Nachlieferung (im Verlauf der Woche):** Integration der Auswertung von Workshop II (KI-Avatar) in den vorbereiteten Abschnitt in Kap. 06 + Re-Build von Web-Buch & PDF in wenigen Minuten.
