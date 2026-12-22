#!/usr/bin/env python3
"""
Ein-Klick-Publikations-Build für „VR im Mittelstand: Investieren oder abwarten?“
(Flensburger Hefte zu Unternehmertum und Mittelstand, Heft Nr. 24, ISSN 2196-3347)

Erzeugt aus der Single Source of Truth (Buch/):
  1. Statisches Online-Handbuch (HTML) in Buch/_book/
  2. Vollständiges Editorial-PDF (Typst) mit Kapiteldeckblättern in
     Buch/_book/VR-im-Mittelstand-Handbuch.pdf & Publikation/VR-im-Mittelstand-Handbuch.pdf
  3. 2-seitige Executive Summary in Publikation/VR-im-Mittelstand-Executive-Summary.pdf
  4. Word-Paket (.docx) für das Jackstädt-Zentrum (Heft Nr. 24) in Publikation/Flensburger_Hefte_Nr24/
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUCH = ROOT / "Buch"
BOOK_OUT = BUCH / "_book"
PUB_OUT = ROOT / "Publikation"

# (rel_path, part_title, unnumbered, chapter_opener_meta)
# chapter_opener_meta = (badge, big_num, leitfrage, fokus_zielgruppe) or None
CHAPTERS = [
    ("index.md", None, True, None),
    ("00_executive_summary.md", None, True, None),
    (
        "01_einfuehrung.md",
        None,
        False,
        (
            "KAPITEL 01",
            "01",
            "Warum stehen viele KMU vor der Frage „Investieren oder abwarten?“ — und wie hilft dieses Handbuch zu einer klaren, risikoarmen Entscheidung?",
            "Geschäftsführung · Inhaber · Projektleitung · Berater",
        ),
    ),
    (
        "02_framework.md",
        None,
        False,
        (
            "KAPITEL 02",
            "02",
            "Welche fünf betrieblichen Prüffelder müssen KMU selbst bewerten, welcher K.o.-Filter gilt vorab — und wo liegen die Grenzen unseres Modells?",
            "Geschäftsführung · Strategische Planung · Projektteam",
        ),
    ),
    (
        "03_betriebswirtschaftlicher_nutzen.md",
        None,
        False,
        (
            "KAPITEL 03",
            "03",
            "Was kostet VR wirklich über drei bis fünf Jahre (TCO) — und ab wann rechnet sich der Einstieg für kleine und mittlere Betriebe?",
            "Geschäftsführung · Controlling · Kaufmännische Leitung",
        ),
    ),
    (
        "04_anwendungsszenarien.md",
        None,
        False,
        (
            "KAPITEL 04",
            "04",
            "Für welche Meetings und Branchenprozesse schafft VR heute schon echten Mehrwert — belegt an norddeutschen und internationalen Praxisfällen?",
            "Fachabteilungen · Vertrieb · Ausbildung · Engineering",
        ),
    ),
    (
        "05_wissenschaftliche_basis.md",
        None,
        False,
        (
            "KAPITEL 05",
            "05",
            "Was belegt die Forschung zu Präsenz, Lernwirksamkeit und Akzeptanz (UTAUT/UTAUT2) — und warum reichen im Feld oft validierte Kurzinstrumente?",
            "Projektleitung · HR/Weiterbildung · Wissenschaft & Beratung",
        ),
    ),
    (
        "06_empirische_untersuchung.md",
        None,
        False,
        (
            "KAPITEL 06",
            "06",
            "Was zeigen unsere eigenen Workshops und Feldtests in Flensburg — inklusive ehrlicher Negativbefunde (LiDAR, EEG) und dem neuen KI-Avatar-Setup?",
            "Entscheider · Projektleitung · Innovationsmanagement",
        ),
    ),
    (
        "07_person_individuum.md",
        None,
        False,
        (
            "KAPITEL 07",
            "07",
            "Wie gewinnen Sie Mitarbeitende und Einmalnutzer für VR — und wie vermeiden Sie Motion Sickness, Überforderung und Akzeptanzhürden?",
            "Geschäftsführung · HR · Teamleitung · Vertrieb/Messe",
        ),
    ),
    (
        "08_technische_implementation.md",
        None,
        False,
        (
            "KAPITEL 08",
            "08",
            "Welche Hardware und Plattform ist 2026 datenschutzkonform (DSGVO, § 203 StGB, ULD SH) — und wie funktionieren VLAN-Sicherheit und Hygiene im Alltag?",
            "IT-Leitung · Datenschutzbeauftragte · Geschäftsführung",
        ),
    ),
    (
        "09_trends.md",
        None,
        False,
        (
            "KAPITEL 09",
            "09",
            "Wie verändern 3D Gaussian Splatting, generative 3D-Modelle (TRELLIS.2) und räumlich verstehende KI (Spatial AI) die VR-Praxis bis 2030?",
            "Geschäftsführung · Innovationsmanagement · IT-Strategie",
        ),
    ),
    (
        "10_implementierungsleitfaden.md",
        None,
        False,
        (
            "KAPITEL 10",
            "10",
            "Wie kommen Sie in fünf klaren Schritten vom K.o.-Prüffilter und Eignungs-Scoring über ein 3–6-monatiges Pilotprojekt zur sicheren Entscheidung?",
            "Projektteam · Geschäftsführung · Betriebsrat",
        ),
    ),
    (
        "Workshop/workshop_szenario.md",
        "Empirischer Workshop & Modell",
        False,
        (
            "WORKSHOP · KAPITEL 11",
            "11",
            "Wie war unser VR-Verhandlungsworkshop technisch und methodisch in sieben Phasen aufgebaut — und was wurde im laufenden Betrieb beobachtet?",
            "Methodisch Interessierte · Forschung · Pilot-Moderatoren",
        ),
    ),
    (
        "Workshop/spieltheorie.md",
        None,
        False,
        (
            "WORKSHOP · KAPITEL 12",
            "12",
            "Wie modelliert das Principal-Agent-Verhandlungsspiel Zielkonflikte unter Zeitdruck — und welche der 18 Hypothesen wurden qualitativ bestätigt?",
            "Forschung · Wirtschaftswissenschaft · Vertiefung",
        ),
    ),
    ("Anhang/A_glossar.md", "Praxis-Anhänge", False, None),
    ("Anhang/B_checklisten.md", None, False, None),
    ("Anhang/C_messinstrumente.md", None, False, None),
    ("Anhang/D_ressourcen.md", None, False, None),
    ("Anhang/E_framework_gesamtuebersicht.md", None, False, None),
    ("references.md", None, True, None),
]


def parse_chapter(path: Path):
    txt = path.read_text(encoding="utf-8").strip()
    title = path.stem
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", txt, re.S)
    if m:
        fm, body = m.group(1), m.group(2).strip()
        tm = re.search(r'^title:\s*"?(.+?)"?\s*$', fm, re.M)
        if tm:
            title = tm.group(1).strip()
    else:
        body = txt

    # Remove HTML-only blocks cleanly for Typst
    body = re.sub(
        r":::\s*\{\.content-visible\s+when-format=\"html\"\}.*?:::\s*",
        "",
        body,
        flags=re.S,
    )

    # Convert Quarto callouts to native offline Nordic Editorial Typst blocks
    def _callout_to_typst(match):
        ctype = match.group(1)
        ctitle = match.group(2) or {
            "note": "Hinweis",
            "tip": "Praxis-Tipp",
            "warning": "Warnhinweis",
            "important": "Wichtig",
        }.get(ctype, "Hinweis")
        inner = match.group(3).strip()
        palette = {
            "note": ("#F4F7FA", "#102A43"),
            "tip": ("#F0FDFA", "#0F766E"),
            "warning": ("#FFFBEB", "#B45309"),
            "important": ("#FEF2F2", "#B91C1C"),
        }
        bg, accent = palette.get(ctype, ("#F4F7FA", "#102A43"))
        safe_title = ctitle.replace('"', '\\"')
        return (
            f'\n```{{=typst}}\n'
            f'#block(width: 100%, breakable: true, fill: rgb("{bg}"), '
            f'stroke: (left: 3.5pt + rgb("{accent}"), rest: 0.5pt + rgb("#D9E2EC")), '
            f'radius: (right: 4pt), inset: 10pt)[\n'
            f'#text(weight: "bold", fill: rgb("{accent}"), size: 9.6pt)[{safe_title}]\n'
            f'#v(3pt)\n'
            f'```\n\n'
            f'{inner}\n\n'
            f'```{{=typst}}\n'
            f']\n'
            f'```\n'
        )

    body = re.sub(
        r':::\s*\{\.callout-(note|tip|warning|important)(?:\s+title="([^"]*)")?\}\s*\n(.*?)\n:::',
        _callout_to_typst,
        body,
        flags=re.S,
    )

    # Rewrite relative links to other chapter .md files to clean italic references
    body = re.sub(r"\[([^\]]+)\]\((?:Workshop|Anhang)/[^)]+\.md\)", r"*\1*", body)
    return title, body.strip()


def make_chapter_opener(badge: str, big_num: str, title: str, leitfrage: str, zielgruppe: str) -> str:
    """Erzeugt ein hochwertiges, nordisch-klares Kapiteldeckblatt in Typst."""
    safe_title = title.replace("[", "\\[").replace("]", "\\]")
    safe_q = leitfrage.replace("[", "\\[").replace("]", "\\]")
    safe_z = zielgruppe.replace("[", "\\[").replace("]", "\\]")
    return (
        f'\n```{{=typst}}\n'
        f'#page(header: none, footer: none, numbering: none)[\n'
        f'  #v(1.2cm)\n'
        f'  #text(size: 8.5pt, weight: "bold", fill: rgb("#486581"), tracking: 1.4pt)[FLENSBURGER HEFTE ZU UNTERNEHMERTUM UND MITTELSTAND · HEFT NR. 24]\n'
        f'  #v(4pt)\n'
        f'  #line(length: 100%, stroke: 0.7pt + rgb("#D9E2EC"))\n'
        f'  #v(2.6cm)\n'
        f'  #align(right)[\n'
        f'    #text(size: 92pt, weight: "bold", fill: rgb("#E6EEF5"))[{big_num}]\n'
        f'  ]\n'
        f'  #v(-2.8cm)\n'
        f'  #text(size: 10pt, weight: "bold", fill: rgb("#0F766E"), tracking: 1.8pt)[{badge}]\n'
        f'  #v(8pt)\n'
        f'  #text(size: 26pt, weight: "bold", fill: rgb("#102A43"))[{safe_title}]\n'
        f'  #v(12pt)\n'
        f'  #line(length: 34%, stroke: 3pt + rgb("#0F766E"))\n'
        f'  #v(1.8cm)\n'
        f'  #block(\n'
        f'    width: 100%,\n'
        f'    fill: rgb("#F4F7FA"),\n'
        f'    stroke: (left: 3.5pt + rgb("#102A43"), rest: 0.5pt + rgb("#D9E2EC")),\n'
        f'    radius: (right: 5pt),\n'
        f'    inset: 14pt,\n'
        f'  )[\n'
        f'    #text(size: 8.5pt, weight: "bold", fill: rgb("#0F766E"), tracking: 1.0pt)[LEITFRAGE DIESES KAPITELS]\n'
        f'    #v(6pt)\n'
        f'    #set par(justify: false, leading: 0.75em)\n'
        f'    #text(size: 11.2pt, fill: rgb("#102A43"))[{safe_q}]\n'
        f'    #v(10pt)\n'
        f'    #text(size: 8.3pt, fill: rgb("#486581"))[*Besonders relevant für:* {safe_z}]\n'
        f'  ]\n'
        f'  #v(1fr)\n'
        f'  #line(length: 100%, stroke: 0.5pt + rgb("#D9E2EC"))\n'
        f'  #v(4pt)\n'
        f'  #set text(size: 8pt, fill: rgb("#627D98"))\n'
        f'  #grid(\n'
        f'    columns: (1fr, auto),\n'
        f'    [VR im Mittelstand: Investieren oder abwarten?],\n'
        f'    [Albert · Grebe · Jatzke · Hochschule Flensburg],\n'
        f'  )\n'
        f']\n'
        f'```\n'
    )


def build_combined_qmd() -> Path:
    parts = [
        """---
lang: de
bibliography: literatur.bib
citeproc: true
format:
  typst:
    cite-method: citeproc
    output-file: "VR-im-Mittelstand-Handbuch.pdf"
    papersize: a4
    margin:
      x: 2.2cm
      y: 2.3cm
    mainfont: "Helvetica Neue"
    fontsize: 10pt
    linestretch: 1.32
    toc: false
    number-sections: true
    section-numbering: "1.1.1"
    include-in-header: theme/typst-style.typ
    include-before-body: theme/typst-cover.typ
---
"""
    ]

    for rel, part_title, unnumbered, opener in CHAPTERS:
        p = BUCH / rel
        title, body = parse_chapter(p)
        if part_title:
            parts.append(
                f'\n```{{=typst}}\n#page(header: none, footer: none, numbering: none)[\n'
                f'  #v(1fr)\n'
                f'  #align(center)[\n'
                f'    #text(size: 9.5pt, weight: "bold", fill: rgb("#0F766E"), tracking: 2.0pt)[ABSCHNITT]\n'
                f'    #v(10pt)\n'
                f'    #text(size: 24pt, weight: "bold", fill: rgb("#102A43"))[{part_title}]\n'
                f'    #v(14pt)\n'
                f'    #line(length: 35%, stroke: 2.5pt + rgb("#0F766E"))\n'
                f'  ]\n'
                f'  #v(1.2fr)\n'
                f']\n```\n'
            )
        if opener is not None:
            badge, big_num, leitfrage, zielgruppe = opener
            parts.append(make_chapter_opener(badge, big_num, title, leitfrage, zielgruppe))
        else:
            parts.append('\n```{=typst}\n#pagebreak(weak: true)\n```\n')

        if rel == "Anhang/E_framework_gesamtuebersicht.md":
            # Eigene, maximal ausgenutzte digitale Einzelseite mit verlustfreier Vektorgrafik!
            parts.append(
                '\n```{=typst}\n'
                '#page(margin: (x: 0.8cm, top: 0.9cm, bottom: 0.8cm), header: none, footer: none, numbering: none)[\n'
                '  #block(width: 100%, inset: (bottom: 4pt), stroke: (bottom: 1.4pt + rgb("#0F766E")))[\n'
                '    #show heading.where(level: 1): it => text(size: 12.5pt, weight: "bold", fill: rgb("#102A43"))[#it.body]\n'
                '    #grid(\n'
                '      columns: (1fr, auto),\n'
                '      align: bottom,\n'
                '      [#heading(level: 1, numbering: none)[Anhang E: Vollständiges Framework (Digitale Gesamtansicht)]],\n'
                '      [#text(size: 7.4pt, fill: rgb("#486581"))[Verlustfreie Vektorgrafik · für digitalen PDF-Zoom optimiert]],\n'
                '    )\n'
                '  ]\n'
                '  #v(4pt)\n'
                '  #align(center + horizon)[\n'
                '    #image("assets/framework/framework_vollstaendig_vektor.svg", width: 100%, height: 89%, fit: "contain")\n'
                '  ]\n'
                '  #v(2pt)\n'
                '  #align(center)[\n'
                '    #text(size: 6.9pt, fill: rgb("#627D98"))[Sieben-Domänen-Framework (Gesamtmodell) · Rot: Strukturbeziehung („hat“) · Grün: Wirkbeziehung („beeinflusst“) · Stern: Kernfokus · Interaktiv zoombar: www.TillAlbert.de/vr-handbuch/]\n'
                '  ]\n'
                ']\n'
                '```\n'
            )
            continue

        suffix = " {.unnumbered}" if unnumbered else ""
        parts.append(f"\n# {title}{suffix}\n\n{body}\n")

    out_qmd = BUCH / "_full_handbuch_pdf.qmd"
    out_qmd.write_text("\n".join(parts), encoding="utf-8")
    return out_qmd


def parse_chapter_for_docx(path: Path):
    """Liest ein Kapitel für den sauberen Quarto-DOCX-Export (Word-kompatible PNGs, native Callouts)."""
    txt = path.read_text(encoding="utf-8").strip()
    title = path.stem
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", txt, re.S)
    if m:
        fm, body = m.group(1), m.group(2).strip()
        tm = re.search(r'^title:\s*"?(.+?)"?\s*$', fm, re.M)
        if tm:
            title = tm.group(1).strip()
    else:
        body = txt

    # HTML-only Blöcke (z. B. Cover-Img im Vorwort, rohe drawio-SVG) ausblenden
    body = re.sub(
        r":::\s*\{\.content-visible\s+when-format=\"html\"\}.*?:::\s*",
        "",
        body,
        flags=re.S,
    )

    # SVG-Bildpfade für maximale Microsoft-Word-Kompatibilität auf PNG-Geschwister umbiegen
    def _svg_to_png(match):
        rel_svg = match.group(1)
        png_cand = BUCH / (rel_svg[:-4] + ".png")
        if png_cand.exists():
            return f"({rel_svg[:-4]}.png)"
        return match.group(0)

    body = re.sub(r"\((assets/[^)]+\.svg)\)", _svg_to_png, body)

    # Relative Links auf andere Kapitel-MDs in saubere kursive Verweise umwandeln
    body = re.sub(r"\[([^\]]+)\]\((?:Workshop|Anhang)/[^)]+\.md\)", r"*\1*", body)
    return title, body.strip()


def build_combined_docx_qmd() -> Path:
    parts = [
        """---
title: "VR im Mittelstand: Investieren oder abwarten?"
subtitle: "Eine praxisorientierte Entscheidungshilfe für kleine und mittlere Unternehmen · Flensburger Hefte zu Unternehmertum und Mittelstand, Heft Nr. 24 (ISSN 2196-3347)"
author:
  - "Prof. Dr. Till Albert"
  - "Robin Grebe"
  - "Phillip Jatzke"
date: "2026-12-21"
date-format: "MMMM YYYY"
lang: de
bibliography: literatur.bib
citeproc: true
format:
  docx:
    cite-method: citeproc
    output-file: "Flensburger_Heft_24_VR_im_Mittelstand_Manuskript.docx"
    toc: true
    toc-depth: 2
    toc-title: "Inhaltsverzeichnis"
    number-sections: true
    highlight-style: github
---
"""
    ]

    for rel, part_title, unnumbered, opener in CHAPTERS:
        p = BUCH / rel
        title, body = parse_chapter_for_docx(p)
        if part_title:
            parts.append(f"\n\\newpage\n\n# {part_title} {{.unnumbered}}\n")
        suffix = " {.unnumbered}" if unnumbered else ""
        parts.append(f"\n\\newpage\n\n# {title}{suffix}\n\n{body}\n")

    out_qmd = BUCH / "_full_handbuch_docx.qmd"
    out_qmd.write_text("\n".join(parts), encoding="utf-8")
    return out_qmd


def run(cmd, cwd=ROOT):
    print(f"→ {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=cwd)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main():
    PUB_OUT.mkdir(parents=True, exist_ok=True)
    heft_dir = PUB_OUT / "Flensburger_Hefte_Nr24"
    heft_dir.mkdir(parents=True, exist_ok=True)
    pdf_only = "--pdf-only" in sys.argv
    docx_only = "--docx-only" in sys.argv

    # 1. HTML Web-Buch rendern
    if not pdf_only and not docx_only:
        print("\n=== 1/4 · Quarto HTML Web-Buch rendern ===")
        run(["quarto", "render", "Buch/", "--to", "html"])
        # Sicherstellen, dass die reine Vektor-SVG für Anhang E (Raw-HTML-Viewer) im _book liegt
        fw_vec = BUCH / "assets" / "framework" / "framework_vollstaendig_vektor.svg"
        if fw_vec.exists():
            dst_fw = BOOK_OUT / "assets" / "framework"
            dst_fw.mkdir(parents=True, exist_ok=True)
            shutil.copy2(fw_vec, dst_fw / fw_vec.name)

    # 2. Kombiniertes Typst-Voll-PDF rendern
    if not docx_only:
        print("\n=== 2/4 · Vollständiges Publikations-PDF (Typst) rendern ===")
        qmd = build_combined_qmd()
        try:
            run(["quarto", "render", str(qmd.name), "--to", "typst"], cwd=BUCH)
            pdf_built = None
            for cand in (
                BUCH / "VR-im-Mittelstand-Handbuch.pdf",
                BUCH / "_full_handbuch_pdf.pdf",
                BOOK_OUT / "VR-im-Mittelstand-Handbuch.pdf",
                BOOK_OUT / "_full_handbuch_pdf.pdf",
            ):
                if cand.exists():
                    pdf_built = cand
                    break
            if pdf_built is None:
                raise FileNotFoundError("Erzeugte PDF-Datei nicht gefunden.")
            shutil.copy2(pdf_built, BOOK_OUT / "VR-im-Mittelstand-Handbuch.pdf")
            shutil.copy2(pdf_built, PUB_OUT / "VR-im-Mittelstand-Handbuch.pdf")
            if pdf_built.parent == BUCH:
                pdf_built.unlink()
        finally:
            if qmd.exists():
                qmd.unlink()

        # 3. 2-seitige Executive Summary kompilieren
        print("\n=== 3/4 · 2-seitige Executive Summary (Typst) kompilieren ===")
        run([
            "quarto", "typst", "compile",
            "Publikation/executive_summary.typ",
            "Publikation/VR-im-Mittelstand-Executive-Summary.pdf",
        ])
        shutil.copy2(
            PUB_OUT / "VR-im-Mittelstand-Executive-Summary.pdf",
            BOOK_OUT / "VR-im-Mittelstand-Executive-Summary.pdf",
        )

    # 4. Word-Paket für Jackstädt-Zentrum (Flensburger Hefte Nr. 24)
    if not pdf_only:
        print("\n=== 4/4 · Word-Ausgabe (.docx) für Flensburger Hefte Nr. 24 rendern ===")
        run(["python3", "scripts/generate_flensburger_heft_docx.py"])
        dqmd = build_combined_docx_qmd()
        try:
            run(["quarto", "render", str(dqmd.name), "--to", "docx"], cwd=BUCH)
            docx_built = None
            for cand in (
                BUCH / "Flensburger_Heft_24_VR_im_Mittelstand_Manuskript.docx",
                BUCH / "_full_handbuch_docx.docx",
                BOOK_OUT / "Flensburger_Heft_24_VR_im_Mittelstand_Manuskript.docx",
            ):
                if cand.exists():
                    docx_built = cand
                    break
            if docx_built is None:
                raise FileNotFoundError("Erzeugte DOCX-Datei nicht gefunden.")
            target_docx = heft_dir / "Flensburger_Heft_24_VR_im_Mittelstand_Manuskript.docx"
            shutil.copy2(docx_built, target_docx)
            if docx_built.parent in (BUCH, BOOK_OUT):
                docx_built.unlink()
        finally:
            if dqmd.exists():
                dqmd.unlink()

    print(f"\n✅ Publikations-Build abgeschlossen!")
    if (PUB_OUT / "VR-im-Mittelstand-Handbuch.pdf").exists():
        full_mb = (PUB_OUT / "VR-im-Mittelstand-Handbuch.pdf").stat().st_size / (1024 * 1024)
        print(f"   • Online-Buch:        Buch/_book/index.html")
        print(f"   • Voll-PDF:           Publikation/VR-im-Mittelstand-Handbuch.pdf ({full_mb:.2f} MB)")
    if (PUB_OUT / "VR-im-Mittelstand-Executive-Summary.pdf").exists():
        exec_kb = (PUB_OUT / "VR-im-Mittelstand-Executive-Summary.pdf").stat().st_size / 1024
        print(f"   • Executive Summary:  Publikation/VR-im-Mittelstand-Executive-Summary.pdf ({exec_kb:.0f} KB)")
    ms_docx = heft_dir / "Flensburger_Heft_24_VR_im_Mittelstand_Manuskript.docx"
    if ms_docx.exists():
        docx_mb = ms_docx.stat().st_size / (1024 * 1024)
        print(f"   • Heft 24 Word-Paket: Publikation/Flensburger_Hefte_Nr24/ (Manuskript {docx_mb:.2f} MB + Titelblatt + Abstract/JEL)")


if __name__ == "__main__":
    main()
