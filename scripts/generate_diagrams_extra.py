#!/usr/bin/env python3
"""
Erzeugt 13 zusätzliche Prozessdiagramme, Flussdiagramme und Prinzip-Skizzen
für das Handbuch „VR im Mittelstand“ im einheitlichen Nordic-Editorial-Design.
"""

import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_cache_vr_kmu")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Circle

ROOT = Path(__file__).resolve().parent.parent
CHARTS = ROOT / "Buch" / "assets" / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

NAVY       = "#102A43"
NAVY_MID   = "#243B53"
SLATE      = "#486581"
MUTED      = "#829AB1"
LIGHT_BG   = "#F4F7FA"
BORDER     = "#D9E2EC"
TEAL       = "#0F766E"
TEAL_MID   = "#14B8A6"
TEAL_SOFT  = "#CCFBF1"
BLUE_ACC   = "#2563EB"
BLUE_SOFT  = "#DBEAFE"
AMBER      = "#B45309"
AMBER_SOFT = "#FEF3C7"
RED_ACC    = "#B91C1C"
RED_SOFT   = "#FEE2E2"
WHITE      = "#FFFFFF"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "axes.edgecolor": BORDER,
    "text.color": NAVY,
    "svg.fonttype": "path",  # exakte Vektorpfade für 100 % identisches HTML + Typst PDF!
})


def save_svg(fig, name: str):
    svg_path = CHARTS / f"{name}.svg"
    png_path = CHARTS / f"{name}.png"
    fig.savefig(svg_path, format="svg", bbox_inches="tight", facecolor=WHITE)
    fig.savefig(png_path, format="png", dpi=180, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)
    print(f"✓ {svg_path.relative_to(ROOT)}")


def box(ax, x, y, w, h, title, body="", fc=WHITE, ec=NAVY, tc=NAVY, bc=SLATE,
        tfs=8.8, bfs=7.5, lw=1.4, r=0.14, title_y=0.68, body_y=0.30):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={r}",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(p)
    if body:
        ax.text(x + w / 2, y + h * title_y, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=tc, zorder=4, linespacing=1.2)
        ax.text(x + w / 2, y + h * body_y, body, ha="center", va="center",
                fontsize=bfs, color=bc, zorder=4, linespacing=1.28)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=tc, zorder=4, linespacing=1.25)


def arrow(ax, p1, p2, col=SLATE, lw=1.5, style="-|>", rad=0.0, ls="-"):
    a = FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={rad}",
                        arrowstyle=style, mutation_scale=12,
                        color=col, linewidth=lw, linestyle=ls, zorder=2)
    ax.add_patch(a)


# 1. Kap. 01 — Der 5-Fragen-Entscheidungsweg durch das Handbuch
def fig_kmu_entscheidungsweg():
    fig, ax = plt.subplots(figsize=(12.2, 3.6))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 3.9)
    ax.axis("off")

    ax.text(0.15, 3.58, "Der 5-Fragen-Entscheidungsweg durch dieses Handbuch",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 3.24, "Strukturierter Ablauf für KMU-Entscheider: von der ersten Bedarfsklärung bis zur Pilot-Entscheidung",
            fontsize=8.6, color=SLATE)

    steps = [
        ("1 · Relevanz", "Kap. 1 & 2", "Löst VR einen echten\nEngpass im Betrieb?", NAVY),
        ("2 · Anwendung", "Kap. 4", "Welcher Meeting-Typ\noder Prozess passt?", NAVY_MID),
        ("3 · Wirtschaftlichkeit", "Kap. 3", "Wann rechnet sich\ndie Investition (TCO)?", TEAL),
        ("4 · Mensch & Recht", "Kap. 7 & 8", "Akzeptanz, Hygiene,\nDSGVO & § 203 StGB", AMBER),
        ("5 · Umsetzung", "Kap. 10", "K.o.-Check, Scoring\n& 3–6 Mo. Pilotprojekt", "#0369A1"),
    ]
    w, gap, x0 = 2.22, 0.28, 0.16
    for i, (t, cap, b, col) in enumerate(steps):
        x = x0 + i * (w + gap)
        box(ax, x, 2.1, w, 0.82, t, cap, fc=col, ec=col, tc=WHITE, bc="#E2E8F0", tfs=8.6, bfs=7.6)
        box(ax, x, 0.45, w, 1.52, "", fc=LIGHT_BG, ec=BORDER, lw=1.1)
        ax.text(x + w / 2, 1.21, b, ha="center", va="center", fontsize=8.0, color=NAVY, linespacing=1.38, zorder=4)
        if i < len(steps) - 1:
            arrow(ax, (x + w + 0.03, 2.51), (x + w + gap - 0.03, 2.51), col=SLATE, lw=1.6)

    ax.text(6.3, 0.14, "Wissenschaftliche Absicherung & eigene Empirie aus Flensburg (Kap. 5, Kap. 6 & Workshop) fließen in jeden Prüfschritt ein.",
            ha="center", va="center", fontsize=8.1, color=SLATE, style="italic")
    save_svg(fig, "kmu_entscheidungsweg")


# 2. Kap. 02 — Zwei-Ebenen-Architektur des Frameworks (Reaktion auf Framework-Kritik)
def fig_framework_ebenen():
    fig, ax = plt.subplots(figsize=(12.2, 5.4))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.9)
    ax.axis("off")

    ax.text(0.15, 5.58, "Praxis-Architektur des Frameworks: Zwei Ebenen + vorgeschalteter K.o.-Filter",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 5.24, "Klare Trennung zwischen den 5 betrieblichen Prüffeldern für KMU und den 2 wissenschaftlichen Stützpfeilern",
            fontsize=8.6, color=SLATE)

    # Top K.o. Gate
    box(ax, 0.2, 4.05, 12.2, 0.92,
        "VORGESCHALTETER K.O.-PRÜFFILTER (vor jeder Budgetfreigabe · Kap. 8 & 10)",
        "Datenschutz & DSGVO  ·  Berufsgeheimnis (§ 203 StGB / § 30 AO)  ·  Arbeitssicherheit & Hygiene  ·  Mitbestimmung (§ 87 BetrVG)",
        fc=RED_SOFT, ec=RED_ACC, tc=RED_ACC, bc=NAVY, tfs=8.9, bfs=8.0, lw=1.6)

    # Level 1: 5 KMU Decision Domains
    outer1 = FancyBboxPatch((0.2, 1.85), 12.2, 1.82, boxstyle="round,pad=0.02,rounding_size=0.16",
                            facecolor="#F8FAFC", edgecolor=NAVY, linewidth=1.4, zorder=1)
    ax.add_patch(outer1)
    ax.text(0.42, 3.45, "EBENE 1 · FÜNF BETRIEBLICHE PRÜFFELDER (vom KMU selbst zu bewerten)",
            fontsize=8.5, fontweight="bold", color=NAVY)

    d5 = [
        ("1 · Nutzen (BN)", "TCO, ROI,\nBreak-Even\n(Kap. 3)", WHITE, NAVY),
        ("2 · Szenarien (VA)", "Meeting-Typ &\nAnwendungsfall\n(Kap. 4)", WHITE, NAVY),
        ("5 · Mensch (P)", "ATI, Sickness,\nOnboarding\n(Kap. 7)", WHITE, NAVY),
        ("6 · Technik (TI)", "Hardware, Netz,\nOpenXR/WebXR\n(Kap. 8)", WHITE, NAVY),
        ("7 · Trends (T)", "KI, 3DGS,\nZukunftssicherheit\n(Kap. 9)", WHITE, BLUE_ACC),
    ]
    w5, g5, x0 = 2.16, 0.24, 0.42
    for i, (t, b, fc, ec) in enumerate(d5):
        x = x0 + i * (w5 + g5)
        box(ax, x, 2.02, w5, 1.24, t, b, fc=fc, ec=ec, tc=NAVY, bc=SLATE, tfs=8.4, bfs=7.4, title_y=0.76, body_y=0.33)

    # Level 2: 2 Research Pillars
    outer2 = FancyBboxPatch((0.2, 0.2), 12.2, 1.28, boxstyle="round,pad=0.02,rounding_size=0.16",
                            facecolor=TEAL_SOFT, edgecolor=TEAL, linewidth=1.4, zorder=1)
    ax.add_patch(outer2)
    ax.text(0.42, 1.28, "EBENE 2 · ZWEI WISSENSCHAFTLICHE EVIDENZ-STÜTZPFEILER (vom Forschungsteam geliefert)",
            fontsize=8.5, fontweight="bold", color=TEAL)
    box(ax, 0.42, 0.34, 5.7, 0.78, "3 · Wissenschaftliche Basis (WB · Kap. 5)",
        "UTAUT/UTAUT2, Präsenztheorie, Metaanalysen & Hypothesen (H1–H18)",
        fc=WHITE, ec=TEAL, tc=NAVY, bc=SLATE, tfs=8.5, bfs=7.4)
    box(ax, 6.48, 0.34, 5.7, 0.78, "4 · Empirische Untersuchung (EU · Kap. 6 & Workshop)",
        "Workshop I (Nov/Dez 2025) · LiDAR/3DGS · 360°/Messe · Workshop II (Ende 2026)",
        fc=WHITE, ec=TEAL, tc=NAVY, bc=SLATE, tfs=8.4, bfs=7.0)

    # Arrows
    arrow(ax, (6.3, 4.05), (6.3, 3.69), col=RED_ACC, lw=1.8)
    arrow(ax, (3.27, 1.48), (3.27, 1.85), col=TEAL, lw=1.6)
    arrow(ax, (9.33, 1.48), (9.33, 1.85), col=TEAL, lw=1.6)
    save_svg(fig, "framework_entscheidung_vs_forschung")


# 3. Kap. 03 — Der VR-Kosten-Eisberg (TCO)
def fig_tco_eisberg():
    fig, ax = plt.subplots(figsize=(11.2, 5.4))
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(0.15, 5.88, "Prinzip-Skizze: Der VR-Kosten-Eisberg im Mittelstand (TCO)",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 5.54, "Warum die Anschaffung der VR-Brillen häufig nur 20–35 % der tatsächlichen 3-Jahres-Gesamtkosten ausmacht",
            fontsize=8.6, color=SLATE)

    # Water background below y=3.65
    water = FancyBboxPatch((0.15, 0.25), 11.7, 3.35, boxstyle="round,pad=0.0,rounding_size=0.12",
                           facecolor="#EFF6FF", edgecolor="none", zorder=0)
    ax.add_patch(water)
    ax.plot([0.15, 11.85], [3.60, 3.60], color=BLUE_ACC, linestyle="--", linewidth=1.6, zorder=2)
    ax.text(0.26, 3.84, "SICHTBAR:\nInitialkosten", fontsize=7.9, fontweight="bold", color=TEAL, va="bottom", linespacing=1.25)
    ax.text(0.26, 3.44, "VERDECKT:\nFolge- & Betriebskosten\n(unter der Oberfläche)", fontsize=7.7, fontweight="bold", color=NAVY_MID, va="top", linespacing=1.25)

    # Iceberg polygon (left-center)
    tip = Polygon([[2.65, 3.60], [3.65, 5.15], [4.65, 3.60]], closed=True,
                  facecolor=TEAL_SOFT, edgecolor=TEAL, linewidth=2.0, zorder=3)
    body = Polygon([[2.65, 3.60], [4.65, 3.60], [5.35, 2.20], [4.75, 0.55], [2.45, 0.55], [1.95, 2.25]],
                   closed=True, facecolor="#BFDBFE", edgecolor=NAVY, linewidth=2.0, zorder=3)
    ax.add_patch(body)
    ax.add_patch(tip)
    ax.text(3.65, 4.18, "~20–35 %\nHardware", ha="center", va="center", fontsize=9.2, fontweight="bold", color=NAVY, zorder=4)
    ax.text(3.65, 2.05, "~65–80 %\nSoftware, Content,\nBetrieb & Change", ha="center", va="center",
            fontsize=9.4, fontweight="bold", color=NAVY, zorder=4, linespacing=1.35)

    # Right callout cards
    box(ax, 6.2, 3.92, 5.45, 1.25, "1 · Sichtbare Erstanschaffung",
        "• VR-/MR-Headsets (Enterprise / PCVR)\n• Ggf. Workstation, Ladeschrank & Hygiene-Polster",
        fc=WHITE, ec=TEAL, tc=NAVY, bc=SLATE, tfs=8.8, bfs=7.8)
    arrow(ax, (4.35, 4.45), (6.18, 4.52), col=TEAL, lw=1.4)

    box(ax, 6.2, 2.45, 5.45, 1.02, "2 · Software, Lizenzen & 3D-Content-Pflege",
        "• SaaS-Abos / MDM · CAD-Konvertierung · laufende Content-Updates",
        fc=WHITE, ec=NAVY_MID, tc=NAVY, bc=SLATE, tfs=8.6, bfs=7.6)
    arrow(ax, (4.95, 2.95), (6.18, 2.95), col=NAVY_MID, lw=1.4)

    box(ax, 6.2, 1.38, 5.45, 0.92, "3 · IT-Infrastruktur, Datenschutz & Recht",
        "• Wi-Fi-6-VLAN · Datenschutzprüfung / AVV · ggf. Betriebsrat",
        fc=WHITE, ec=BLUE_ACC, tc=NAVY, bc=SLATE, tfs=8.6, bfs=7.6)
    arrow(ax, (5.15, 1.85), (6.18, 1.85), col=BLUE_ACC, lw=1.4)

    box(ax, 6.2, 0.35, 5.45, 0.90, "4 · Schulung, Onboarding & Hardware-Zyklus",
        "• 15–20 Min. Onboarding · interner Support · Ersatz nach ~3 Jahren",
        fc=AMBER_SOFT, ec=AMBER, tc=NAVY, bc=SLATE, tfs=8.6, bfs=7.6)
    arrow(ax, (4.80, 0.85), (6.18, 0.85), col=AMBER, lw=1.4)

    save_svg(fig, "tco_kostenstruktur")


# 4. Kap. 03 — ROI & Break-Even Kurvenvergleich (Szenario A vs. B)
def fig_roi_kurven():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4))
    fig.suptitle("Kumulierte Kosten vs. Nutzen (Break-Even-Verlauf in zwei KMU-Szenarien)",
                 fontsize=13, fontweight="bold", x=0.04, ha="left", y=1.02, color=NAVY)

    # Panel A: Klein-KMU (<20 MA)
    yrs_a = np.array([0, 1, 2, 3])
    cost_a = np.array([8.0, 8.0, 10.5, 13.0])
    ben_a  = np.array([0.0, 9.0, 22.5, 36.0])
    ax1.fill_between(yrs_a, cost_a, ben_a, where=(ben_a >= cost_a), color=TEAL_SOFT, alpha=0.65, interpolate=True)
    ax1.plot(yrs_a, cost_a, marker="o", color=RED_ACC, linewidth=2.2, label="Kumulierte Kosten (T€)")
    ax1.plot(yrs_a, ben_a, marker="s", color=TEAL, linewidth=2.4, label="Kumulierter Nutzen (T€)")
    ax1.axvline(0.89, color=AMBER, linestyle="--", linewidth=1.2)
    ax1.annotate("Break-Even\n~Monat 11–14", xy=(0.89, 8.0), xytext=(1.35, 3.0),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
                 fontsize=8.2, fontweight="bold", color=AMBER,
                 bbox=dict(boxstyle="round,pad=0.3", fc=AMBER_SOFT, ec=AMBER, lw=0.8))
    ax1.text(3.0, 36.0 + 1.8, "+23 T€\n(ROI +177 %)", ha="right", fontsize=8.3, fontweight="bold", color=TEAL)
    ax1.set_title("Szenario A: Kleinbetrieb (< 20 MA · 8 T€ Start)", fontsize=10.0, fontweight="bold", color=NAVY, pad=10)
    ax1.set_xticks([0, 1, 2, 3])
    ax1.set_xticklabels(["Start", "Jahr 1", "Jahr 2", "Jahr 3"], fontsize=8.8)
    ax1.set_ylabel("Kumuliert in Tausend Euro (T€)", fontsize=8.8, color=SLATE)
    ax1.set_ylim(0, 44)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", linestyle="--", alpha=0.4, color=MUTED)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.2)

    # Panel B: Industrie-KMU (50–250 MA)
    yrs_b = np.array([0, 1, 3, 5])
    cost_b = np.array([150, 150, 225, 330])
    ben_b  = np.array([0, 160, 610, 1210])
    ax2.fill_between(yrs_b, cost_b, ben_b, where=(ben_b >= cost_b), color=TEAL_SOFT, alpha=0.65, interpolate=True)
    ax2.plot(yrs_b, cost_b, marker="o", color=RED_ACC, linewidth=2.2, label="Kumulierte Kosten (T€)")
    ax2.plot(yrs_b, ben_b, marker="s", color=NAVY, linewidth=2.4, label="Kumulierter Nutzen (T€)")
    ax2.axvline(0.94, color=AMBER, linestyle="--", linewidth=1.2)
    ax2.annotate("Break-Even\n~Monat 12–18", xy=(0.94, 150), xytext=(1.7, 65),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
                 fontsize=8.2, fontweight="bold", color=AMBER,
                 bbox=dict(boxstyle="round,pad=0.3", fc=AMBER_SOFT, ec=AMBER, lw=0.8))
    ax2.text(5.0, 1210 + 45, "+880 T€\n(ROI +267 %)", ha="right", fontsize=8.3, fontweight="bold", color=NAVY)
    ax2.set_title("Szenario B: Industrie-KMU (50–250 MA · 150 T€ Start)", fontsize=10.0, fontweight="bold", color=NAVY, pad=10)
    ax2.set_xticks([0, 1, 3, 5])
    ax2.set_xticklabels(["Start", "Jahr 1", "Jahr 3", "Jahr 5"], fontsize=8.8)
    ax2.set_ylabel("Kumuliert in Tausend Euro (T€)", fontsize=8.8, color=SLATE)
    ax2.set_ylim(0, 1450)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", linestyle="--", alpha=0.4, color=MUTED)
    ax2.legend(loc="upper left", frameon=False, fontsize=8.2)

    plt.tight_layout()
    save_svg(fig, "roi_kurven_vergleich")


# 5. Kap. 05 — Wissenschaftliche Wirkungskette (Immersion -> Präsenz -> UTAUT -> Nutzung)
def fig_utaut_praesenz():
    fig, ax = plt.subplots(figsize=(12.2, 4.8))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(0.15, 4.88, "Wirkungskette der VR-Akzeptanz im Unternehmen (Theorie-Synthese Kap. 5)",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.54, "Zusammenspiel von technischer Immersion (Slater), sozialer Präsenz und Technologieakzeptanz (UTAUT/UTAUT2)",
            fontsize=8.6, color=SLATE)

    box(ax, 0.2, 2.0, 2.55, 2.1, "1 · Technische\nImmersion",
        "• Display-Schärfe & FOV\n• Latenz < 20 ms / ≥ 90 Hz\n• Inside-Out-Tracking\n• Spatial Audio",
        fc=LIGHT_BG, ec=NAVY, tc=NAVY, bc=SLATE, tfs=8.8, bfs=7.4, title_y=0.80, body_y=0.35)

    box(ax, 3.35, 2.0, 2.75, 2.1, "2 · Subjektives\nPräsenzerleben",
        "• Place Illusion\n  („wirklich dort sein“)\n• Plausibility Illusion\n  („Ereignisse sind real“)\n• Soziale Ko-Präsenz",
        fc=TEAL_SOFT, ec=TEAL, tc=NAVY, bc=NAVY_MID, tfs=8.8, bfs=7.3, title_y=0.82, body_y=0.36)

    box(ax, 6.7, 2.0, 3.0, 2.1, "3 · Akzeptanzfaktoren\n(UTAUT / UTAUT2)",
        "• Performance Expectancy\n• Effort Expectancy\n• Social Influence\n• Facilitating Conditions\n• Hedonic Motivation",
        fc="#EFF6FF", ec=BLUE_ACC, tc=NAVY, bc=NAVY_MID, tfs=8.8, bfs=7.3, title_y=0.82, body_y=0.36)

    box(ax, 10.25, 2.0, 2.15, 2.1, "4 · Betriebliche\nNutzung",
        "• Nutzungs-\n  intention\n• Dauerhafter\n  Einsatz im\n  Arbeitsalltag",
        fc=NAVY, ec=NAVY, tc=WHITE, bc="#D9E2EC", tfs=8.8, bfs=7.5, title_y=0.80, body_y=0.36)

    arrow(ax, (2.77, 3.05), (3.33, 3.05), col=NAVY, lw=1.7)
    arrow(ax, (6.12, 3.05), (6.68, 3.05), col=TEAL, lw=1.7)
    arrow(ax, (9.72, 3.05), (10.23, 3.05), col=BLUE_ACC, lw=1.7)

    # Moderators bottom bar
    box(ax, 1.3, 0.25, 10.0, 1.05,
        "Individuelle & organisatorische Moderatoren (Einflussfaktoren · Kap. 7 & 8)",
        "Technikaffinität (ATI-S)  ·  Motion-Sickness-Anfälligkeit (FMS)  ·  Alter & Vorerfahrung  ·  IT-Support & Datenschutzvertrauen  ·  Freiwilligkeit",
        fc=AMBER_SOFT, ec=AMBER, tc=AMBER, bc=NAVY, tfs=8.6, bfs=7.7)
    arrow(ax, (4.7, 1.32), (4.7, 1.98), col=AMBER, lw=1.4, ls="--")
    arrow(ax, (8.2, 1.32), (8.2, 1.98), col=AMBER, lw=1.4, ls="--")

    save_svg(fig, "utaut_praesenz_modell")


# 6. Kap. 06 — Chronologischer Projekt- & KI-/3D-Reife-Zeitstrahl (2024–2026+)
def fig_projekt_zeitstrahl():
    fig, ax = plt.subplots(figsize=(12.2, 4.9))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.4)
    ax.axis("off")

    ax.text(0.15, 5.08, "Zeitstempel-Einordnung: Eigene Experimente vs. rasante KI- und 3D-Entwicklung (2024–2026+)",
            fontsize=13.0, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.74, "Warum der genaue Erhebungszeitpunkt entscheidend für die heutige Bewertung einzelner Technologiebefunde ist",
            fontsize=8.5, color=SLATE)

    # Central horizontal timeline
    y_line = 2.65
    ax.plot([0.5, 12.1], [y_line, y_line], color=NAVY, linewidth=2.6, zorder=2)
    arrow(ax, (11.8, y_line), (12.35, y_line), col=TEAL, lw=2.6)

    milestones = [
        (1.3, "2024 / Anfang 2025", "Experiment H1:\nSmartphone-LiDAR", "iPhone 15 Pro Mesh:\nNegativbefund\n(Detail-/Glasfehler)", RED_ACC, True),
        (4.1, "Nov.–Dez. 2025", "Workshop I (n = 15):\nVR-Verhandlung", "Menschlicher Prinzipal;\nUEQ-S 6,18 / FMS 36 %\n(Unity-Plattform)", NAVY, False),
        (6.9, "Ende 2025 / 2026", "3DGS & TRELLIS.2\nDurchbruch", "LiDAR + 3DGS & O-Voxel\nPBR-3D-Generierung\nlösen Mesh-Hürde", TEAL, True),
        (9.5, "Feb. 2026", "Marktbereinigung\nUS-Apps", "Meta Workrooms & MS\nMesh eingestellt → Fokus\nauf EU-B2B & OpenXR", AMBER, False),
        (11.35, "2026", "Workshop II (n = 11)\n& Spatial AI", "KI-Prinzipal (OpenAI\nRealtime) ausgewertet;\n3D-KI (GPT-6.3 Astra)", BLUE_ACC, True),
    ]

    for x, date_lbl, title, desc, col, above in milestones:
        ax.scatter(x, y_line, s=130, color=col, edgecolor=WHITE, linewidth=2.0, zorder=5)
        if above:
            ax.plot([x, x], [y_line + 0.14, y_line + 0.48], color=col, linewidth=1.4, zorder=3)
            box(ax, x - 1.15, y_line + 0.48, 2.3, 1.48, f"{date_lbl}\n{title}", desc,
                fc=WHITE, ec=col, tc=col, bc=NAVY, tfs=7.9, bfs=7.1, title_y=0.72, body_y=0.26, lw=1.4)
        else:
            ax.plot([x, x], [y_line - 0.14, y_line - 0.48], color=col, linewidth=1.4, zorder=3)
            box(ax, x - 1.15, y_line - 1.98, 2.3, 1.50, f"{date_lbl}\n{title}", desc,
                fc=LIGHT_BG, ec=col, tc=col, bc=NAVY, tfs=7.9, bfs=7.1, title_y=0.72, body_y=0.26, lw=1.4)

    ax.text(0.5, 0.22, "Merksatz: Menschliche & rechtliche Befunde (Motion Sickness, UI-Klarheit, DSGVO) bleiben stabil; technische 3D-/KI-Grenzen sollten jährlich neu geprüft werden.",
            fontsize=8.1, color=SLATE, style="italic")
    save_svg(fig, "projekt_zeitstrahl")


# 7. Kap. 06 — 4 Wege von der Realität ins VR-Erlebnis (LiDAR vs 360° vs 3DGS vs TRELLIS.2)
def fig_lidar_vergleich():
    fig, ax = plt.subplots(figsize=(12.2, 4.7))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.1)
    ax.axis("off")

    ax.text(0.15, 4.78, "Prinzip-Vergleich: Vier Wege von realen Objekten & Räumen in die VR",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.44, "Vom Negativbefund Smartphone-LiDAR (2024/25) zu den praxistauglichen KMU-Verfahren Ende 2026",
            fontsize=8.6, color=SLATE)

    cols = [
        ("1 · Smartphone-LiDAR\n(direktes Mesh · H1)", "Stand 2024/25 · NICHT EMPFOHLEN",
         "Eingang:\n• iPhone LiDAR-Scan\n\nErgebnis:\n• Grobes 3D-Mesh,\n  Loch- & Glasfehler\n\nKMU-Urteil:\n✗ Nur für grobe Grundrisse",
         RED_SOFT, RED_ACC, RED_ACC),
        ("2 · 360°-Fotografie\n(Skybox + POI · Fall A)", "SOFORT PRODUKTIV",
         "Eingang:\n• Insta360-Foto (< 5 Min.)\n\nErgebnis:\n• Fotorealistisch, feste\n  Standpunkte (Street View)\n\nKMU-Urteil:\n✓ Top für Gutachten & Tours",
         TEAL_SOFT, TEAL, TEAL),
        ("3 · LiDAR + 3DGS\n(Gaussian Splatting)", "STARK IM KOMMEN (2026)",
         "Eingang:\n• Handy-/Drohnenvideo\n  + LiDAR-Tiefengerüst\n\nErgebnis:\n• Frei begehbar, maßstabs-\n  treu & fotorealistisch\n\nKMU-Urteil:\n✓ Ideal für Räume & Hallen",
         BLUE_SOFT, BLUE_ACC, BLUE_ACC),
        ("4 · Generative 3D-KI\n(z. B. TRELLIS.2)", "GAMECHANGER FÜR ASSETS",
         "Eingang:\n• 1 Produktfoto oder Text\n  (Sekunden bis 1 Min.)\n\nErgebnis:\n• 3D-Asset inkl. PBR-\n  Material & Transparenz\n\nKMU-Urteil:\n✓ Ideal für Produktkataloge",
         AMBER_SOFT, AMBER, AMBER),
    ]
    w, gap, x0 = 2.86, 0.25, 0.18
    for i, (t, badge, b, bg, ec, bc) in enumerate(cols):
        x = x0 + i * (w + gap)
        box(ax, x, 3.35, w, 0.88, t, badge, fc=ec, ec=ec, tc=WHITE, bc="#F1F5F9", tfs=8.4, bfs=7.1, title_y=0.66, body_y=0.22)
        p = FancyBboxPatch((x, 0.35), w, 2.92, boxstyle="round,pad=0.02,rounding_size=0.12",
                           facecolor=bg, edgecolor=ec, linewidth=1.2, zorder=2)
        ax.add_patch(p)
        ax.text(x + 0.14, 3.12, b, ha="left", va="top", fontsize=7.6, color=NAVY, linespacing=1.42, zorder=4)

    save_svg(fig, "lidar_vs_3dgs_vs_360")


# 8. Kap. 07 — Prinzip-Skizze Motion Sickness & 4 Gegenmaßnahmen
def fig_motion_sickness():
    fig, ax = plt.subplots(figsize=(12.2, 4.4))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 4.8)
    ax.axis("off")

    ax.text(0.15, 4.48, "Prinzip-Skizze: Warum Motion Sickness entsteht und wie KMU sie vermeiden",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.14, "Sensorischer Konflikt zwischen Sehen und Gleichgewichtssinn sowie die vier wirksamsten Praxis-Stellschrauben",
            fontsize=8.6, color=SLATE)

    # Left: Conflict cause
    box(ax, 0.2, 2.35, 2.6, 1.35, "Auge (VR-Display)", "Meldet Bewegung /\nDrehung im Raum",
        fc=BLUE_SOFT, ec=BLUE_ACC, tc=NAVY, bc=NAVY_MID, tfs=8.8, bfs=7.8)
    box(ax, 0.2, 0.45, 2.6, 1.35, "Innenohr (Gleichgewicht)", "Meldet: Körper sitzt\nstill auf dem Stuhl",
        fc=LIGHT_BG, ec=SLATE, tc=NAVY, bc=SLATE, tfs=8.8, bfs=7.8)

    # Center: Conflict node
    box(ax, 3.45, 1.35, 2.55, 1.45, "Sensorischer\nKonflikt", "Übelkeit, Schwindel,\nAbbruchrisiko\n(36 % in Workshop I)",
        fc=RED_SOFT, ec=RED_ACC, tc=RED_ACC, bc=NAVY, tfs=9.0, bfs=7.6, title_y=0.76, body_y=0.30, lw=1.8)
    arrow(ax, (2.82, 3.0), (3.45, 2.3), col=RED_ACC, lw=1.6)
    arrow(ax, (2.82, 1.12), (3.45, 1.85), col=RED_ACC, lw=1.6)

    # Right: 4 Levers
    ax.text(6.65, 3.68, "VIER STELLSCHRAUBEN FÜR DEN BETRIEB", fontsize=8.5, fontweight="bold", color=TEAL)
    levers = [
        ("1 · Hardware-Qualität", "Bildrate ≥ 90 Hz · Latenz < 20 ms · IPD richtig einstellen"),
        ("2 · Bewegungsdesign", "Sitzendes Setting · Teleportation statt Joystick-Gleiten"),
        ("3 · Kurze Sessions", "Erstnutzer max. 15–20 Min. · Kunden-Demos 3–8 Min."),
        ("4 · Proaktive Kultur", "Kurz-Check nach 10 Min. (FMS) · 2D-Teilnahme ohne Stigma"),
    ]
    for i, (lt, lb) in enumerate(levers):
        yy = 2.85 - i * 0.80
        box(ax, 6.65, yy, 5.75, 0.68, lt, lb, fc=TEAL_SOFT if i % 2 == 0 else WHITE,
            ec=TEAL, tc=NAVY, bc=SLATE, tfs=8.3, bfs=7.4, title_y=0.70, body_y=0.28)

    arrow(ax, (6.02, 2.08), (6.62, 2.08), col=TEAL, lw=1.8)
    save_svg(fig, "motion_sickness_prinzip")


# 9. Kap. 08 — KMU-Systemarchitekturen im geschützten Firmennetz (VLAN)
def fig_vr_architektur_kmu():
    fig, ax = plt.subplots(figsize=(12.2, 4.9))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.3)
    ax.axis("off")

    ax.text(0.15, 4.98, "Prinzip-Skizze: Drei praxistaugliche VR-Systemarchitekturen im KMU-Netzwerk",
            fontsize=13.3, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.64, "Trennung von Produktivnetz (ERP/Dateiserver) und VR-Segment (VLAN) als Sicherheits-Mindeststandard",
            fontsize=8.5, color=SLATE)

    # Three architecture columns
    archs = [
        ("Architektur A · Standalone im VLAN", "Training, Messen, mobile Demos",
         "• Enterprise-Headset (Wi-Fi 6)\n• Eigene SSID / Gast-VLAN\n• Zentrale MDM-Verwaltung\n• Kein direkter ERP-Zugriff\n\nVorteil: Mobil & schnell startklar",
         LIGHT_BG, NAVY),
        ("Architektur B · Lokales PCVR (On-Premise)", "CAD-Reviews, Geheimhaltung, § 203 StGB",
         "• Workstation + Headset (Kabel/Wi-Fi 6E)\n• 100 % lokale Datenhaltung\n• Keine Cloud, kein US-Konto\n• OpenXR / Varjo / HTC DisplayPort\n\nVorteil: Höchste Grafik & Datensicherheit",
         TEAL_SOFT, TEAL),
        ("Architektur C · Self-Hosted WebXR", "360°-Touren, Showrooms, Kundenkontakt",
         "• Eigener Webserver (DE/EU)\n• Zugriff per Browser (Headset & 2D)\n• Kein App-Store, kein Konto-Zwang\n• TLS-Verschlüsselung & Zugangs-PIN\n\nVorteil: Niedrigste Hürde für Gäste",
         BLUE_SOFT, BLUE_ACC),
    ]
    w, g, x0 = 3.86, 0.31, 0.2
    for i, (t, sub, b, bg, ec) in enumerate(archs):
        x = x0 + i * (w + g)
        box(ax, x, 3.48, w, 0.88, t, sub, fc=ec, ec=ec, tc=WHITE, bc="#E2E8F0", tfs=8.5, bfs=7.4)
        p = FancyBboxPatch((x, 1.25), w, 2.15, boxstyle="round,pad=0.02,rounding_size=0.12",
                           facecolor=bg, edgecolor=ec, linewidth=1.3, zorder=2)
        ax.add_patch(p)
        ax.text(x + 0.16, 3.24, b, ha="left", va="top", fontsize=7.6, color=NAVY, linespacing=1.45, zorder=4)

    # Bottom Firewall / Security Shield bar
    box(ax, 0.2, 0.22, 12.2, 0.78,
        "FIRMENNETZ-GRENZE (Firewall & VLAN-Segmentierung)  ·  ERP / CRM / Konstruktionsserver bleiben getrennt!",
        "Basisschutz: TLS/AES-256 · Eye-Tracking & Aufzeichnung standardmäßig AUS · Geräte-PIN · abwischbare Polster & UV-C/Desinfektion",
        fc=NAVY, ec=NAVY, tc=WHITE, bc="#CBD5E1", tfs=8.4, bfs=7.5)
    for cx in (2.13, 6.30, 10.47):
        arrow(ax, (cx, 1.25), (cx, 1.02), col=SLATE, lw=1.4, style="<|-|>")

    save_svg(fig, "vr_systemarchitektur_kmu")


# 10. Kap. 09 — XR + KI Konvergenzpfad 2025–2030
def fig_xr_ki_radar():
    fig, ax = plt.subplots(figsize=(12.2, 4.5))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    ax.text(0.15, 4.58, "Technologie-Horizont 2025–2030: Warum VR-Einstiegshürden für KMU rapide sinken",
            fontsize=13.2, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.24, "Zusammenspiel von offenen Standards, 3D-Content-KI (3DGS / TRELLIS.2) und räumlich verstehender KI (Spatial AI)",
            fontsize=8.5, color=SLATE)

    horizons = [
        ("HEUTE (2025–2026)", "Bewährte Spezialanwendungen",
         "• VR-Sicherheitstraining & 360°-Touren\n• CAD-Design-Reviews (PCVR/SaaS)\n• EU-B2B-Räume (RAUM, Arthur, Glue)\n• Erste lokale KI-Avatare (Workshop II)\n• 3DGS & TRELLIS.2 in ersten Piloten",
         NAVY, LIGHT_BG),
        ("MITTELFRISTIG (2027–2028)", "KI baut & versteht 3D-Räume",
         "• Foto/Video → 3D-Szene in Minuten\n  (3DGS + TRELLIS-Generation)\n• Spatial AI (à la GPT-6.3 Astra)\n  versteht 3D-Objekte & Gesten live\n• Leichtere MR-Brillen mit 4K-Optik",
         TEAL, TEAL_SOFT),
        ("LANGFRISTIG (2029–2030+)", "Alltägliches Spatial Computing",
         "• Nahtloser Wechsel 2D ↔ MR ↔ VR\n  über OpenXR & WebXR\n• Digitale Zwillinge mit Live-IoT-Daten\n• KI-Co-Worker als Standard im Training,\n  Service & Produktkonfiguration",
         BLUE_ACC, BLUE_SOFT),
    ]
    w, g, x0 = 3.86, 0.31, 0.2
    for i, (t, sub, b, ec, bg) in enumerate(horizons):
        x = x0 + i * (w + g)
        box(ax, x, 3.12, w, 0.85, t, sub, fc=ec, ec=ec, tc=WHITE, bc="#E2E8F0", tfs=8.8, bfs=7.6)
        p = FancyBboxPatch((x, 0.45), w, 2.58, boxstyle="round,pad=0.02,rounding_size=0.12",
                           facecolor=bg, edgecolor=ec, linewidth=1.3, zorder=2)
        ax.add_patch(p)
        ax.text(x + 0.16, 2.86, b, ha="left", va="top", fontsize=7.7, color=NAVY, linespacing=1.48, zorder=4)
        if i < 2:
            arrow(ax, (x + w + 0.03, 3.55), (x + w + g - 0.03, 3.55), col=SLATE, lw=1.8)

    ax.text(6.3, 0.16, "Strategie-Regel: Nicht auf Hardware-Generationen wetten, sondern heute in offene Datenformate (glTF, OpenXR, WebXR) und kleine Piloten investieren.",
            ha="center", va="center", fontsize=8.1, fontweight="bold", color=NAVY_MID)
    save_svg(fig, "xr_ki_konvergenz_radar")


# 11. Kap. 10 — Prozessdiagramm: K.o.-Check -> Scoring -> Ampel-Entscheidung
def fig_scoring_ampel():
    fig, ax = plt.subplots(figsize=(12.2, 4.3))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 4.7)
    ax.axis("off")

    ax.text(0.15, 4.38, "Entscheidungsfluss: Vom K.o.-Filter über das Scoring zur klaren Empfehlung",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.04, "Verbindlicher Prüfablauf aus Kap. 10: schützt vor unzulässigen Plattformen und Bauchentscheidungen",
            fontsize=8.6, color=SLATE)

    # Step 0: KO Filter
    box(ax, 0.2, 1.45, 2.55, 2.15, "Schritt 0\nK.o.-Prüffilter",
        "1. DSGVO / § 203 StGB?\n2. Sicherheit / Hygiene?\n3. Betriebsrat (§ 87)?",
        fc=RED_SOFT, ec=RED_ACC, tc=RED_ACC, bc=NAVY, tfs=8.8, bfs=7.6, title_y=0.78, body_y=0.33, lw=1.6)
    box(ax, 0.2, 0.25, 2.55, 0.78, "Bei K.o.-Blocker:", "Erst Plattform wechseln\n(Kap. 8), sonst kein Start!",
        fc=WHITE, ec=RED_ACC, tc=RED_ACC, bc=SLATE, tfs=7.9, bfs=7.1, lw=1.2)
    arrow(ax, (1.47, 1.45), (1.47, 1.05), col=RED_ACC, lw=1.4)

    # Step 1: 8-Criteria Scoring
    arrow(ax, (2.77, 2.52), (3.42, 2.52), col=TEAL, lw=1.7)
    ax.text(3.1, 2.75, "OK", fontsize=8.0, fontweight="bold", color=TEAL, ha="center")
    box(ax, 3.45, 1.45, 3.15, 2.15, "Schritt 1 · Scoring-Matrix",
        "8 Kriterien (Skala 1–5)\nindividuell gewichten:\nVisualisierung · Interaktion · 3D\nRemote · Sicherheit · Kunden\nTraining · Prototyping",
        fc=LIGHT_BG, ec=NAVY, tc=NAVY, bc=SLATE, tfs=8.7, bfs=7.3, title_y=0.82, body_y=0.36, lw=1.6)

    # Step 2: 3 Decision Outcomes
    outcomes = [
        (3.05, "Score 3,5 – 5,0 · INVESTIEREN / PILOTIEREN",
         "Demonstrator (MDZ SH) → 3–6 Mo. Pilot mit klaren KPIs", TEAL_SOFT, TEAL, TEAL),
        (1.92, "Score 2,5 – 3,4 · SELEKTIV PRÜFEN",
         "Nur bei klarem Einzelengpass (z. B. 360°-Tour oder Miete)", AMBER_SOFT, AMBER, AMBER),
        (0.78, "Score 1,0 – 2,4 · ABWARTEN / 2D NUTZEN",
         "Klassische Werkzeuge wirtschaftlicher · Review in 12 Mon.", "#F1F5F9", SLATE, SLATE),
    ]
    for yy, t, b, bg, ec, tc in outcomes:
        box(ax, 7.45, yy, 4.95, 0.92, t, b, fc=bg, ec=ec, tc=tc, bc=NAVY, tfs=8.2, bfs=7.4, lw=1.4)
        arrow(ax, (6.62, 2.52), (7.43, yy + 0.46), col=ec, lw=1.5)

    save_svg(fig, "scoring_ampel_prozess")


# 12. Workshop — 7-Phasen-Flussdiagramm
def fig_workshop_ablauf():
    fig, ax = plt.subplots(figsize=(12.2, 4.3))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 4.7)
    ax.axis("off")

    ax.text(0.15, 4.38, "Ablauf des VR-Verhandlungsworkshops (Workshop I · 7 Phasen)",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.04, "Räumliche Trennung aller drei Teilnehmenden in der VR-Phase verhindert Audio-Bleed und simuliert echte Distanz",
            fontsize=8.6, color=SLATE)

    # Top Row: Phases 1-4
    top = [
        ("Phase 1", "Begrüßung", "Ruhiger Raum,\nEinwilligung", LIGHT_BG, NAVY),
        ("Phase 2", "Pre-Test", "ATI-S (3 Items)\n+ FMS (Pre)", BLUE_SOFT, BLUE_ACC),
        ("Phase 3", "Briefing", "Szenario &\nRollenkarten", LIGHT_BG, NAVY),
        ("Phase 4", "1:1-Onboarding", "3 getrennte Räume,\nHeadset-Training", TEAL_SOFT, TEAL),
    ]
    w, g, x0 = 2.75, 0.4, 0.2
    for i, (p, t, b, bg, ec) in enumerate(top):
        x = x0 + i * (w + g)
        box(ax, x, 2.45, w, 1.25, f"{p} · {t}", b, fc=bg, ec=ec, tc=NAVY, bc=SLATE, tfs=8.6, bfs=7.6)
        if i < 3:
            arrow(ax, (x + w + 0.03, 3.07), (x + w + g - 0.03, 3.07), col=SLATE, lw=1.5)

    # Curved turn down from Phase 4 to Phase 5
    arrow(ax, (11.0, 2.43), (11.0, 1.72), col=TEAL, lw=1.7)

    # Bottom Row (Right to Left: 5 -> 6 -> 7)
    bot = [
        (7.7, 4.7, "Phase 5 · VR-Verhandlung (3 Räume + Master Client)",
         "3–7 Runden à 3–5 Min. · Audio/Bewegung für CIPD aufgezeichnet", NAVY, WHITE, "#D9E2EC"),
        (4.0, 3.25, "Phase 6 · Post-Test",
         "FMS (Post) + UEQ-S (8 Items)", BLUE_SOFT, NAVY, SLATE),
        (0.2, 3.35, "Phase 7 · Kurzinterview",
         "5–8 Min. · 4 Leitfragen → 102 Codes", TEAL_SOFT, NAVY, SLATE),
    ]
    for x, bw, t, b, bg, tc, bc in bot:
        box(ax, x, 0.42, bw, 1.28, t, b, fc=bg, ec=NAVY if bg == NAVY else TEAL, tc=tc, bc=bc, tfs=8.5, bfs=7.5)

    arrow(ax, (7.68, 1.06), (7.27, 1.06), col=NAVY, lw=1.6)
    arrow(ax, (3.98, 1.06), (3.57, 1.06), col=TEAL, lw=1.6)

    save_svg(fig, "workshop_ablauf_7phasen")


# 13. Spieltheorie — Principal-Agent Verhandlungsrunde (Prinzip-Skizze)
def fig_pa_zyklus():
    fig, ax = plt.subplots(figsize=(12.2, 5.2))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.6)
    ax.axis("off")

    ax.text(0.15, 5.28, "Prinzip-Skizze: Eine Verhandlungsrunde im Principal-Agent-Modell",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 4.94, "Zielkonflikt unter Informationsasymmetrie: Eigennutz der Agenten vs. Unternehmensziele des Prinzipals (3–5 Min./Runde)",
            fontsize=8.5, color=SLATE)

    # Left: Two competing agents
    box(ax, 0.2, 3.1, 2.7, 1.45, "Agent A (Abteilung 1)",
        "• Private Persona (Hidden Agenda)\n• Allokiert Budget auf 4 Inputs\n• Verbales Überzeugen (Cheap Talk)",
        fc=BLUE_SOFT, ec=BLUE_ACC, tc=NAVY, bc=NAVY_MID, tfs=8.5, bfs=7.2, title_y=0.80, body_y=0.35)
    box(ax, 0.2, 1.15, 2.7, 1.45, "Agent B (Abteilung 2)",
        "• Private Persona (Hidden Agenda)\n• Allokiert Budget auf 4 Inputs\n• Wettbewerb um CEO-Zuschlag",
        fc=BLUE_SOFT, ec=BLUE_ACC, tc=NAVY, bc=NAVY_MID, tfs=8.5, bfs=7.2, title_y=0.80, body_y=0.35)

    # Center-Left: Black-Box Transformation
    box(ax, 3.55, 1.85, 2.65, 2.0, "Black-Box-\nTransformation",
        "Unbekannte nichtlineare\nFunktionen (linear, Stufe,\nEase-In-Out, Sinus)\n\n→ 4 öffentliche Outputs:\nUmsatz · Invest · Ethik · Sichtb.",
        fc=AMBER_SOFT, ec=AMBER, tc=NAVY, bc=NAVY_MID, tfs=8.6, bfs=7.1, title_y=0.82, body_y=0.36)

    # Center-Right: Principal Decision
    box(ax, 6.85, 1.85, 2.65, 2.0, "Prinzipal (CEO)",
        "• Sieht nur öffentliche Outputs\n• Kennt private Agenten-Ziele\n  NICHT (Hidden Information)\n• Wählt genau EIN Angebot:\n  [ APPROVED ]",
        fc=NAVY, ec=NAVY, tc=WHITE, bc="#D9E2EC", tfs=8.8, bfs=7.2, title_y=0.82, body_y=0.36)

    # Right: Payoff & Stochastic End
    box(ax, 10.1, 2.85, 2.3, 1.45, "Auszahlung (t)",
        "• Gewählt: 100 % $p_t$\n• Abgewählt: 75 % $p_t$\n• Neues Budget $b_{t+1}$",
        fc=TEAL_SOFT, ec=TEAL, tc=NAVY, bc=NAVY_MID, tfs=8.5, bfs=7.3, title_y=0.78, body_y=0.33)
    box(ax, 10.1, 1.15, 2.3, 1.35, "Stochast. Ende",
        "t < 3: weiter (100 %)\nt ≥ 3: P = 1 / (t − 2)\noder Insolvenz (b < 0)",
        fc=RED_SOFT, ec=RED_ACC, tc=RED_ACC, bc=NAVY, tfs=8.5, bfs=7.3, title_y=0.78, body_y=0.33)

    # Arrows
    arrow(ax, (2.92, 3.65), (3.53, 3.15), col=BLUE_ACC, lw=1.5)
    arrow(ax, (2.92, 2.05), (3.53, 2.55), col=BLUE_ACC, lw=1.5)
    arrow(ax, (6.22, 2.85), (6.83, 2.85), col=AMBER, lw=1.7)
    arrow(ax, (9.52, 3.25), (10.08, 3.55), col=TEAL, lw=1.6)
    arrow(ax, (9.52, 2.35), (10.08, 1.85), col=RED_ACC, lw=1.5)

    # Loop back arrow at bottom
    ax.plot([11.25, 11.25, 1.55, 1.55], [1.13, 0.35, 0.35, 1.13], color=TEAL, linewidth=1.5, linestyle="--", zorder=2)
    arrow(ax, (1.55, 0.6), (1.55, 1.13), col=TEAL, lw=1.5)
    ax.text(6.4, 0.52, "Falls Spiel fortgesetzt wird → Runde t + 1 mit neuem Unternehmensbudget $b_{t+1}$ (Reputationsaufbau möglich!)",
            ha="center", va="center", fontsize=8.0, fontweight="bold", color=TEAL)

    save_svg(fig, "principal_agent_zyklus")


if __name__ == "__main__":
    fig_kmu_entscheidungsweg()
    fig_framework_ebenen()
    fig_tco_eisberg()
    fig_roi_kurven()
    fig_utaut_praesenz()
    fig_projekt_zeitstrahl()
    fig_lidar_vergleich()
    fig_motion_sickness()
    fig_vr_architektur_kmu()
    fig_xr_ki_radar()
    fig_scoring_ampel()
    fig_workshop_ablauf()
    fig_pa_zyklus()
    print("\n✅ Alle 13 zusätzlichen Prozessdiagramme & Prinzip-Skizzen erzeugt.")
