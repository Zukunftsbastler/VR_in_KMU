// Eigenständige 2-seitige Executive Summary für den E-Mail-Versand
// Kompilierung: quarto typst compile Publikation/executive_summary.typ Publikation/VR-im-Mittelstand-Executive-Summary.pdf

#let navy = rgb("#102A43")
#let navy-mid = rgb("#243B53")
#let teal = rgb("#0F766E")
#let teal-soft = rgb("#F0FDFA")
#let slate = rgb("#486581")
#let light-bg = rgb("#F4F7FA")
#let border = rgb("#D9E2EC")
#let amber = rgb("#B45309")
#let amber-soft = rgb("#FFFBEB")

#set page(
  paper: "a4",
  margin: (x: 1.8cm, top: 1.6cm, bottom: 1.6cm),
  footer: context [
    #line(length: 100%, stroke: 0.5pt + border)
    #v(-4pt)
    #set text(size: 7.5pt, fill: slate)
    #grid(
      columns: (1fr, auto),
      gutter: 12pt,
      [#set par(justify: false); Albert · Grebe · Jatzke · Hochschule Flensburg · Gefördert durch LandSH (FKZ III 504-15449/2023) · CC BY-SA 4.0],
      [www.TillAlbert.de/vr-handbuch/ · Seite #counter(page).display() / 2],
    )
  ],
)

#set text(font: "Helvetica Neue", size: 9pt, fill: rgb("#1F2933"), lang: "de", hyphenate: true)
#set par(leading: 0.62em, justify: true)

// ── Kopfbanner Seite 1 ───────────────────────────────────────────────────────
#block(
  width: 100%,
  fill: navy,
  radius: 6pt,
  inset: (x: 16pt, y: 14pt),
)[
  #set text(fill: white)
  #text(size: 8pt, weight: "bold", fill: rgb("#5EEAD4"), tracking: 1.0pt)[FLENSBURGER HEFTE ZU UNTERNEHMERTUM UND MITTELSTAND · HEFT NR. 24 (ISSN 2196-3347) · EXECUTIVE SUMMARY]
  #v(3pt)
  #text(size: 17pt, weight: "bold")[VR im Mittelstand: Investieren oder abwarten?]
  #v(2pt)
  #text(size: 9.5pt, fill: rgb("#D9E2EC"))[Eine praxisorientierte Entscheidungshilfe für kleine und mittlere Unternehmen · Prof. Dr. Till Albert, Robin Grebe & Phillip Jatzke · Hochschule Flensburg (2026)]
]

#v(8pt)

// Kernaussage
#block(
  width: 100%,
  fill: teal-soft,
  stroke: (left: 3.5pt + teal, rest: 0.5pt + border),
  radius: (right: 4pt),
  inset: 10pt,
)[
  #text(weight: "bold", fill: navy)[Kernaussage auf einen Blick:] Virtual Reality (VR) ist heute #strong[kein allgemeiner Ersatz für Videokonferenzen oder Alltags-Meetings], sondern ein #strong[hochwirksames Spezialwerkzeug]. Betriebe mit klaren räumlichen, sicherheitskritischen oder visuellen Anwendungsfällen (Training, Design-Review, 360°-Kundenpräsentation) können bereits mit überschaubarem Budget (#strong[3.000–15.000 € Einstieg]) positiven Nutzen erzielen. Für Routine-Meetings oder den Einsatz ungesicherter Consumer-Headsets bei vertraulichen Daten gilt hingegen klar: #strong[abwarten oder andere Werkzeuge wählen].
]

#v(8pt)

#text(size: 11pt, weight: "bold", fill: navy)[1. Ampel-Bewertung: Wo sich VR im Mittelstand heute lohnt]
#v(4pt)

#set table(
  stroke: (x: none, y: 0.5pt + border),
  inset: (x: 6pt, y: 4.5pt),
  fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { white } else { rgb("#F8FAFC") },
)
#show table.cell: set par(justify: false)
#show table.cell.where(y: 0): set text(fill: white, weight: "bold", size: 8.2pt)

#table(
  columns: (27%, 18%, 17%, 38%),
  [Anwendungsfeld], [Empfehlung], [Einstieg], [Wann es sich für KMU lohnt],
  [*Sicherheits-, Maschinen- & Prozesstraining*], [#text(fill: teal, weight: "bold")[Jetzt pilotieren]], [5–30 T€ (SaaS)], [Hohes Unfallrisiko, teure Anlagenstillstände, häufiges Onboarding, Sprachbarrieren],
  [*Design-Reviews & Virtuelles Prototyping*], [#text(fill: teal, weight: "bold")[Jetzt pilotieren]], [5–25 T€], [Vorhandene 3D/CAD-Daten, teure Mock-ups, verteilte Kunden/Ingenieure],
  [*Kundenpräsentation & 360°-Showrooms*], [#text(fill: navy-mid, weight: "bold")[Selektiv sinnvoll]], [3–15 T€], [Maßgefertigte/große Produkte (Küchen, Bäder, Boote, Anlagen), weniger Reklamationen],
  [*Strategie- & Kreativ-Workshops (3–8 P.)*], [#text(fill: amber, weight: "bold")[Bei Bedarf testen]], [3–10 T€], [Räumlich verteilte Teams mit Fokus-Bedarf; VR *ergänzt* Video-Calls],
  [*Routine- & Status-Meetings*], [#text(fill: rgb("#B91C1C"), weight: "bold")[Abwarten / Nein]], [—], [Rüstzeit, fehlende Mimik und Hardware-Hürde überwiegen den Nutzen],
  [*Vertrauliche Beratung auf Meta Quest*], [#text(fill: rgb("#B91C1C"), weight: "bold")[Nicht empfohlen]], [—], [US-Cloud-/Biometrie-Risiken kollidieren mit DSGVO & § 203 StGB → Alternativen nutzen],
)

#v(6pt)
#text(size: 11pt, weight: "bold", fill: navy)[2. Zentrale Befunde aus unserer Forschung an der Hochschule Flensburg]
#v(4pt)

#grid(
  columns: (1fr, 1fr),
  gutter: 10pt,
  block(fill: light-bg, radius: 4pt, inset: 9pt, stroke: 0.5pt + border)[
    #text(weight: "bold", fill: navy)[VR-Verhandlungsworkshop (Workshop I, n = 15)] \
    #set text(size: 8.4pt)
    • Sehr hoher Erlebniswert (*UEQ-S ∅ 6,18/7*; Neuheitswert 6,67), aber klarer Bedien-Engpass bei der Übersichtlichkeit (∅ 4,93, SD 1,79). \
    • #strong[28 % der 102 Interviewaussagen] betreffen tiefe Immersion; spontane Gestik und Blickzuwendung auch bei getrennten Räumen. \
    • #strong[Motion Sickness bei 36 %] (5 von 14 auswertbaren Post-Messungen; 9 bzw. 64 % beschwerdefrei), inkl. Extremfall (FMS = 20), der erst nach Ende gemeldet wurde → proaktive Check-ins & 2D-Fallback sind Pflicht!
  ],
  block(fill: light-bg, radius: 4pt, inset: 9pt, stroke: 0.5pt + border)[
    #text(weight: "bold", fill: navy)[Ehrliche Negativbefunde & Alternativen] \
    #set text(size: 8.4pt)
    • #strong[Smartphone-LiDAR (iPhone 15 Pro):] Direkter Scan-to-Mesh-Workflow ist *nicht* professionell nutzbar (Detailverlust, Löcher, Glas-Fehler). #strong[Aber:] Als Tiefengerüst + #strong[3D Gaussian Splatting (3DGS)] entsteht 2026 eine echte Alternative. \
    • #strong[360°-Fotografie (Bootsinspektion):] Sofort produktiv für Zustandsdokus & Rundgänge. \
    • #strong[Gestentest (N = 12, 45 Gesten):] 0 % Fehlerquote selbst mit Minimal-Avataren (Kopf + Hände). \
    • #strong[Consumer-EEG (Muse S):] Ungeeignet für Stressmessungen im Betrieb.
  ],
)

#pagebreak()

// ── Seite 2: Datenschutz, ROI & 5 Goldene Regeln ────────────────────────────
#text(size: 11pt, weight: "bold", fill: navy)[3. Datenschutz & Plattformwahl: Kein VR-Verbot, sondern eine Hardware-Frage]
#v(4pt)

VR-Headsets verarbeiten hochsensible biometrische Signale (Bewegung, Stimme, ggf. Eye-Tracking) und scannen reale Räume. Nicht VR als Technologie ist problematisch, sondern werbefinanzierte Consumer-Ökosysteme mit US-Cloud-Zwang. Die folgende Übersicht hilft bei der rechtssicheren Einordnung:

#v(4pt)
#table(
  columns: (24%, 26%, 50%),
  [Schutzbedarf], [Typischer KMU-Kontext], [Empfohlene Hardware & Plattform],
  [*Stufe 1 · Niedrig*], [Anonyme Demos, Forschung, erste Tests ohne Echtdaten], [Standard-Standalone-Headsets (z. B. Meta Quest 3/3S ohne Echtdaten), kostenlose Demonstratoren am MDZ SH],
  [*Stufe 2 · Enterprise*], [Allgemeines Training, verteilte Meetings, B2B-Vertrieb], [*HTC Vive Focus Vision* (Enterprise MDM), *RAUM* (DE, DSGVO-fokussiert), *Arthur One* (DE), *Glue* (EU), selbst gehostetes WebXR],
  [*Stufe 3 · Höchstschutz*], [Berufsgeheimnis (§ 203 StGB, § 30 AO, § 43a BRAO), F&E-CAD, Pflege/Medizin], [*Varjo XR-4* (EU/Finnland, offline), lokales *PCVR (OpenXR)* ohne Cloud, eigenes DE/EU-WebXR. *§ 203 Abs. 4 StGB & ULD SH prüfen!*],
)

#v(4pt)
#block(
  width: 100%,
  fill: amber-soft,
  stroke: (left: 3pt + amber, rest: 0.5pt + border),
  radius: (right: 4pt),
  inset: 8pt,
)[
  #set text(size: 8.5pt)
  #text(weight: "bold", fill: amber)[Betriebsrat (§ 87 Abs. 1 Nr. 6 BetrVG) & Hygiene:] Bereits die *objektive Eignung* zur Leistungs- oder Verhaltenskontrolle löst Mitbestimmung aus — bestehende IT-Rahmenvereinbarungen vorab prüfen und Eye-Tracking/Aufzeichnungen deaktiviert lassen. Für geteilte Headsets sind abwischbare PU-/Silikon-Polster und alkoholfreie Desinfektion bzw. UV-C-Boxen Pflicht.
]

#v(8pt)
#text(size: 11pt, weight: "bold", fill: navy)[4. Fünf goldene Regeln für Ihren risikoarmen Einstieg]
#v(4pt)

#grid(
  columns: (1fr, 1fr),
  gutter: 10pt,
  [
    #set text(size: 8.6pt)
    *1. Engpass vor Technologie:* Starten Sie bei einem konkreten Problem (z. B. teure Mock-ups, lange Einarbeitung, Reisekosten) — nicht beim Wunsch nach „VR-Image“. \
    #v(4pt)
    *2. Kostenlos testen vor dem Kauf:* Nutzen Sie Demonstratoren des *Mittelstand-Digital Zentrums Schleswig-Holstein (MDZ SH)* oder Hochschulkooperationen. \
    #v(4pt)
    *3. Klein starten & hart evaluieren:* Pilot mit 2–4 Headsets, 3–6 Monaten Laufzeit, offenen Standards (*OpenXR / WebXR / glTF*) und klarer Go/No-Go-Prüfung.
  ],
  [
    #set text(size: 8.6pt)
    *4. Datenschutz & Menschen ab Tag 1 mitdenken:* Hardware nach Schutzbedarf wählen, mit *Early Adopters* starten, 15–20 Min. Onboarding und 2D-Fallback einplanen. \
    #v(4pt)
    *5. Alternativen & Verbünde nutzen:* Für kleine Betriebe (< 20 MA) rechnen sich 360°-Touren, schlüsselfertige Branchen-Apps, *VR-as-a-Service* oder Verbund-Trainings deutlich schneller als Eigenentwicklungen (Break-even oft in 12–18 Monaten).
  ],
)

#v(8pt)
#text(size: 11pt, weight: "bold", fill: navy)[5. Ausblick & Vollständige Ausgabe]
#v(4pt)

#block(
  width: 100%,
  fill: light-bg,
  stroke: 0.6pt + border,
  radius: 5pt,
  inset: 10pt,
)[
  #grid(
    columns: (72%, 28%),
    gutter: 10pt,
    [
      #set text(size: 8.6pt)
      *Das vollständige Handbuch (10 Kapitel, Workshop-Dokumentation, Spieltheorie & 4 Praxis-Anhänge)* enthält das komplette 7-Domänen-Framework, realistische ROI-Tabellen (Kleinbetrieb & Industrie), über 15 belegte Praxisfälle aus Norddeutschland, das gewichtete Eignungs-Scoring, Branchen-Checklisten sowie alle regionalen SH-Anlaufstellen (MDZ SH, WTSH, IB.SH, ULD SH, Interreg).
      #v(4pt)
      *Aktueller Stand:* Die Auswertung des abschließenden Folge-Workshops zum Einsatz eines *lokalen KI-Voice-Avatars* (Apple Silicon / MLX, ohne Cloud-API) wird zeitnah in Kap. 6 ergänzt.
    ],
    align(center + horizon)[
      #block(fill: navy, radius: 5pt, inset: 8pt, width: 100%)[
        #set text(fill: white, size: 8.2pt)
        *Online & PDF kostenlos:* \
        #v(3pt)
        #text(fill: rgb("#5EEAD4"), weight: "bold", size: 8.5pt)[tillalbert.de/vr-handbuch] \
        #v(3pt)
        Kontakt: \
        till.albert\@hs-flensburg.de
      ]
    ],
  )
]
