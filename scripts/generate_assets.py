#!/usr/bin/env python3
"""
Erzeugt alle kuratierten Screenshots, Datencharts (aus Roh-CSVs) und
Vektor-Diagramme für das Handbuch „VR im Mittelstand“ im einheitlichen
Nordic-Editorial-Design.
"""

import csv
import os
import shutil
import textwrap
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_cache_vr_kmu")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "Buch" / "assets"
CHARTS = ASSETS / "charts"
FRAMEWORK_DIR = ASSETS / "framework"
SCREENSHOTS_DIR = ASSETS / "screenshots"
ROBIN = ROOT / "Dokumente_von_Robin"

for d in (CHARTS, FRAMEWORK_DIR, SCREENSHOTS_DIR):
    d.mkdir(parents=True, exist_ok=True)

# ── Nordic Editorial Palette ─────────────────────────────────────────────────
NAVY      = "#102A43"
NAVY_MID  = "#243B53"
SLATE     = "#486581"
MUTED     = "#829AB1"
LIGHT_BG  = "#F4F7FA"
BORDER    = "#D9E2EC"
TEAL      = "#0F766E"
TEAL_MID  = "#14B8A6"
TEAL_SOFT = "#CCFBF1"
BLUE_ACC  = "#2563EB"
BLUE_SOFT = "#DBEAFE"
AMBER     = "#B45309"
AMBER_SOFT= "#FEF3C7"
CORAL     = "#C2410C"
RED_ACC   = "#B91C1C"
RED_SOFT  = "#FEE2E2"
WHITE     = "#FFFFFF"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "axes.edgecolor": BORDER,
    "axes.linewidth": 0.9,
    "xtick.color": SLATE,
    "ytick.color": NAVY,
    "text.color": NAVY,
    "svg.fonttype": "path",  # exact vector glyphs — identical rendering in HTML & Typst PDF!
})


def optimize_screenshots():
    """Kopiert und optimiert 4 kuratierte Unity-VR-Screenshots (max 1400px breit)."""
    mapping = {
        "Overview_Coworking_Office.jpg": "overview_coworking.jpg",
        "OTS_Principal_01.jpg": "ots_principal.jpg",
        "Overview_Galaxy.jpg": "overview_galaxy.jpg",
        "AgentB_LA_Big_Screen.jpg": "agent_big_screen.jpg",
    }
    src_dir = ROBIN / "Screenshots"
    for src_name, dst_name in mapping.items():
        src = src_dir / src_name
        dst = SCREENSHOTS_DIR / dst_name
        with Image.open(src) as im:
            im = im.convert("RGB")
            max_w = 1400
            if im.width > max_w:
                new_h = int(im.height * (max_w / im.width))
                im = im.resize((max_w, new_h), Image.Resampling.LANCZOS)
            im.save(dst, "JPEG", quality=84, optimize=True)
    # Copy Framework_v2.drawio.svg (ensure light-only background for Typst compatibility)
    fw_src = ROOT / "Framework_v2.drawio.svg"
    fw_dst = FRAMEWORK_DIR / "Framework_v2.drawio.svg"
    svg_txt = fw_src.read_text(encoding="utf-8")
    svg_txt = svg_txt.replace(
        "background-color: light-dark(#ffffff, var(--ge-dark-color, #121212)); color-scheme: light dark;",
        "background-color: #ffffff;"
    )
    fw_dst.write_text(svg_txt, encoding="utf-8")
    print("✓ Screenshots & Framework SVG kopiert/optimiert.")


def save_fig(fig, path: Path):
    fig.savefig(path, format="svg", bbox_inches="tight", facecolor=WHITE)
    # Also save high-DPI PNG preview in /tmp? No, we can inspect SVG or render PNG for quick QA
    png_preview = path.with_suffix(".png")
    fig.savefig(png_preview, format="png", dpi=200, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)
    print(f"✓ {path.relative_to(ROOT)}")


def chart_atis():
    """ATI-S Antwortverteilung (n = 15, Skala 1–6) direkt aus Roh-CSV."""
    counts = np.array([
        [4, 4, 1, 5, 0, 1],  # ATI-1: beschäftige (M=2.73, SD=1.53)
        [0, 3, 3, 3, 2, 4],  # ATI-2: probiere (M=4.07, SD=1.53)
        [0, 4, 2, 2, 3, 4],  # ATI-3: teste (M=4.07, SD=1.62)
    ])
    pct = counts / 15.0 * 100.0
    labels = [
        "ATI-1: Beschäftige mich gerne\nausführlich mit Technik\n(M = 2,73 · SD = 1,53)",
        "ATI-2: Probiere gerne neue\ntechnische Funktionen aus\n(M = 4,07 · SD = 1,53)",
        "ATI-3: Teste gerne neue Technik,\nauch wenn sie unperfekt ist\n(M = 4,07 · SD = 1,62)",
    ]
    colors = ["#B91C1C", "#EA580C", "#F59E0B", "#93C5FD", "#2563EB", "#0F766E"]
    scale_labels = ["1 (gar nicht)", "2", "3", "4", "5", "6 (voll zu)"]

    fig, ax = plt.subplots(figsize=(9.5, 4.3))
    y = np.arange(len(labels))[::-1]
    left = np.zeros(len(labels))

    for idx in range(6):
        vals = pct[:, idx]
        bars = ax.barh(y, vals, left=left, height=0.56, color=colors[idx],
                       edgecolor=WHITE, linewidth=1.2, label=scale_labels[idx])
        for bar, c_val, p_val in zip(bars, counts[:, idx], vals):
            if c_val > 0 and p_val >= 8:
                txt_col = WHITE if idx in (0, 1, 4, 5) else NAVY
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bar.get_y() + bar.get_height() / 2,
                        f"{c_val}", ha="center", va="center",
                        fontsize=9.5, fontweight="bold", color=txt_col)
        left += vals

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=NAVY)
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xticklabels(["0 %", "20 %", "40 %", "60 %", "80 %", "100 %"], fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color=MUTED)
    ax.set_axisbelow(True)

    ax.set_title("Technikaffinität der Workshop-Stichprobe (ATI-S, n = 15)",
                 fontsize=13, fontweight="bold", loc="left", pad=30, color=NAVY)
    ax.text(0, 1.07, "Anteil der Antworten je Skalenstufe (1 = stimme gar nicht zu bis 6 = stimme voll zu; Zahlen im Balken = Personenanzahl)",
            transform=ax.transAxes, fontsize=8.8, color=SLATE)
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=6,
              frameon=False, fontsize=8.8, handlelength=1.2)

    save_fig(fig, CHARTS / "atis_distribution.svg")


def chart_ueqs():
    """UEQ-S Profil (Pragmatische vs. Hedonische Qualität, n = 15) mit vollständigen Labels."""
    items = [
        ("behindernd", "unterstützend", 5.67, 0.90, "Pragmatisch"),
        ("kompliziert", "einfach", 5.53, 1.41, "Pragmatisch"),
        ("ineffizient", "effizient", 6.00, 1.07, "Pragmatisch"),
        ("verwirrend", "übersichtlich", 4.93, 1.79, "Pragmatisch"),
        ("langweilig", "spannend", 6.00, 1.20, "Hedonisch"),
        ("uninteressant", "interessant", 6.33, 0.72, "Hedonisch"),
        ("konventionell", "originell", 5.73, 1.28, "Hedonisch"),
        ("herkömmlich", "neuartig", 6.67, 0.49, "Hedonisch"),
    ]
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    y = np.arange(len(items))[::-1]

    ax.axhspan(3.5, 7.5, color="#F0F4F8", alpha=0.7, zorder=0)
    ax.axhspan(-0.5, 3.5, color="#F0FDFA", alpha=0.8, zorder=0)
    ax.axvline(4.0, color=MUTED, linestyle=":", linewidth=1.2, zorder=1)
    ax.text(4.0, 7.62, "Skalenmitte (4,0)", fontsize=8.0, color=SLATE, ha="center", va="bottom")

    # Group means
    ax.axvline(5.53, ymin=0.50, ymax=0.96, color=NAVY_MID, linestyle="--", linewidth=1.1, alpha=0.7)
    ax.axvline(6.18, ymin=0.02, ymax=0.48, color=TEAL, linestyle="--", linewidth=1.1, alpha=0.8)

    for i, (left_lbl, right_lbl, mean, sd, dim) in enumerate(items):
        yi = y[i]
        col = NAVY_MID if dim == "Pragmatisch" else TEAL
        if right_lbl == "übersichtlich":
            col = AMBER
        ax.barh(yi, mean - 1.0, left=1.0, height=0.52, color=col, alpha=0.88, zorder=2)
        ax.errorbar(mean, yi, xerr=sd, fmt="o", color=NAVY, ecolor=NAVY,
                    elinewidth=1.4, capsize=3.5, markersize=4.5, zorder=4)
        ax.text(7.28, yi,
                f"M = {mean:.2f}".replace(".", ",") + f" (SD {sd:.2f})".replace(".", ","),
                va="center", ha="left", fontsize=8.3, color=NAVY, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels([f"{l}  ↔  {r}" for l, r, *_ in items], fontsize=9.2, color=NAVY)
    ax.set_xlim(1.0, 10.45)
    ax.set_ylim(-0.6, 7.9)
    ax.set_xticks([1, 2, 3, 4, 5, 6, 7])
    ax.set_xticklabels(["1", "2", "3", "4", "5", "6", "7"], fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.35, color=MUTED)
    ax.set_axisbelow(True)

    ax.text(10.32, 5.5, "Pragmatische\nQualität\n∅ 5,53 / 7", ha="right", va="center",
            fontsize=8.4, fontweight="bold", color=NAVY_MID,
            bbox=dict(boxstyle="round,pad=0.45", fc=WHITE, ec=NAVY_MID, lw=1.0))
    ax.text(10.32, 1.5, "Hedonische\nQualität\n∅ 6,18 / 7", ha="right", va="center",
            fontsize=8.4, fontweight="bold", color=TEAL,
            bbox=dict(boxstyle="round,pad=0.45", fc=WHITE, ec=TEAL, lw=1.0))

    ax.set_title("User Experience der VR-Umgebung (UEQ-S, n = 15)",
                 fontsize=13, fontweight="bold", loc="left", pad=26, color=NAVY)
    ax.text(0, 1.05, "Mittelwerte und Standardabweichungen (±1 SD) auf der 7-stufigen bipolaren Skala · Bernsteinfarben = höchste Streuung (Szenario-Übersichtlichkeit)",
            transform=ax.transAxes, fontsize=8.4, color=SLATE)

    save_fig(fig, CHARTS / "ueqs_profile.svg")


def chart_fms():
    """FMS Motion Sickness Pre vs. Post pro Teilnehmendem nach Gruppen."""
    # Exact values from Teil_1_ FMS _ ATI.csv & Teil_2_ FMS_UEQ.csv
    # (label, pre, post)  None means '-'
    data = [
        ("Gr. 1 · P1 (Prinzipal)", None, 0),
        ("Gr. 1 · P2 (Agent)", 0, 0),
        ("Gr. 1 · P3 (Agent)", 0, 0),
        ("Gr. 2 · P1 (Agent)", 0, 0),
        ("Gr. 2 · P2 (Prinzipal)", 0, 0),
        ("Gr. 2 · P3 (Agent)", 0, 0),
        ("Gr. 3 · P1 (Agent) *", 8, 20),
        ("Gr. 3 · P2 (Agent)", 0, 0),
        ("Gr. 3 · P3 (Prinzipal)", 0, 0),
        ("Gr. 4 · P1 (Prinzipal)", None, 10),
        ("Gr. 4 · P2 (Agent)", None, 0),
        ("Gr. 4 · P3 (Agent)", 0, 5),
        ("Gr. 5 · P1 (Prinzipal)", 0, 2),
        ("Gr. 5 · P2 (Agent)", 4, 6),
        ("Gr. 5 · P3 (Agent)", 0, None),
    ]

    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    y = np.arange(len(data))[::-1]

    # Group separator shading
    for g in range(5):
        if g % 2 == 1:
            ax.axhspan(14 - (g * 3 + 2.5), 14 - (g * 3 - 0.5), color=LIGHT_BG, zorder=0)

    for idx, (lbl, pre, post) in enumerate(data):
        yi = y[idx]
        if pre is not None and post is not None and post > pre:
            col = RED_ACC if post >= 15 else AMBER
            ax.plot([pre, post], [yi, yi], color=col, linewidth=2.4, zorder=2)
        if pre is not None:
            ax.scatter(pre, yi, s=55, color=WHITE, edgecolor=SLATE, linewidth=1.6, zorder=3,
                       label="Pre-Test (Baseline)" if idx == 1 else None)
        if post is not None:
            col = RED_ACC if post >= 15 else (AMBER if post > 0 else TEAL)
            ax.scatter(post, yi, s=75, color=col, edgecolor=WHITE, linewidth=0.8, zorder=4)
            if post > 0:
                ax.text(post + 0.45, yi, f"{post}", va="center", ha="left",
                        fontsize=8.6, fontweight="bold", color=col)
        else:
            ax.text(0.45, yi, "k. A. (Post)", va="center", ha="left", fontsize=8, color=MUTED, style="italic")

    # Legend proxies
    h_pre = plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=WHITE,
                       markeredgecolor=SLATE, markeredgewidth=1.6, markersize=7, label="Pre-Test (vor VR)")
    h_zero = plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=TEAL,
                        markersize=8, label="Post-Test: beschwerdefrei (FMS = 0)")
    h_mod = plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=AMBER,
                       markersize=8, label="Post-Test: leichte–mittlere Belastung (2–10)")
    h_ext = plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=RED_ACC,
                       markersize=8, label="Post-Test: Extremfall (FMS = 20)")

    ax.annotate("Extremfall (FMS = 20):\nErst nach Abschluss gemeldet",
                xy=(19.7, y[6]), xytext=(12.2, y[4] - 0.1),
                arrowprops=dict(arrowstyle="->", color=RED_ACC, lw=1.3),
                fontsize=8.4, fontweight="bold", color=RED_ACC,
                bbox=dict(boxstyle="round,pad=0.35", fc=RED_SOFT, ec=RED_ACC, lw=0.9))

    ax.set_yticks(y)
    ax.set_yticklabels([d[0] for d in data], fontsize=8.6, color=NAVY)
    ax.set_xlim(-0.8, 22.0)
    ax.set_xticks([0, 4, 8, 12, 16, 20])
    ax.set_xlabel("Fast Motion Sickness Scale (FMS: 0 = keine Beschwerden, 20 = maximale Übelkeit)", fontsize=9, color=SLATE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.4, color=MUTED)
    ax.set_axisbelow(True)

    ax.set_title("Motion Sickness im Workshop-Verlauf (FMS Pre vs. Post, 5 Gruppen)",
                 fontsize=13, fontweight="bold", loc="left", pad=24, color=NAVY)
    ax.text(0, 1.03, "9 von 14 auswertbaren Post-Messungen (64 %) beschwerdefrei (FMS = 0); 5 von 14 (36 %) mit erhöhten Werten",
            transform=ax.transAxes, fontsize=8.6, color=SLATE)
    ax.legend(handles=[h_pre, h_zero, h_mod, h_ext], loc="upper center",
              bbox_to_anchor=(0.48, -0.14), ncol=2, frameon=False, fontsize=8.5)

    save_fig(fig, CHARTS / "fms_pre_post.svg")


def chart_qualitative():
    """Qualitative Inhaltsanalyse: 102 codierte Aussagen in 6 Kategorien."""
    cats = [
        ("Immersion", 29, 28, "Vergessen der realen Umgebung, spontane Motorik"),
        ("Soziale Präsenz", 20, 20, "Starkes Raumgefühl, aber fehlende Mimik"),
        ("Technische Umsetzung", 19, 19, "Gute Live-Grafik; fehlende Notizfunktion & Labels"),
        ("Praxispotenzial", 17, 17, "Workshops & Lernen ja; Routine-Meetings nein"),
        ("Diskussionsszenario", 9, 9, "VR verstärkt Wettbewerbs- & Rollendynamik"),
        ("Vergleich Online-Meeting", 8, 8, "Deutlich fokussierter als Zoom, höhere Hürde"),
    ]
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    y = np.arange(len(cats))[::-1]
    colors = [NAVY, NAVY_MID, TEAL, "#0D9488", SLATE, MUTED]

    for i, (name, n_val, pct, note) in enumerate(cats):
        yi = y[i]
        ax.barh(yi, pct, height=0.58, color=colors[i], zorder=2)
        ax.text(pct + 0.7, yi + 0.08, f"{n_val} Aussagen ({pct} %)",
                va="center", ha="left", fontsize=9.2, fontweight="bold", color=NAVY)
        ax.text(pct + 0.7, yi - 0.18, note,
                va="center", ha="left", fontsize=8.2, color=SLATE)

    ax.set_yticks(y)
    ax.set_yticklabels([c[0] for c in cats], fontsize=9.8, fontweight="bold", color=NAVY)
    ax.set_xlim(0, 56)
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xticklabels(["0 %", "10 %", "20 %", "30 %"], fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.4, color=MUTED)
    ax.set_axisbelow(True)

    ax.set_title("Qualitative Inhaltsanalyse der Kurzinterviews (102 codierte Aussagen)",
                 fontsize=13, fontweight="bold", loc="left", pad=22, color=NAVY)
    ax.text(0, 1.03, "Induktive Kategorisierung aller fünf Workshop-Gruppen (n = 15 Teilnehmende)",
            transform=ax.transAxes, fontsize=8.8, color=SLATE)

    save_fig(fig, CHARTS / "qualitative_categories.svg")


def chart_meeting_portfolio():
    """Portfolio-Matrix der 5 KMU-Meeting-Typen (Räumlicher Bedarf vs. Kollaboration)."""
    fig, ax = plt.subplots(figsize=(9.6, 5.6))

    ax.axvspan(0, 5, ymin=0, ymax=0.5, color="#F8FAFC", zorder=0)
    ax.axvspan(5, 10.5, ymin=0.5, ymax=1.0, color="#F0FDFA", zorder=0)
    ax.axhline(5, color=BORDER, linestyle="--", linewidth=1.1, zorder=1)
    ax.axvline(5, color=BORDER, linestyle="--", linewidth=1.1, zorder=1)

    ax.text(5.2, 9.85, "VR-SWEETSPOT (hoher Nutzen)", ha="left", va="top",
            fontsize=8.6, fontweight="bold", color=TEAL)
    ax.text(0.25, 0.35, "Eher 2D / Videokonferenz (Status- & Routinemeetings)",
            ha="left", va="bottom", fontsize=8.3, color=MUTED, style="italic")

    points = [
        ("Schulung &\nTraining", 9.2, 3.8, 1200, TEAL, "★★★★★ (1–30 Pers.)", (8.9, 1.55)),
        ("Produktentwicklung\n& Design-Review", 9.2, 8.7, 1200, NAVY, "★★★★★ (2–8 Pers.)", (6.5, 8.75)),
        ("Fernwartung &\nRemote Inspection", 8.6, 6.7, 900, "#0369A1", "★★★★☆–★★★★★ (2–4 P.)", (6.3, 5.85)),
        ("Kollaboration &\nWorkshops", 5.8, 7.6, 900, NAVY_MID, "★★★★☆ (3–8 Pers.)", (2.4, 8.0)),
        ("Marketing &\nKundenpräsentation", 7.0, 3.0, 800, AMBER, "★★★★☆ (2–10 Pers.)", (5.3, 1.45)),
        ("Routine- &\nStatusmeetings", 2.0, 2.3, 420, MUTED, "★☆☆☆☆ (2D / Abwarten)", (2.2, 4.15)),
    ]

    for name, x, y_v, sz, col, badge, (tx, ty) in points:
        ax.scatter(x, y_v, s=sz, color=col, alpha=0.88, edgecolor=WHITE, linewidth=2.0, zorder=3)
        ax.annotate(
            f"{name}\n{badge}",
            xy=(x, y_v), xytext=(tx, ty),
            ha="center", va="center",
            fontsize=8.0, fontweight="bold", color=NAVY if col != MUTED else SLATE,
            bbox=dict(boxstyle="round,pad=0.35", fc=WHITE, ec=col, alpha=0.96, lw=1.1),
            arrowprops=dict(arrowstyle="-", color=col, lw=1.0, alpha=0.75, shrinkA=6, shrinkB=14),
            zorder=5,
        )

    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 10.3)
    ax.set_xlabel("Räumlicher Visualisierungs- & Simulationsbedarf  →", fontsize=9.5, fontweight="bold", color=NAVY)
    ax.set_ylabel("Kollaborations- & Interaktionsintensität  →", fontsize=9.5, fontweight="bold", color=NAVY)
    ax.set_xticks([1.2, 5.0, 9.2])
    ax.set_xticklabels(["Niedrig", "Mittel", "Sehr hoch"], fontsize=9)
    ax.set_yticks([1.2, 5.0, 9.0])
    ax.set_yticklabels(["Niedrig", "Mittel", "Sehr hoch"], fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.set_title("VR-Eignungsportfolio nach Meeting-Typ im Mittelstand",
                 fontsize=13, fontweight="bold", loc="left", pad=22, color=NAVY)
    ax.text(0, 1.03, "Einordnung anhand der facettierten Taxonomie (Kap. 4) · Kreisgröße entspricht der VR-Gesamteignung",
            transform=ax.transAxes, fontsize=8.6, color=SLATE)

    save_fig(fig, CHARTS / "meeting_portfolio.svg")


def draw_box(ax, x, y, w, h, title, body="", fc=WHITE, ec=NAVY, title_col=NAVY, body_col=SLATE, title_fs=9.5, body_fs=7.8, lw=1.4):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.14",
                         facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(box)
    if body:
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center",
                fontsize=title_fs, fontweight="bold", color=title_col, zorder=4)
        ax.text(x + w / 2, y + h * 0.30, body, ha="center", va="center",
                fontsize=body_fs, color=body_col, zorder=4, linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_fs, fontweight="bold", color=title_col, zorder=4, linespacing=1.25)


def draw_arrow(ax, p1, p2, col=SLATE, lw=1.4, style="-|>", rad=0.0):
    arr = FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={rad}",
                          arrowstyle=style, mutation_scale=12,
                          color=col, linewidth=lw, zorder=2)
    ax.add_patch(arr)


def chart_framework_overview():
    """Kompakte, gestochen scharfe Übersichtsgrafik des 7-Domänen-Frameworks."""
    fig, ax = plt.subplots(figsize=(12.0, 6.8))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 7.8)
    ax.axis("off")

    ax.text(0.2, 7.45, "Das Sieben-Domänen-Framework für VR im Mittelstand",
            fontsize=14.5, fontweight="bold", color=NAVY)
    ax.text(0.2, 7.10, "Vernetzte Entscheidungsarchitektur von strategischen Trends über Mensch, Technik und Empirie bis zum Implementierungsleitfaden",
            fontsize=8.8, color=SLATE)

    # Top: Trends (Kap. 9)
    draw_box(ax, 3.0, 5.85, 6.6, 0.92, "7 · Trends & Zukunft (T · Kap. 9)",
             "Technologische, wirtschaftliche & sozio-kulturelle Treiber (XR, KI, 3DGS)",
             fc="#EFF6FF", ec=BLUE_ACC, title_col=NAVY, title_fs=9.3, body_fs=8.0)

    # Middle Left: BN (Kap. 3)
    draw_box(ax, 0.2, 3.75, 3.7, 1.35, "1 · Betriebswirtschaftl. Nutzen\n(BN · Kap. 3)",
             "TCO, ROI, Break-Even, Portfolio,\nCustomer Experience, Employer Branding",
             fc=WHITE, ec=NAVY, lw=1.8, title_fs=8.8, body_fs=7.6)

    # Middle Center: VA (Kap. 4) — Central Core
    draw_box(ax, 4.45, 3.65, 3.7, 1.55, "2 · VR-Anwendungsszenarien\n(VA · Kap. 4)",
             "Meeting-Taxonomie (8 Dimensionen),\nBranchenpotenziale & belegte Fallstudien",
             fc=NAVY, ec=NAVY, title_col=WHITE, body_col="#D9E2EC", lw=2.0, title_fs=8.9, body_fs=7.7)

    # Middle Right: TI (Kap. 8)
    draw_box(ax, 8.7, 3.75, 3.7, 1.35, "6 · Technische Implementation\n(TI · Kap. 8)",
             "Hardware, OpenXR/WebXR, DSGVO,\nBerufsgeheimnis, Hygiene & MDM",
             fc=WHITE, ec=NAVY, lw=1.8, title_fs=8.8, body_fs=7.6)

    # Lower Left: WB (Kap. 5)
    draw_box(ax, 0.2, 1.65, 3.7, 1.35, "3 · Wissenschaftliche Basis\n(WB · Kap. 5)",
             "UTAUT/UTAUT2, Präsenztheorie,\nHypothesenkatalog (H1–H18)",
             fc=LIGHT_BG, ec=SLATE, title_fs=8.8, body_fs=7.6)

    # Lower Center: EU (Kap. 6)
    draw_box(ax, 4.45, 1.65, 3.7, 1.35, "4 · Empirische Untersuchung\n(EU · Kap. 6 & Workshop)",
             "Workshop I (n = 15), LiDAR/3DGS,\n360°/Messe, Workshop II (KI-Avatar)",
             fc=TEAL_SOFT, ec=TEAL, title_col=NAVY, lw=1.8, title_fs=8.8, body_fs=7.6)

    # Lower Right: P (Kap. 7)
    draw_box(ax, 8.7, 1.65, 3.7, 1.35, "5 · Person & Individuum\n(P · Kap. 7)",
             "Technikaffinität (ATI-S), Motion Sickness\n(FMS), Alter, Onboarding, Sicherheit",
             fc=LIGHT_BG, ec=SLATE, title_fs=8.8, body_fs=7.6)

    # Bottom Output: Kap. 10 (full width so zero overflow)
    draw_box(ax, 0.7, 0.15, 11.2, 0.95, "Ergebnis · Implementierungsleitfaden für KMU (Kap. 10 & Anhänge A–D)",
             "Eignungs-Assessment · Gewichtetes Scoring · Pilot-Roadmap · Betriebsrat (§ 87 BetrVG) · Branchen-Checklisten",
             fc=TEAL, ec=TEAL, title_col=WHITE, body_col="#E6FFFA", title_fs=9.6, body_fs=8.0)

    # Arrows
    draw_arrow(ax, (4.8, 5.85), (2.2, 5.12), col=BLUE_ACC)
    draw_arrow(ax, (6.3, 5.85), (6.3, 5.22), col=BLUE_ACC)
    draw_arrow(ax, (7.8, 5.85), (10.4, 5.12), col=BLUE_ACC)

    draw_arrow(ax, (3.92, 4.42), (4.43, 4.42), col=NAVY, style="<|-|>")
    draw_arrow(ax, (8.68, 4.42), (8.17, 4.42), col=NAVY, style="<|-|>")

    draw_arrow(ax, (3.92, 2.32), (4.43, 2.32), col=TEAL, style="<|-|>")
    draw_arrow(ax, (8.68, 2.32), (8.17, 2.32), col=TEAL, style="<|-|>")

    draw_arrow(ax, (6.3, 3.63), (6.3, 3.02), col=TEAL, style="<|-|>")
    draw_arrow(ax, (8.17, 3.82), (8.9, 3.02), col=SLATE, style="<|-|>")
    draw_arrow(ax, (2.05, 3.73), (2.05, 3.02), col=SLATE, style="<|-|>")

    draw_arrow(ax, (2.2, 1.63), (3.4, 1.12), col=TEAL, lw=1.6)
    draw_arrow(ax, (6.3, 1.63), (6.3, 1.12), col=TEAL, lw=1.8)
    draw_arrow(ax, (10.4, 1.63), (9.2, 1.12), col=TEAL, lw=1.6)

    save_fig(fig, FRAMEWORK_DIR / "framework_overview.svg")


def chart_dsgvo_tree():
    """Visueller Entscheidungsbaum: Welches VR-Setup für welches Datenschutzniveau?"""
    fig, ax = plt.subplots(figsize=(12.2, 6.8))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(0.2, 7.28, "DSGVO-Entscheidungsbaum: Welche VR-Plattform passt zu Ihrem Betrieb?",
            fontsize=14, fontweight="bold", color=NAVY)
    ax.text(0.2, 6.94, "Systematische Hardware- und Plattformwahl nach Schutzbedarf (Kap. 8 · Beratung für SH-Betriebe: ULD Schleswig-Holstein)",
            fontsize=8.7, color=SLATE)

    # Root Q1 (extra wide for breathing room)
    draw_box(ax, 1.9, 5.72, 8.8, 0.92,
             "Frage 1: Werden personenbezogene, vertrauliche oder\nBerufsgeheimnis-Daten (CAD, Mandanten, Patienten) verarbeitet?",
             fc=NAVY, ec=NAVY, title_col=WHITE, title_fs=9.0)

    # Left branch: NEIN
    draw_arrow(ax, (4.2, 5.72), (2.15, 4.72), col=TEAL, lw=1.6)
    ax.text(2.35, 5.32, "NEIN (anonyme Demos /\nForschung)", fontsize=8.0, fontweight="bold", color=TEAL, ha="center")

    draw_box(ax, 0.2, 3.35, 3.9, 1.32, "Stufe 1 · Niedriger Schutzbedarf",
             "Standard-Standalone-Headsets möglich\n(z. B. Meta Quest 3/3S ohne Echtdaten,\n360°-Demos, MDZ-SH-Demonstrator)",
             fc=TEAL_SOFT, ec=TEAL, title_col=NAVY, title_fs=8.8, body_fs=7.6)

    # Right branch: JA -> Q2
    draw_arrow(ax, (8.4, 5.72), (8.6, 4.72), col=AMBER, lw=1.6)
    ax.text(9.65, 5.32, "JA (Echtdaten /\nGeschäftsbetrieb)", fontsize=8.0, fontweight="bold", color=AMBER, ha="center")

    draw_box(ax, 4.7, 3.45, 7.7, 1.2,
             "Frage 2: Bestehen gesetzliche Geheimhaltungspflichten\n(§ 203 StGB, § 30 AO, § 43a BRAO) oder strenger IP-/CAD-Schutz?",
             fc=AMBER_SOFT, ec=AMBER, title_col=NAVY, title_fs=8.8)

    # Q2 -> JA (Höchstes Niveau)
    draw_arrow(ax, (10.4, 3.45), (10.4, 2.48), col=RED_ACC, lw=1.6)
    ax.text(11.45, 2.98, "JA (Kanzlei, Praxis,\nPflege, F&E-CAD)", fontsize=7.9, fontweight="bold", color=RED_ACC, ha="center")

    draw_box(ax, 8.55, 0.25, 3.85, 2.18, "Stufe 3 · Höchster Schutzbedarf",
             "• Varjo XR-4 (EU / Finnland, offline)\n• PCVR lokal (OpenXR, ohne Cloud)\n• WebXR auf eigenem DE/EU-Server\n✗ Keine Meta-Quest-Consumer-Konten!\n→ Vorabcheck mit DSB / ULD SH",
             fc=RED_SOFT, ec=RED_ACC, title_col=RED_ACC, body_col=NAVY, title_fs=8.7, body_fs=7.4)

    # Q2 -> NEIN (Standard-Betriebsdaten)
    draw_arrow(ax, (7.0, 3.45), (6.25, 2.48), col=NAVY_MID, lw=1.6)
    ax.text(5.45, 2.98, "NEIN (Training,\nMeetings, Vertrieb)", fontsize=7.9, fontweight="bold", color=NAVY_MID, ha="center")

    draw_box(ax, 4.35, 0.25, 3.9, 2.18, "Stufe 2 · Enterprise-Schutzbedarf",
             "• HTC Vive Focus Vision (Enterprise)\n• RAUM (DE) / Arthur One (DE) / Glue (EU)\n• Self-Hosted WebXR / lokale Apps\n✗ Nicht mehr: Meta Workrooms / MS Mesh\n→ Eye-Tracking aus · § 87 BetrVG prüfen",
             fc=BLUE_SOFT, ec=BLUE_ACC, title_col=NAVY, body_col=NAVY, title_fs=8.7, body_fs=7.3)

    # Bottom left info box
    draw_box(ax, 0.2, 0.25, 3.85, 2.18, "Pflicht-Basisschutz (alle Stufen)",
             "• Separates VLAN / Gast-WLAN\n• Kein Zwang zu Privatkonten\n• Abwischbare PU-/Silikon-Polster\n• UV-C / alkoholfreie Desinfektion\n• Kurze Einweisung & 2D-Fallback",
             fc=LIGHT_BG, ec=SLATE, title_col=NAVY, body_col=SLATE, title_fs=8.7, body_fs=7.6)

    save_fig(fig, CHARTS / "dsgvo_decision_tree.svg")


def chart_ki_architecture():
    """Zwei Betriebsmodi für KI-Voice-Avatare: Workshop-II-Prototyp (OpenAI Realtime) vs. KMU-On-Premise-Zielarchitektur (Apple MLX)."""
    fig, ax = plt.subplots(figsize=(12.2, 6.2))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(0.2, 6.46, "Workshop II & KMU-Transfer: Architektur eines KI-Voice-Avatars im VR-Meeting",
            fontsize=13.8, fontweight="bold", color=NAVY)
    ax.text(0.2, 6.12, "Reale Feldstudie 2026 via OpenAI Realtime API (fiktive Daten) vs. datenschutzkonforme KMU-Zielarchitektur (100 % lokal auf Apple Silicon / MLX)",
            fontsize=8.4, color=SLATE)

    # Left: Unity VR Client
    draw_box(ax, 0.2, 1.55, 3.05, 4.15, "", fc=LIGHT_BG, ec=NAVY, lw=1.6)
    ax.text(1.725, 5.42, "Unity VR-Client", ha="center", va="center", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.text(1.725, 5.10, "(2 menschliche Agenten)", ha="center", va="center", fontsize=8.0, color=SLATE)
    draw_box(ax, 0.40, 3.95, 2.65, 0.85, "Agent A & Agent B", "Getrennte Mikrofonkanäle\n(Audio-Stream + Sprecher-ID)", fc=WHITE, ec=TEAL, title_fs=8.5, body_fs=7.2)
    draw_box(ax, 0.40, 2.88, 2.65, 0.85, "Szenario-Zustand", "Asynchrone JSON-Events\n(Gebote, Budget, Runden-Timer)", fc=WHITE, ec=BLUE_ACC, title_fs=8.5, body_fs=7.2)
    draw_box(ax, 0.40, 1.80, 2.65, 0.85, "KI-Prinzipal (CEO-Avatar)", "Spatial AudioSource am\nKopf des Verhandlungstisches", fc=TEAL_SOFT, ec=TEAL, title_fs=8.4, body_fs=7.2)

    # Middle: Steuerungs-Middleware
    draw_box(ax, 3.85, 1.55, 3.1, 4.15, "", fc="#EFF6FF", ec=BLUE_ACC, lw=1.6)
    ax.text(5.40, 5.42, "Audio- & State-Middleware", ha="center", va="center", fontsize=9.6, fontweight="bold", color=NAVY)
    ax.text(5.40, 5.10, "(WebSocket / Turn-Taking)", ha="center", va="center", fontsize=8.0, color=SLATE)
    draw_box(ax, 4.05, 3.95, 2.70, 0.85, "Sprechertrennung (VAD)", "Silero VAD / Rederecht-Gate\n(verhindert KI-Verwechslung)", fc=WHITE, ec=BLUE_ACC, title_fs=8.3, body_fs=7.1)
    draw_box(ax, 4.05, 2.88, 2.70, 0.85, "Active Preemption", "Kritisches Spiel-Event →\nsofortiger Sprach-Abbruch", fc=AMBER_SOFT, ec=AMBER, title_fs=8.4, body_fs=7.1)
    draw_box(ax, 4.05, 1.80, 2.70, 0.85, "Kontext- & Rollen-Prompt", "Prinzipal-Zielfunktion +\nRunden-Zusammenfassung", fc=WHITE, ec=NAVY_MID, title_fs=8.3, body_fs=7.1)

    # Right Top: Pfad A (Workshop II 2026 - real durchgeführt)
    draw_box(ax, 7.60, 3.78, 4.80, 1.92, "", fc=AMBER_SOFT, ec=AMBER, lw=1.8)
    ax.text(10.0, 5.42, "Pfad A · Workshop II 2026 (realisiert)", ha="center", va="center", fontsize=9.4, fontweight="bold", color=AMBER)
    ax.text(10.0, 5.12, "Cloud-Echtzeit-API (fiktive Forschungsdaten)", ha="center", va="center", fontsize=7.8, color=NAVY_MID)
    draw_box(ax, 7.82, 3.98, 4.36, 0.94, "OpenAI Realtime API (Speech-to-Speech)",
             "• Schneller Labor-Prototyp, sehr flüssige Stimme\n• Befund: Latenz- & Sprecherverwechslungsrisiko;\n  US-Cloud für echte KMU-Geheimdaten ungeeignet",
             fc=WHITE, ec=AMBER, title_col=NAVY, body_col=SLATE, title_fs=8.2, body_fs=7.0)

    # Right Bottom: Pfad B (KMU Zielarchitektur - On-Premise)
    draw_box(ax, 7.60, 1.55, 4.80, 1.98, "", fc="#F0FDFA", ec=TEAL, lw=1.8)
    ax.text(10.0, 3.26, "Pfad B · KMU-Zielarchitektur (On-Premise)", ha="center", va="center", fontsize=9.4, fontweight="bold", color=TEAL)
    ax.text(10.0, 2.96, "100 % lokal auf Apple Silicon (Mac Studio / MLX)", ha="center", va="center", fontsize=7.8, color=NAVY_MID)
    draw_box(ax, 7.82, 1.74, 4.36, 1.02, "Lokale Open-Weights-Pipeline (ohne Cloud-API)",
             "• Live-Voice: Mistral-Voxtral-24B / GLM-4-Voice (MLX)\n• Episodisches Gedächtnis: Llama-3-70B (5-Min-Reset)\n• Volle DSGVO-Datenhoheit für sensible Betriebsdaten",
             fc=NAVY, ec=NAVY, title_col=WHITE, body_col="#D9E2EC", title_fs=8.1, body_fs=7.0)

    # Arrows
    draw_arrow(ax, (3.27, 4.37), (3.83, 4.37), col=NAVY, lw=1.5)
    draw_arrow(ax, (3.27, 3.30), (3.83, 3.30), col=BLUE_ACC, lw=1.5)
    draw_arrow(ax, (3.83, 2.22), (3.27, 2.22), col=TEAL, lw=1.7)

    draw_arrow(ax, (6.97, 4.55), (7.58, 4.65), col=AMBER, lw=1.6, style="<|-|>")
    draw_arrow(ax, (6.97, 2.65), (7.58, 2.55), col=TEAL, lw=1.6, style="<|-|>")

    # Bottom takeaway bar
    draw_box(ax, 0.2, 0.20, 12.2, 1.02,
             "Zentrale Design-Lehre aus Workshop II (n = 11) für KMU-Projekte mit KI-Avataren",
             "1. Explizite Sprecherzuordnung / Rederecht-Steuerung ist Pflicht (verhindert inhaltliche Verwechslungen).  "
             "2. Für interne Trainings ohne Echtdaten reicht Cloud-Realtime;\n"
             "für vertrauliche Betriebs- oder Kundendaten (Stufe 2/3, Kap. 8) ist eine lokale On-Premise-Pipeline oder EU-gehostete Inferenz zwingend.",
             fc=LIGHT_BG, ec=BORDER, title_col=NAVY, body_col=SLATE, title_fs=8.4, body_fs=7.5)

    save_fig(fig, CHARTS / "ki_avatar_architecture.svg")


def chart_workshop_vergleich_2025_2026():
    """Direkter Vergleich Workshop I (2025, Mensch-Prinzipal, n=15) vs. Workshop II (2026, KI-Prinzipal, n=11)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.suptitle("Jahrgangsvergleich: Workshop I (2025, Mensch) vs. Workshop II (2026, KI-Prinzipal)",
                 fontsize=13.5, fontweight="bold", x=0.02, ha="left", y=1.02, color=NAVY)

    # Panel 1: UEQ-S 8 Items (centered -3 to +3 or raw 1 to 7 — use 1 to 7 consistent with Kap. 6!)
    items = [
        "behindernd ↔ unterstützend",
        "kompliziert ↔ einfach",
        "ineffizient ↔ effizient",
        "verwirrend ↔ übersichtlich",
        "langweilig ↔ spannend",
        "uninteressant ↔ interessant",
        "konventionell ↔ originell",
        "herkömmlich ↔ neuartig",
    ]
    v2025 = [5.67, 5.53, 6.00, 4.93, 6.00, 6.33, 5.73, 6.67]
    v2026 = [4.64, 5.27, 5.18, 5.00, 6.55, 6.36, 5.73, 6.45]

    y = np.arange(len(items))[::-1]
    h = 0.34
    ax1.axhspan(3.5, 7.6, color="#F0F4F8", alpha=0.65, zorder=0)
    ax1.axhspan(-0.6, 3.5, color="#F0FDFA", alpha=0.75, zorder=0)
    ax1.axvline(4.0, color=MUTED, linestyle=":", linewidth=1.1, zorder=1)
    ax1.axvline(4.8, color=TEAL, linestyle="--", linewidth=1.0, alpha=0.5, zorder=1)

    ax1.barh(y + h / 2, [v - 1 for v in v2025], left=1.0, height=h, color=NAVY_MID, alpha=0.88,
             label="2025 · Mensch-Prinzipal (n = 15 · BWL)", zorder=3)
    ax1.barh(y - h / 2, [v - 1 for v in v2026], left=1.0, height=h, color=TEAL, alpha=0.92,
             label="2026 · KI-Prinzipal (n = 11 · Informatik)", zorder=3)

    for yi, a, b in zip(y, v2025, v2026):
        ax1.text(a + 0.08, yi + h / 2, f"{a:.2f}".replace(".", ","), va="center", ha="left", fontsize=7.6, color=NAVY_MID, fontweight="bold")
        ax1.text(b + 0.08, yi - h / 2, f"{b:.2f}".replace(".", ","), va="center", ha="left", fontsize=7.6, color=TEAL, fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels(items, fontsize=8.5, color=NAVY)
    ax1.set_xlim(1.0, 7.85)
    ax1.set_ylim(-0.6, 7.75)
    ax1.set_xticks([1, 2, 3, 4, 5, 6, 7])
    ax1.set_xlabel("UEQ-S Rohwert (1–7 · > 4,8 entspricht > +0,8 = positiv)", fontsize=8.4, color=SLATE)
    ax1.set_title("A · User Experience im Detail (UEQ-S)", fontsize=10.2, fontweight="bold", loc="left", color=NAVY, pad=8)
    ax1.text(7.75, 5.55, "Pragmatisch\n2025: 5,53\n2026: 5,02\n(−0,51)", ha="right", va="center",
             fontsize=7.6, fontweight="bold", color=AMBER,
             bbox=dict(boxstyle="round,pad=0.35", fc=AMBER_SOFT, ec=AMBER, lw=0.9))
    ax1.text(7.75, 1.45, "Hedonisch\n2025: 6,18\n2026: 6,27\n(+0,09)", ha="right", va="center",
             fontsize=7.6, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.35", fc=WHITE, ec=TEAL, lw=0.9))
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="x", linestyle="--", alpha=0.35, color=MUTED)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.14), ncol=1, frameon=False, fontsize=8.2)

    # Panel 2: Kernkennzahlen-Vergleich (ATI-S, Pragmatisch, Hedonisch, FMS Post)
    metrics = [
        "Technikaffinität\nATI-S (1–6)",
        "UEQ-S Pragmat.\nQualität (1–7)",
        "UEQ-S Hedon.\nQualität (1–7)",
        "FMS Post-Wert\nMittelwert (0–20)",
    ]
    m25 = [3.62, 5.53, 6.18, 3.00]
    m26 = [5.03, 5.02, 6.27, 3.18]
    x = np.arange(len(metrics))
    w = 0.34

    b1 = ax2.bar(x - w / 2, m25, width=w, color=NAVY_MID, alpha=0.88, label="2025 (Mensch)", zorder=3)
    b2 = ax2.bar(x + w / 2, m26, width=w, color=TEAL, alpha=0.92, label="2026 (KI-Prinzipal)", zorder=3)

    for bar, val in zip(b1, m25):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.14, f"{val:.2f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=NAVY_MID)
    for bar, val in zip(b2, m26):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.14, f"{val:.2f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=TEAL)

    ax2.annotate("Usability-Paradoxon:\n+1,41 höhere ATI-S,\naber −0,51 niedrigere\nPragmatik (KI/UI)!",
                 xy=(1 + w / 2, 5.52), xytext=(0.15, 7.05),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3),
                 fontsize=7.6, fontweight="bold", color=AMBER,
                 bbox=dict(boxstyle="round,pad=0.35", fc=AMBER_SOFT, ec=AMBER, lw=0.9))

    ax2.set_xticks(x)
    ax2.set_xticklabels(metrics, fontsize=8.1, color=NAVY)
    ax2.set_ylim(0, 8.6)
    ax2.set_ylabel("Mittelwert (jeweilige Skala)", fontsize=8.4, color=SLATE)
    ax2.set_title("B · Kernkennwerte (deskriptiv, ohne E2)", fontsize=10.2, fontweight="bold", loc="left", color=NAVY, pad=8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, color=MUTED)
    ax2.text(0.0, -0.22, "Hinweis: FMS 2025 basiert auf n = 11 vollst. Pre-Post-Paaren (alle 14 Post: 36 % > 0).\n2026 (n = 11): 5/11 Anstieg Pre→Post, 2 Personen FMS ≥ 10 (10 & 12).",
             transform=ax2.transAxes, fontsize=7.3, color=SLATE, style="italic")

    plt.tight_layout()
    save_fig(fig, CHARTS / "workshop_vergleich_2025_2026.svg")


def chart_qualitative_vergleich_2025_2026():
    """Qualitative Inhaltsanalyse im Vergleich: 2025 (102 Aussagen) vs. 2026 (131 Aussagen)."""
    cats = [
        ("Soziale Präsenz (B)", 19.6, 26.7, "Raumgefühl stabil; Vertrauen gespalten (4 pro / 5 contra)"),
        ("Immersion (A)", 28.4, 26.0, "Spaß 11/11; Stress gering (7/11), aber Neuheits-Überforderung"),
        ("Praxispotenzial (D)", 16.7, 22.1, "Neu 2026: Datensicherheit, Hygiene & Personalgespräch-No-Go"),
        ("Technische Umsetzung (E)", 18.6, 16.0, "Fehlende Notizfunktion, Latenz & KI-Sprecherverwechslung"),
        ("Diskussionsszenario (F)", 8.8, 5.3, "Spielerisch im Interview, aber realer Wettkampf mit KI"),
        ("Vergleich Online-Meeting (C)", 7.8, 3.8, "„Persönlicher, aber weniger professionell“ (Avatare)"),
    ]
    fig, ax = plt.subplots(figsize=(10.6, 5.1))
    y = np.arange(len(cats))[::-1]
    h = 0.34

    for i, (name, p25, p26, note) in enumerate(cats):
        yi = y[i]
        ax.barh(yi + h / 2, p25, height=h, color=NAVY_MID, alpha=0.82,
                label="Workshop I · 2025 (102 Aussagen, n = 15)" if i == 0 else None, zorder=3)
        ax.barh(yi - h / 2, p26, height=h, color=TEAL, alpha=0.92,
                label="Workshop II · 2026 (131 Aussagen, n = 11)" if i == 0 else None, zorder=3)
        ax.text(p25 + 0.5, yi + h / 2, f"{p25:.1f} %".replace(".", ","), va="center", ha="left",
                fontsize=7.9, color=NAVY_MID, fontweight="bold")
        ax.text(p26 + 0.5, yi - h / 2, f"{p26:.1f} %".replace(".", ","), va="center", ha="left",
                fontsize=7.9, color=TEAL, fontweight="bold")
        ax.text(33.2, yi, note, va="center", ha="left", fontsize=7.9, color=SLATE,
                bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_BG, ec=BORDER, lw=0.7))

    ax.set_yticks(y)
    ax.set_yticklabels([c[0] for c in cats], fontsize=9.1, fontweight="bold", color=NAVY)
    ax.set_xlim(0, 72)
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xticklabels(["0 %", "10 %", "20 %", "30 %"], fontsize=8.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.38, color=MUTED)
    ax.set_axisbelow(True)

    ax.set_title("Qualitative Inhaltsanalyse im Vergleich: Workshop I (2025) vs. Workshop II (2026)",
                 fontsize=13, fontweight="bold", loc="left", pad=24, color=NAVY)
    ax.text(0, 1.03, "Deduktive Übernahme des Mayring-Kategoriensystems (2025: 102 Aussagen; 2026: 131 Aussagen, personenbezogen protokolliert)",
            transform=ax.transAxes, fontsize=8.4, color=SLATE)
    ax.legend(loc="upper center", bbox_to_anchor=(0.35, -0.11), ncol=2, frameon=False, fontsize=8.5)

    save_fig(fig, CHARTS / "qualitative_vergleich_2025_2026.svg")


def chart_roadmap():
    """5-Phasen-Roadmap zur VR-Einführung in KMU (Kap. 10)."""
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    ax.text(0.15, 3.86, "Fünf-Phasen-Roadmap: Risikoarme VR-Einführung im Mittelstand",
            fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.15, 3.52, "Schrittweiser Prozess mit klaren Prüfpunkten statt teurer Einmalentscheidung (Kap. 10)",
            fontsize=8.7, color=SLATE)

    phases = [
        ("1 · Eignungs-Check", "2–4 Wochen",
         "• Prozess-Engpass wählen\n• Scoring-Matrix (Kap. 10)\n• DSGVO-Check (Kap. 8)", NAVY),
        ("2 · Demonstrator", "1–2 Monate",
         "• Kostenlos testen\n  (MDZ SH / Hochschule)\n• Early Adopters (ATI-S)", NAVY_MID),
        ("3 · Pilotprojekt", "3–6 Monate",
         "• 2–4 Headsets / SaaS\n• Klare KPIs & Hygiene\n• Betriebsrat einbinden", TEAL),
        ("4 · Go / No-Go", "Monat 6",
         "• Echte TCO vs. Nutzen\n• UEQ-S & FMS prüfen\n• Abbruch oder Ausbau", AMBER),
        ("5 · Skalierung", "ab Monat 7",
         "• OpenXR / glTF sichern\n• VR-Champions schulen\n• Kunden & Partner", "#0369A1"),
    ]

    w = 2.22
    gap = 0.28
    start_x = 0.16
    for idx, (title, dur, body, col) in enumerate(phases):
        x = start_x + idx * (w + gap)
        draw_box(ax, x, 2.48, w, 0.78, title, dur,
                 fc=col, ec=col, title_col=WHITE, body_col="#E2E8F0", title_fs=8.5, body_fs=7.6)
        box = FancyBboxPatch((x, 0.35), w, 2.02, boxstyle="round,pad=0.02,rounding_size=0.12",
                             facecolor=LIGHT_BG, edgecolor=BORDER, linewidth=1.1, zorder=2)
        ax.add_patch(box)
        ax.text(x + 0.12, 2.15, body, ha="left", va="top", fontsize=7.5, color=NAVY, linespacing=1.5, zorder=4)
        if idx < len(phases) - 1:
            draw_arrow(ax, (x + w + 0.03, 2.87), (x + w + gap - 0.03, 2.87), col=SLATE, lw=1.6)

    save_fig(fig, CHARTS / "implementation_roadmap.svg")


if __name__ == "__main__":
    optimize_screenshots()
    chart_framework_overview()
    chart_meeting_portfolio()
    chart_atis()
    chart_ueqs()
    chart_fms()
    chart_qualitative()
    chart_dsgvo_tree()
    chart_ki_architecture()
    chart_workshop_vergleich_2025_2026()
    chart_qualitative_vergleich_2025_2026()
    chart_roadmap()
    print("\n✅ Alle Charts, Diagramme und Screenshots erfolgreich erzeugt.")
