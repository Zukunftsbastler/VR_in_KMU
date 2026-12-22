#!/usr/bin/env python3
"""
Erzeugt fünf druckfähige Prinzip-Grafiken (300 DPI PNG + Vektor-SVG) für die
Beiträge von Prof. Dr. Till Albert im JZF-Tätigkeitsbericht 2026 und legt sie
direkt in den passenden Unterordnern für Kerstins NextCloud ab.
"""

from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_cache_jzf2026")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT_BASE = ROOT / "Publikation" / "Taetigkeitsbericht2026" / "NextCloud_Bildpaket_Vorschlag"

# Einheitliche JZF / Hochschule-Flensburg Nordic-Editorial-Palette
NAVY       = "#102A43"
NAVY_MID   = "#243B53"
SLATE      = "#486581"
MUTED      = "#829AB1"
LIGHT_BG   = "#F4F7FA"
BORDER     = "#D9E2EC"
TEAL       = "#0F766E"
TEAL_SOFT  = "#E6FFFA"
BLUE       = "#1D4ED8"
BLUE_SOFT  = "#EFF6FF"
AMBER      = "#B45309"
AMBER_SOFT = "#FFFBEB"
RED        = "#B91C1C"
RED_SOFT   = "#FEF2F2"
WHITE      = "#FFFFFF"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "DejaVu Sans", "Arial"],
    "text.color": NAVY,
    "svg.fonttype": "path",
})


def save_both(fig, folder: str, stem: str):
    d = OUT_BASE / folder
    d.mkdir(parents=True, exist_ok=True)
    svg_p = d / f"{stem}.svg"
    png_p = d / f"{stem}.png"
    fig.savefig(svg_p, format="svg", bbox_inches="tight", pad_inches=0.18, facecolor=WHITE)
    fig.savefig(png_p, format="png", dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor=WHITE)
    plt.close(fig)
    print(f"✓ {folder}/{stem}.png ({png_p.stat().st_size // 1024} KB) + .svg")


def box(ax, x, y, w, h, title, body="", *, fc=WHITE, ec=NAVY, tc=NAVY, bc=SLATE,
        tfs=9.5, bfs=8.0, lw=1.5, ty=0.72, by=0.32, r=0.14):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={r}",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(p)
    if body:
        ax.text(x + w / 2, y + h * ty, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=tc, zorder=4, linespacing=1.2)
        ax.text(x + w / 2, y + h * by, body, ha="center", va="center",
                fontsize=bfs, color=bc, zorder=4, linespacing=1.32)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=tc, zorder=4, linespacing=1.25)


def arrow(ax, p1, p2, col=SLATE, lw=1.7, style="-|>", rad=0.0, ls="-"):
    a = FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={rad}",
                        arrowstyle=style, mutation_scale=13,
                        color=col, linewidth=lw, linestyle=ls, zorder=4)
    ax.add_patch(a)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Ordner 01_VR_Leitfaden: Prinzip-Übersicht des Projekts VR-Leitfaden
# ─────────────────────────────────────────────────────────────────────────────
def fig_vr_leitfaden_prinzip():
    fig, ax = plt.subplots(figsize=(12.0, 6.2))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(0.2, 6.45, "Projekt VR-Leitfaden (2024–2026): Investieren oder abwarten?",
            fontsize=14.2, fontweight="bold", color=NAVY)
    ax.text(0.2, 6.10, "Entscheidungsprinzip aus drei Jahren Forschung am Jackstädt-Zentrum Flensburg (Flensburger Hefte Nr. 24)",
            fontsize=8.8, color=SLATE)

    # Schritt 0: K.o.-Prüffilter
    box(ax, 0.2, 3.35, 2.55, 2.35, "Schritt 0\nDSGVO- & K.o.-Filter",
        "Vertrauliche Daten oder\nBerufsgeheimnis (§ 203)?\n\n• Keine US-Consumer-Cloud\n• Lokale/EU-Alternativen\n  vorab prüfen",
        fc=RED_SOFT, ec=RED, tc=RED, bc=NAVY, tfs=9.2, bfs=7.7, ty=0.82, by=0.35, lw=1.7)

    # Mitte: 2x2 Praxiskompass
    box(ax, 3.25, 4.60, 4.55, 1.10, "Hier lohnt sich VR heute schon",
        "Sicherheits- & Techniktraining · 3D-Design-Reviews\n360°-Inspektionen · KI-Verhandlungssimulationen",
        fc=TEAL_SOFT, ec=TEAL, tc=TEAL, bc=NAVY, tfs=9.3, bfs=7.9, ty=0.72, by=0.28, lw=1.7)

    box(ax, 3.25, 3.35, 4.55, 1.05, "Hier bleiben 2D-Tools überlegen",
        "Routine- & Statusmeetings · vertrauliche Gespräche\nauf Consumer-Hardware · reine Image-Projekte",
        fc=AMBER_SOFT, ec=AMBER, tc=AMBER, bc=NAVY, tfs=9.3, bfs=7.9, ty=0.72, by=0.28, lw=1.5)

    # Rechts: Empirische Basis & Leitmotiv
    box(ax, 8.30, 3.35, 3.90, 2.35, "Eigene Empirie (n = 26)",
        "• Workshop I (2025, n = 15):\n  Menschlicher Prinzipal in Unity-VR\n• Workshop II (2026, n = 11):\n  KI-Sprachavatar (OpenAI Realtime)\n• 233 ausgewertete Aussagen\n• Ehrliche Negativbefunde (LiDAR, EEG)",
        fc=BLUE_SOFT, ec=BLUE, tc=NAVY, bc=NAVY_MID, tfs=9.2, bfs=7.6, ty=0.86, by=0.40, lw=1.6)

    # Pfeile oben
    arrow(ax, (2.78, 5.10), (3.22, 5.10), col=TEAL, lw=1.8)
    arrow(ax, (2.78, 3.90), (3.22, 3.90), col=AMBER, lw=1.8)
    arrow(ax, (7.83, 4.52), (8.27, 4.52), col=NAVY, lw=1.7, style="<|-|>")

    # Untere Säule 1: Hardware-Leitmotiv
    box(ax, 0.2, 1.35, 5.85, 1.55, "Leitmotiv: Bezahlbare Hardware für lokale Datenhoheit",
        "Systematisch getestet auf im Mittelstand verbreiteten Geräten (iPhone, Quest, Pico,\nInsta360, Mac Studio): Wo gelingt lokale Ausführung ohne Cloud-Abhängigkeit?\nErgebnis: Zweigleisige Architektur (Cloud für Training, On-Premise für Echtdaten).",
        fc=LIGHT_BG, ec=SLATE, tc=NAVY, bc=SLATE, tfs=9.0, bfs=7.7, ty=0.78, by=0.33, lw=1.4)

    # Untere Säule 2: Transferergebnis
    box(ax, 6.35, 1.35, 5.85, 1.55, "Ergebnis: Praxishandbuch „VR im Mittelstand“ (Heft Nr. 24)",
        "• Sieben-Domänen-Framework & gewichtetes Eignungs-Scoring\n• Realistische TCO-/ROI-Szenarien (auch für Kleinbetriebe unter 20 MA)\n• Frei zugänglich unter CC BY-SA 4.0: www.TillAlbert.de/vr-handbuch/",
        fc=NAVY, ec=NAVY, tc=WHITE, bc="#D9E2EC", tfs=9.0, bfs=7.7, ty=0.78, by=0.34, lw=1.6)

    arrow(ax, (5.5, 3.32), (3.1, 2.93), col=SLATE, lw=1.5)
    arrow(ax, (10.2, 3.32), (9.3, 2.93), col=NAVY, lw=1.5)

    ax.text(0.2, 0.72, "Gefördert durch das Land Schleswig-Holstein (FKZ III 504-15449/2023) · Prof. Dr. Till Albert, Robin Grebe & Phillip Jatzke",
            fontsize=8.0, color=SLATE, style="italic")
    save_both(fig, "01_VR_Leitfaden", "prinzip_vr_entscheidung_kmu")


# ─────────────────────────────────────────────────────────────────────────────
# 2. Ordner 02_Jugend_Forscht_2026: Zwei prämierte KI-Architekturen
# ─────────────────────────────────────────────────────────────────────────────
def fig_jugend_forscht_prinzip():
    fig, ax = plt.subplots(figsize=(12.0, 6.3))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(0.2, 6.45, "Jugend forscht 2026 (Flensburg): Zwei prämierte KI-Systemarchitekturen",
            fontsize=14.0, fontweight="bold", color=NAVY)
    ax.text(0.2, 6.10, "Juryarbeit und Projektbetreuung im Fachgebiet Mathematik/Informatik (1. und 2. Preis im Regionalwettbewerb)",
            fontsize=8.8, color=SLATE)

    # Oberer Block: 1. Preis Tennis-KI
    bg1 = FancyBboxPatch((0.2, 3.25), 12.0, 2.50, boxstyle="round,pad=0.02,rounding_size=0.16",
                         facecolor=TEAL_SOFT, edgecolor=TEAL, linewidth=1.6, zorder=1)
    ax.add_patch(bg1)
    ax.text(0.45, 5.45, "1. PREIS · „Tennisanalyse mit KI“", fontsize=10.6, fontweight="bold", color=TEAL, zorder=4)
    ax.text(12.0, 5.45, "Ahmad Milad Karimyar & Christoph Julius Robertus", ha="right", fontsize=8.5, color=NAVY_MID, zorder=4)

    s1 = [
        ("1 · Wearable-Sensorik", "Armband mit IMU-Sensoren\nAbtastrate 100 Hz am\nHandgelenk im Spielbetrieb", WHITE),
        ("2 · Signalverarbeitung", "Filterung & 300-ms-Fenster\nStatistische Merkmale\n(RMS, MAV) + Rohdaten", WHITE),
        ("3 · Deep Learning", "Neuronales Netz (CNN)\nin TensorFlow / Keras\nTrainings-/Test-Validierung", NAVY),
        ("4 · Multi-Label-Ausgabe", "Gleichzeitige Erkennung:\nSchlagart · Griff · Tempo\n(> 80 % Offline-Genauigkeit)", WHITE),
    ]
    w, gap, x0 = 2.68, 0.28, 0.42
    for i, (t, b, fc) in enumerate(s1):
        x = x0 + i * (w + gap)
        tc = WHITE if fc == NAVY else NAVY
        bc = "#D9E2EC" if fc == NAVY else SLATE
        box(ax, x, 3.55, w, 1.55, t, b, fc=fc, ec=TEAL if fc != NAVY else NAVY, tc=tc, bc=bc, tfs=8.8, bfs=7.6, ty=0.78, by=0.35)
        if i < 3:
            arrow(ax, (x + w + 0.03, 4.32), (x + w + gap - 0.03, 4.32), col=TEAL, lw=1.8)

    # Unterer Block: 2. Preis Self-healing networks
    bg2 = FancyBboxPatch((0.2, 0.45), 12.0, 2.50, boxstyle="round,pad=0.02,rounding_size=0.16",
                         facecolor=BLUE_SOFT, edgecolor=BLUE, linewidth=1.6, zorder=1)
    ax.add_patch(bg2)
    ax.text(0.45, 2.65, "2. PREIS · „Self-healing networks with AI implementation“", fontsize=10.6, fontweight="bold", color=BLUE, zorder=4)
    ax.text(12.0, 2.65, "Magnus Heinrich (Stiftung Louisenlund)", ha="right", fontsize=8.5, color=NAVY_MID, zorder=4)

    s2 = [
        ("Monitor", "Laufende Metriken aus\nIT-Infrastruktur & Servern\n(Prometheus)", WHITE),
        ("Analyze (KI)", "Unüberwachte Anomalie-\nerkennung ohne Fehlerdaten\n(Isolation Forest)", NAVY),
        ("Plan (RL-Konzept)", "Reinforcement Learning:\nAbwägung von Verfügbarkeit\nund Energieverbrauch", WHITE),
        ("Human-in-the-loop", "Sicherheits-Gate: Mensch\noder Regelwerk prüft\nkritische Eingriffe", AMBER_SOFT),
        ("Execute", "Automatisierte Anpassung\nund Selbstheilung im\nCluster (Kubernetes)", WHITE),
    ]
    w2, gap2, x02 = 2.10, 0.26, 0.42
    for i, (t, b, fc) in enumerate(s2):
        x = x02 + i * (w2 + gap2)
        tc = WHITE if fc == NAVY else (AMBER if fc == AMBER_SOFT else NAVY)
        bc = "#D9E2EC" if fc == NAVY else (NAVY if fc == AMBER_SOFT else SLATE)
        ec = AMBER if fc == AMBER_SOFT else (NAVY if fc == NAVY else BLUE)
        box(ax, x, 0.90, w2, 1.48, t, b, fc=fc, ec=ec, tc=tc, bc=bc, tfs=8.5, bfs=7.2, ty=0.80, by=0.35)
        if i < 4:
            arrow(ax, (x + w2 + 0.03, 1.64), (x + w2 + gap2 - 0.03, 1.64), col=BLUE, lw=1.7)

    # Rückkopplungspfeil MAPE-K unten (mit sauber freigestellter Beschriftung)
    arrow(ax, (10.9, 0.88), (1.45, 0.88), col=BLUE, lw=1.3, rad=-0.055, ls="--")
    ax.text(6.2, 0.61, "Kontinuierlicher MAPE-K-Regelkreis (Monitor · Analyze · Plan · Execute)",
            ha="center", va="center", fontsize=7.6, color=BLUE, style="italic",
            bbox=dict(boxstyle="round,pad=0.24", fc=BLUE_SOFT, ec="none"), zorder=6)

    save_both(fig, "02_Jugend_Forscht_2026", "prinzip_jugend_forscht_ki_projekte")


# ─────────────────────────────────────────────────────────────────────────────
# 3A. Ordner 03_KI_Lehre_und_TillAlbert_de: Zweistufige KI-Lehre (OHNE Prüfungsauswertung!)
# ─────────────────────────────────────────────────────────────────────────────
def fig_ki_lehre_prinzip():
    fig, ax = plt.subplots(figsize=(12.0, 5.8))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.4)
    ax.axis("off")

    ax.text(0.2, 6.05, "KI in der Hochschullehre: Zweistufiges Produktions- und Modulkonzept",
            fontsize=14.0, fontweight="bold", color=NAVY)
    ax.text(0.2, 5.70, "Strikte Trennung von zeitlosen Videoreihen (Stufe 1) und konkreten Lehrveranstaltungen (Stufe 2) nach dem Prinzip „Policies statt Prompts“",
            fontsize=8.5, color=SLATE)

    # Links: Lokale Pipeline (Sylabary)
    box(ax, 0.2, 1.45, 3.15, 3.90, "", fc=LIGHT_BG, ec=NAVY, lw=1.6)
    ax.text(1.775, 5.05, "Lokale Lehr-Werkstatt", ha="center", fontsize=9.8, fontweight="bold", color=NAVY)
    ax.text(1.775, 4.74, "(u. a. Werkzeug Sylabary)", ha="center", fontsize=8.0, color=SLATE)
    box(ax, 0.42, 3.72, 2.71, 0.78, "Thema & Zielgruppe", "Feste didaktische & visuelle\nPolicies statt Einzel-Prompts", fc=WHITE, ec=BLUE, tfs=8.5, bfs=7.3)
    box(ax, 0.42, 2.72, 2.71, 0.78, "KI-Medienproduktion", "Folien, Sprechtexte sowie\nAvatar- und Sprachvideos", fc=BLUE_SOFT, ec=BLUE, tfs=8.5, bfs=7.3)
    box(ax, 0.42, 1.72, 2.71, 0.78, "Ohne Studio-Hürde", "Neue KI-Themen jederzeit\naktuell nachpflegbar", fc=TEAL_SOFT, ec=TEAL, tc=TEAL, bc=NAVY, tfs=8.5, bfs=7.3)

    # Mitte: Stufe 1 (Zeitlose Videoreihen)
    box(ax, 3.95, 1.45, 3.85, 3.90, "", fc=TEAL_SOFT, ec=TEAL, lw=1.8)
    ax.text(5.875, 5.05, "Stufe 1 · Zeitlose Videoreihen", ha="center", fontsize=9.8, fontweight="bold", color=TEAL)
    ax.text(5.875, 4.74, "(wiederverwendbar ohne Semesterbindung)", ha="center", fontsize=7.9, color=NAVY_MID)
    reihen = [
        ("Digitale Wirtschaft", "28 Theorie- & 21 Canvas-Videos"),
        ("Business Process Management", "Kernkonzepte & BPMN-Praxis"),
        ("Trustworthy AI", "Ethik, Transparenz & Regulierung"),
        ("KI-Agenten im Unternehmen", "9 neue Einheiten (2026)"),
    ]
    for i, (t, b) in enumerate(reihen):
        y = 3.88 - i * 0.74
        box(ax, 4.18, y, 3.39, 0.62, t, b, fc=WHITE, ec=TEAL, tfs=8.4, bfs=7.2, ty=0.68, by=0.26, lw=1.2)

    # Rechts: Stufe 2 (Fünf Lehrveranstaltungen)
    box(ax, 8.40, 1.45, 3.80, 3.90, "", fc=NAVY, ec=NAVY, lw=1.8)
    ax.text(10.30, 5.05, "Stufe 2 · Fünf Hochschulmodule", ha="center", fontsize=9.8, fontweight="bold", color=WHITE)
    ax.text(10.30, 4.74, "(Fallstudie, Übung & KI-Nutzungsordnung)", ha="center", fontsize=7.9, color="#D9E2EC")
    module = [
        "Digitale Wirtschaft (B. A. BWL)",
        "Business Process Mgmt. (B. Sc. WInf)",
        "Betriebl. Informationsverarb. (B. A.)",
        "Informationsmanagement (M. Sc. eHealth)",
        "Trustworthy AI (M. Sc. Entrep. AI)",
    ]
    for i, m in enumerate(module):
        y = 4.00 - i * 0.58
        box(ax, 8.62, y, 3.36, 0.46, m, fc="#243B53", ec="#5EEAD4", tc=WHITE, tfs=8.0, lw=1.0, r=0.10)

    arrow(ax, (3.38, 3.40), (3.92, 3.40), col=NAVY, lw=2.0)
    arrow(ax, (7.83, 3.40), (8.37, 3.40), col=TEAL, lw=2.0)

    # Fußbalken: Didaktischer Effekt
    box(ax, 0.2, 0.25, 12.0, 0.88,
        "Didaktischer Effekt im Inverted Classroom",
        "Wissensvermittlung erfolgt flexibel über aktuelle Kurzvideos; die Präsenzzeit im Hörsaal wird für Diskussion, Fallstudien und reflektierte Anwendung genutzt.",
        fc=AMBER_SOFT, ec=AMBER, tc=AMBER, bc=NAVY, tfs=8.8, bfs=7.8, ty=0.70, by=0.28, lw=1.3)

    save_both(fig, "03_KI_Lehre_und_TillAlbert_de", "prinzip_ki_lehre_zweistufig")


# ─────────────────────────────────────────────────────────────────────────────
# 3B. Ordner 03_KI_Lehre_und_TillAlbert_de: Offene KI-Experimente (Flensburg Zeitsprung & TillAlbert.de)
# ─────────────────────────────────────────────────────────────────────────────
def fig_offene_ki_experimente():
    fig, ax = plt.subplots(figsize=(12.0, 5.4))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.0)
    ax.axis("off")

    ax.text(0.2, 5.65, "Wissenstransfer auf www.TillAlbert.de: Offene Daten & spielbare KI-Experimente",
            fontsize=13.8, fontweight="bold", color=NAVY)
    ax.text(0.2, 5.30, "Wie konkrete Browser-Prototypen (z. B. „Flensburg Zeitsprung“) Stärken und Grenzen aktueller KI-Modelle transparent machen",
            fontsize=8.6, color=SLATE)

    cols = [
        ("1 · Offene Quellen", "Regionale Verwaltungs-\nund Kulturdaten",
         "• 3D-Gebäudemodelle\n• Kataster & Denkmalliste\n• Historische Stadtpläne\n  (Flensburg 1825)\n• Hochschul- & Lehrkontext", LIGHT_BG, NAVY),
        ("2 · KI-Verarbeitung", "Modellvergleich über\nGenerationen (2025/26)",
         "• Dokumentierte Modellketten\n• Iteratives Bauen & Prüfen\n• Menschliche Ortskenntnis\n  als Korrektiv\n• Transparente Fehlergrenzen", BLUE_SOFT, BLUE),
        ("3 · Quellen-Transparenz", "Nachvollziehbarkeit statt\nKI-Blackbox",
         "Jede historische Angabe\nträgt Herkunft und Status:\n• Belegt (Primärquelle)\n• Vermutet (eingeordnet)\n• Vom Nachbarhaus abgeleitet", AMBER_SOFT, AMBER),
        ("4 · Offener Transfer", "Erlebbar im Browser\n(ohne Tracking)",
         "• „Flensburg Zeitsprung“\n  (Altstadt 1825 als Spiel)\n• 10 offene KI-Experimente\n• FutureForge & Sylabary\n• Podcast „Project Ludos“", TEAL_SOFT, TEAL),
    ]
    w, gap, x0 = 2.80, 0.26, 0.20
    for i, (t, sub, b, bg, col) in enumerate(cols):
        x = x0 + i * (w + gap)
        box(ax, x, 3.85, w, 1.05, t, sub, fc=col, ec=col, tc=WHITE, bc="#E2E8F0", tfs=9.0, bfs=7.6, ty=0.68, by=0.25)
        p = FancyBboxPatch((x, 1.15), w, 2.58, boxstyle="round,pad=0.02,rounding_size=0.12",
                           facecolor=bg, edgecolor=col, linewidth=1.3, zorder=2)
        ax.add_patch(p)
        ax.text(x + 0.14, 3.55, b, ha="left", va="top", fontsize=7.9, color=NAVY, linespacing=1.52, zorder=4)
        if i < 3:
            arrow(ax, (x + w + 0.03, 4.37), (x + w + gap - 0.03, 4.37), col=SLATE, lw=1.7)

    box(ax, 0.2, 0.22, 12.0, 0.68,
        "100 % statisch, datensparsam und frei zugänglich: www.TillAlbert.de · digitalcityflensburg.netlify.app",
        fc=NAVY, ec=NAVY, tc="#5EEAD4", tfs=8.8, r=0.10)

    save_both(fig, "03_KI_Lehre_und_TillAlbert_de", "prinzip_offene_ki_experimente")


# ─────────────────────────────────────────────────────────────────────────────
# 4. Ordner 04_Nordischer_Abend_2026: Deutsch-dänisches KI-Dreieck
# ─────────────────────────────────────────────────────────────────────────────
def fig_nordischer_abend_prinzip():
    fig, ax = plt.subplots(figsize=(12.0, 5.6))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(0.2, 5.85, "14. Nordischer Abend für Wissenschaft und Wirtschaft 2026",
            fontsize=14.2, fontweight="bold", color=NAVY)
    ax.text(0.2, 5.50, "„Künstliche Intelligenz verbindet: Innovationen für die deutsch-dänische Grenzregion“ · 19. November 2026, Strandhotel Glücksburg",
            fontsize=8.6, color=SLATE)

    # Obere Leiste: 4 Veranstalter
    box(ax, 0.2, 4.55, 12.0, 0.68,
        "Gemeinsame Initiative:  Hochschule Flensburg  ·  Syddansk Universitet (SDU)  ·  IHK Flensburg  ·  Arbeitgeberverband Flensburg, Schleswig, Eckernförde e. V.",
        fc=LIGHT_BG, ec=BORDER, tc=NAVY_MID, tfs=8.4, r=0.10)

    # Drei Impuls-Säulen
    pillars = [
        ("Impuls 1 · Industrie & Vision", "Jørgen Mads Clausen\n(Chairman em., Danfoss)",
         "Perspektive aus der dänischen\nIndustrie: KI und Robotik als\nTreiber der Wettbewerbsfähigkeit", NAVY, WHITE, "#D9E2EC"),
        ("Impuls 2 · Robotik-Forschung", "Prof. Dr. Annina Neumann\n(Hochschule Flensburg)",
         "Projekt „RobOdin“: Humanoide\nRoboterplattform für Industrie,\nMensch-Maschine-Kooperation\nund Arbeitsschutz", TEAL, WHITE, "#CCFBF1"),
        ("Impuls 3 · Pflege & Praxis", "Christina Bober\n(soventec GmbH)",
         "Projekt „Care-AI“: KI-Assistentin\n„Claire“ zur konkreten Entlastung\nvon Pflegekräften und mehr\nZeit für Menschen", BLUE, WHITE, "#DBEAFE"),
    ]
    w, gap, x0 = 3.78, 0.33, 0.20
    for i, (t, speaker, body, col, tc, bc) in enumerate(pillars):
        x = x0 + i * (w + gap)
        box(ax, x, 3.25, w, 1.00, t, speaker, fc=col, ec=col, tc=tc, bc=bc, tfs=8.9, bfs=7.8, ty=0.73, by=0.28)
        box(ax, x, 1.85, w, 1.32, body, fc=WHITE, ec=col, tc=NAVY, tfs=7.9, lw=1.3)
        arrow(ax, (x + w / 2, 1.83), (x + w / 2, 1.32), col=col, lw=1.8)

    # Unten: Podiumsdiskussion (Moderation Prof. Dr. Till Albert)
    box(ax, 0.2, 0.25, 12.0, 1.04,
        "Abschließende Podiumsdiskussion · Moderation: Prof. Dr. Till Albert (Hochschule Flensburg / JZF)",
        "„Wer arbeitet, wer pflegt? KI-Strategien für die Wirtschaft und Gesellschaft von morgen“\nVernetzung von Wissenschaft, Mittelstand, Politik und Gesellschaft über die deutsch-dänische Grenze hinweg",
        fc=AMBER_SOFT, ec=AMBER, tc=AMBER, bc=NAVY, tfs=9.3, bfs=8.0, ty=0.74, by=0.28, lw=1.7)

    save_both(fig, "04_Nordischer_Abend_2026", "prinzip_nordischer_abend_ki_grenzregion")


# ─────────────────────────────────────────────────────────────────────────────
# 5. Ordner 05_Vortraege_2026: Öffentlicher Wissenstransfer im Jahresverlauf
# ─────────────────────────────────────────────────────────────────────────────
def fig_vortraege_2026_prinzip():
    fig, ax = plt.subplots(figsize=(12.2, 5.9))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.4)
    ax.axis("off")

    ax.text(0.2, 6.02, "Wissenstransfer 2026: KI zwischen Forschung, Stadtgesellschaft und Mittelstand",
            fontsize=13.8, fontweight="bold", color=NAVY)
    ax.text(0.2, 5.66, "Vier öffentliche Vortrags- und Dialogformate mit regionalen Partnern (Flensburg & Glücksburg, Juni bis November 2026)",
            fontsize=8.6, color=SLATE)

    # Zeitstrahl-Linie hinter den Datums-Badges
    ax.plot([1.5, 11.1], [4.95, 4.95], color=BORDER, lw=2.4, zorder=1)

    talks = [
        ("30. Juni 2026", "Gelehrte Gläser",
         "Pizza Renate · Flensburg",
         "„Die Kunst der produktiven\nZeitverschwendung“",
         "• Reihe von EUF, HSFL,\n  DHSH & CIVU\n• Zielgruppe: Öffentlichkeit\n  & Stadtgesellschaft\n• Kern: Reflexion über KI,\n  Kreativität und Arbeit",
         TEAL, TEAL_SOFT),
        ("9. November 2026", "Rotary Club Flensburg",
         "Borgerforeningen · Flensburg",
         "„Eine Stadt aus offenen\nDaten“ (Flensburg 1825)",
         "• Zielgruppe: Regionale\n  Entscheider & Bürgerschaft\n• Live-Demo: Offene Daten\n  + KI (Zeitsprung 1825)\n• Kern: Bürger- und Orts-\n  kenntnis bleibt Prüfinstanz",
         BLUE, BLUE_SOFT),
        ("19. November 2026", "14. Nordischer Abend",
         "Strandhotel Glücksburg",
         "Moderation: „Wer arbeitet,\nwer pflegt?“",
         "• HSFL, SDU, IHK Flensburg\n  & Arbeitgeberverband\n• Zielgruppe: Wirtschaft,\n  Wissenschaft & Politik\n• Kern: KI in Industrie,\n  Robotik und Pflege (DE/DK)",
         NAVY, LIGHT_BG),
        ("23. November 2026", "Phänomenta Flensburg",
         "Flensburger Winterzeit",
         "„KI und Handwerk“\n(mit L. Messerschmidt-Lühr)",
         "• Rotary Club Flensburg;\n  u. a. mit Digitalminister\n  Dirk Schrödter\n• Ein Jahr echte Praxis bei\n  Malerei Ottens\n• Kern: Offene Daten &\n  echte Lernorte für KMU",
         AMBER, AMBER_SOFT),
    ]

    w, gap, x0 = 2.84, 0.28, 0.20
    for i, (datum, format_name, ort, titel, bullets, col, soft) in enumerate(talks):
        x = x0 + i * (w + gap)
        cx = x + w / 2

        # Datums-Badge auf dem Zeitstrahl
        box(ax, cx - 1.05, 4.70, 2.10, 0.50, datum, fc=col, ec=col, tc=WHITE, tfs=8.5, r=0.14)
        # Verbindungslinie nach unten zur Karte
        ax.plot([cx, cx], [4.70, 4.46], color=col, lw=1.6, zorder=2)

        # Kartenkopf
        box(ax, x, 3.60, w, 0.86, format_name, ort, fc=NAVY if col != NAVY else NAVY_MID,
            ec=col, tc=WHITE, bc="#D9E2EC", tfs=8.9, bfs=7.3, ty=0.66, by=0.26, lw=1.4)

        # Kartentext-Körper
        body_patch = FancyBboxPatch((x, 1.12), w, 2.38, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    facecolor=soft, edgecolor=col, linewidth=1.3, zorder=2)
        ax.add_patch(body_patch)
        ax.text(x + 0.14, 3.36, titel, ha="left", va="top", fontsize=8.0, fontweight="bold",
                color=col if col != AMBER else "#92400E", linespacing=1.28, zorder=4)
        ax.plot([x + 0.14, x + w - 0.14], [2.76, 2.76], color=col, lw=0.8, alpha=0.45, zorder=3)
        ax.text(x + 0.14, 2.66, bullets, ha="left", va="top", fontsize=7.45, color=NAVY,
                linespacing=1.42, zorder=4)

    # Verbindendes Transfer-Prinzip unten
    box(ax, 0.20, 0.20, 12.20, 0.72,
        "Transferprinzip: Wissenschaftliche Einordnung  +  funktionierende Prototypen  +  offener Dialog mit Praxis, Politik und Gesellschaft",
        fc=NAVY, ec=NAVY, tc="#5EEAD4", tfs=8.7, r=0.10)

    save_both(fig, "05_Vortraege_2026", "prinzip_vortraege_wissenstransfer_2026")


if __name__ == "__main__":
    fig_vr_leitfaden_prinzip()
    fig_jugend_forscht_prinzip()
    fig_ki_lehre_prinzip()
    fig_offene_ki_experimente()
    fig_nordischer_abend_prinzip()
    fig_vortraege_2026_prinzip()
    print("\n✅ Alle 6 Prinzip-Grafiken für den JZF-Tätigkeitsbericht 2026 erzeugt.")
