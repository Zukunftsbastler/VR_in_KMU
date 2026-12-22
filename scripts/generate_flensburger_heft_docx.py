#!/usr/bin/env python3
"""
Erzeugt die offiziellen Word-Dokumente (.docx) für das Jackstädt-Zentrum Flensburg
(Flensburger Hefte zu Unternehmertum und Mittelstand, Heft Nr. 24) direkt aus
Kerstins Original-Vorlagen unter vollständigem Erhalt von Logo, Styles und Layout.
"""

from __future__ import annotations

import copy
import glob
import zipfile
from pathlib import Path
from lxml import etree

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "Publikation" / "Flensburger_Hefte_Nr24"
TPL_DIR = OUT_DIR / "Vorlagen"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
W = f"{{{W_NS}}}"


def w_el(tag: str, **attrs):
    el = etree.Element(W + tag)
    for k, v in attrs.items():
        el.set(W + k, v)
    return el


def set_paragraph_runs(p, runs_spec):
    """Ersetzt alle Runs/proofErr in Absatz p unter Beibehaltung von pPr."""
    ppr = p.find(W + "pPr")
    for child in list(p):
        if child is not ppr:
            p.remove(child)
    for spec in runs_spec:
        r = w_el("r")
        rpr = spec.get("rpr")
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        if spec.get("br_before"):
            r.append(w_el("br"))
        text = spec.get("text", "")
        if text:
            t = w_el("t")
            if text.startswith(" ") or text.endswith(" "):
                t.set(XML_SPACE, "preserve")
            t.text = text
            r.append(t)
        if spec.get("br_after"):
            r.append(w_el("br"))
        p.append(r)


def save_docx_with_xml(src_docx: Path, dst_docx: Path, replacements: dict[str, bytes]):
    dst_docx.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(src_docx, "r") as zin:
        with zipfile.ZipFile(dst_docx, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename in replacements:
                    zout.writestr(item, replacements[item.filename])
                else:
                    zout.writestr(item, zin.read(item.filename))


def update_core_and_app_props(src_docx: Path, title: str, subject: str, creator: str) -> dict[str, bytes]:
    """Aktualisiert docProps/core.xml (DataBinding für Word-SDTs!) und docProps/app.xml."""
    updates: dict[str, bytes] = {}
    with zipfile.ZipFile(src_docx, "r") as zin:
        if "docProps/core.xml" in zin.namelist():
            core = etree.fromstring(zin.read("docProps/core.xml"))
            dc = "http://purl.org/dc/elements/1.1/"
            cp = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
            for tag, val in (("title", title), ("subject", subject), ("creator", creator)):
                el = core.find(f"{{{dc}}}{tag}")
                if el is None:
                    el = etree.SubElement(core, f"{{{dc}}}{tag}")
                el.text = val
            mod = core.find(f"{{{cp}}}lastModifiedBy")
            if mod is not None:
                mod.text = "Prof. Dr. Till Albert"
            updates["docProps/core.xml"] = etree.tostring(
                core, xml_declaration=True, encoding="UTF-8", standalone=True
            )
        if "docProps/app.xml" in zin.namelist():
            app_xml = zin.read("docProps/app.xml").decode("utf-8")
            app_xml = app_xml.replace(
                "Titel xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", title
            )
            updates["docProps/app.xml"] = app_xml.encode("utf-8")
    return updates


def build_titelblatt_impressum():
    matches = sorted(TPL_DIR.glob("*Titelblatt*.docx"))
    if not matches:
        raise FileNotFoundError(f"Titelblatt-Vorlage nicht gefunden in {TPL_DIR}")
    src = matches[0]
    dst = OUT_DIR / "Flensburger_Heft_24_Titelblatt_Impressum.docx"

    with zipfile.ZipFile(src, "r") as zin:
        root = etree.fromstring(zin.read("word/document.xml"))

    ps = root.findall(f".//{W}p")

    def p_text(p):
        return "".join(t.text or "" for t in p.findall(f".//{W}t"))

    def first_rpr(p):
        r = p.find(W + "r")
        return r.find(W + "rPr") if r is not None else None

    for p in ps:
        txt = p_text(p).strip()

        # 1. Titel
        if txt.startswith("Titel"):
            rpr = first_rpr(p)
            set_paragraph_runs(
                p,
                [
                    {
                        "rpr": rpr,
                        "text": "VR im Mittelstand: Investieren oder abwarten?",
                    }
                ],
            )

        # 2. Untertitel
        elif txt == "Untertitel":
            rpr = first_rpr(p)
            # Dezente Größe (14pt = sz 28), damit der Untertitel harmonisch auf 2 Zeilen sitzt
            if rpr is not None:
                rpr = copy.deepcopy(rpr)
                for tag in ("sz", "szCs"):
                    el = rpr.find(W + tag)
                    if el is not None:
                        el.set(W + "val", "28")
            set_paragraph_runs(
                p,
                [
                    {
                        "rpr": rpr,
                        "text": "Ein praxisorientiertes Forschungshandbuch für kleine und mittlere Unternehmen",
                    }
                ],
            )

        # 3. Autoren auf Titelblatt
        elif txt == "Autor XXX":
            rpr = first_rpr(p)
            set_paragraph_runs(
                p,
                [
                    {
                        "rpr": rpr,
                        "text": "Prof. Dr. Till Albert · Robin Grebe · Phillip Jatzke",
                    }
                ],
            )

        # 4. Heft Nr. 24
        elif txt.startswith("Heft Nr."):
            rpr = first_rpr(p)
            set_paragraph_runs(p, [{"rpr": rpr, "text": "Heft Nr. 24"}])

        # 5. Impressum: Autoren
        elif txt.startswith("Autoren"):
            u_rpr = w_el("rPr")
            u_rpr.append(w_el("u", val="single"))
            set_paragraph_runs(
                p,
                [
                    {"rpr": u_rpr, "text": "Autoren"},
                    {"br_before": True, "text": "Prof. Dr. Till Albert"},
                    {"br_before": True, "text": "Robin Grebe"},
                    {"br_before": True, "text": "Phillip Jatzke"},
                ],
            )

        # 6. Impressum: Stand
        elif txt.startswith("Stand"):
            u_rpr = w_el("rPr")
            u_rpr.append(w_el("u", val="single"))
            set_paragraph_runs(
                p,
                [
                    {"rpr": u_rpr, "text": "Stand"},
                    {"br_before": True, "text": "Dezember 2026"},
                ],
            )

        # 7. Impressum: Förderhinweis & Lizenz direkt nach ISSN (auf Seite 2 bleibend)
        elif txt.startswith("ISSN"):
            parent = p.getparent()
            idx = list(parent).index(p)

            def make_impressum_block(label: str, line1: str, line2: str | None = None):
                new_p = w_el("p")
                ppr = w_el("pPr")
                ppr.append(w_el("spacing", before="160", after="0"))
                new_p.append(ppr)
                u_rpr = w_el("rPr")
                u_rpr.append(w_el("u", val="single"))
                runs = [
                    {"rpr": u_rpr, "text": label},
                    {"br_before": True, "text": line1},
                ]
                if line2:
                    runs.append({"br_before": True, "text": line2})
                set_paragraph_runs(new_p, runs)
                return new_p

            foerder_p = make_impressum_block(
                "Förderhinweis",
                "Gefördert durch das Land Schleswig-Holstein (FKZ III 504-15449/2023)",
            )
            lizenz_p = make_impressum_block(
                "Lizenz & Online-Ausgabe",
                "CC BY-SA 4.0 (Creative Commons Namensnennung – Weitergabe unter gleichen Bedingungen)",
                "Online-Fassung: www.TillAlbert.de/vr-handbuch/",
            )
            parent.insert(idx + 1, foerder_p)
            parent.insert(idx + 2, lizenz_p)

    # Leere Füllabsätze auf Seite 2 etwas straffen, damit Seite 2 nicht auf Seite 3 überläuft
    body = root.find(W + "body")
    children = list(body)
    impressum_seen = False
    empty_streak = 0
    for child in children:
        if child.tag != W + "p":
            continue
        t = p_text(child).strip()
        if t == "Impressum":
            impressum_seen = True
            empty_streak = 0
            continue
        if impressum_seen:
            if not t:
                empty_streak += 1
                # Maximal 2 Leerzeilen in Folge nach Impressum-Überschrift, sonst maximal 1
                if empty_streak > 2:
                    body.remove(child)
            else:
                empty_streak = 0

    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    replacements = {"word/document.xml": new_xml}
    replacements.update(
        update_core_and_app_props(
            src,
            title="VR im Mittelstand: Investieren oder abwarten?",
            subject="Ein praxisorientiertes Forschungshandbuch für kleine und mittlere Unternehmen",
            creator="Prof. Dr. Till Albert · Robin Grebe · Phillip Jatzke",
        )
    )
    save_docx_with_xml(src, dst, replacements)
    print(f"✓ Erstellt: {dst.relative_to(ROOT)}")


def build_abstract_jel_keywords():
    src = TPL_DIR / "Abstract_JEL-Codes_Stichworte.docx"
    dst = OUT_DIR / "Flensburger_Heft_24_Abstract_JEL_Keywords.docx"

    with zipfile.ZipFile(src, "r") as zin:
        root = etree.fromstring(zin.read("word/document.xml"))

    body = root.find(W + "body")
    ps = root.findall(f".//{W}p")

    def p_text(p):
        return "".join(t.text or "" for t in p.findall(f".//{W}t"))

    abstract_text = (
        "Kleine und mittlere Unternehmen (KMU) stehen angesichts von Fachkräftemangel, "
        "Kostendruck und raschem technologischem Wandel vor der Frage, ob sich Investitionen "
        "in Virtual Reality (VR) bereits rechnen oder ob Abwarten die wirtschaftlichere Option "
        "ist. Das vorliegende Praxishandbuch entstand im vom Land Schleswig-Holstein geförderten "
        "Forschungsprojekt „VR im Mittelstand“ (FKZ III 504-15449/2023) am Dr. Werner "
        "Jackstädt-Zentrum der Hochschule Flensburg. Auf Grundlage eines eigens entwickelten "
        "Sieben-Domänen-Frameworks, einer systematischen Literaturauswertung, regionaler "
        "Praxisbeispiele aus Norddeutschland sowie eigener Feldexperimente — darunter 3D-Raumerfassung, "
        "Consumer-EEG, 360°-Inspektion sowie zwei VR-Verhandlungsworkshops (2025 mit menschlichem "
        "Prinzipal, n = 15; 2026 mit KI-gesteuertem Prinzipal via OpenAI Realtime API, n = 11; "
        "insgesamt 233 kodierte Interviewaussagen) — liefert der Leitfaden eine fundierte "
        "Entscheidungsgrundlage für die mittelständische Praxis. Die Ergebnisse zeigen ein "
        "differenziertes Bild: Für Routine-Besprechungen ist VR Videokonferenzen derzeit unterlegen, "
        "während räumlich komplexe Einsatzfelder (3D-Konstruktion, Sicherheitstraining, Fernwartung, "
        "Produktpräsentation und KI-gestützte Verhandlungssimulationen) klare Mehrwerte bieten. "
        "Gleichzeitig belegen beide Studien, dass pragmatische Bedienbarkeit, Datenschutz und "
        "Geheimnisschutz (DSGVO, § 203 StGB), Gerätehygiene sowie Motion Sickness über den "
        "Praxiserfolg entscheiden. Das Handbuch übersetzt diese Befunde in einen zweistufigen "
        "Entscheidungsprozess aus K.o.-Prüffilter, Scoring-Modell, realistischen TCO-/ROI-Szenarien "
        "und einer 12-Monats-Pilot-Roadmap."
    )

    keywords_text = (
        "Virtual Reality, Mittelstand, KMU, Technologieadoption, Investitionsentscheidung, "
        "Digitalisierung, Datenschutz, KI-Avatare"
    )

    jel_items = [
        ("O33:", " Technologischer Wandel: Entscheidungen und Konsequenzen; Diffusionsprozesse"),
        ("O32:", " Management technologischer Innovationen sowie Forschung und Entwicklung"),
        ("M15:", " IT-Management"),
        ("L26:", " Unternehmertum"),
        ("D22:", " Unternehmensverhalten: empirische Analyse"),
    ]

    # Vorhandene Bullet-Absätze sammeln und gezielt ersetzen
    bullet_ps = []
    for p in ps:
        txt = p_text(p).strip()
        if txt.startswith("Die deutsch-dänische Grenzregion"):
            rpr = p.find(W + "r").find(W + "rPr")
            set_paragraph_runs(p, [{"rpr": rpr, "text": abstract_text}])
        elif txt.startswith("Fachkräftesicherung"):
            rpr = p.find(W + "r").find(W + "rPr")
            set_paragraph_runs(p, [{"rpr": rpr, "text": keywords_text}])
        elif any(txt.startswith(code) for code in ("J61:", "J63:", "M51:", "R23:")):
            bullet_ps.append(p)

    # 5 JEL-Einträge im exakten Bullet-Format (4 bestehende + 1 geklonter Absatz)
    if bullet_ps:
        template_bullet = copy.deepcopy(bullet_ps[-1])
        r_bold_rpr = template_bullet.findall(W + "r")[0].find(W + "rPr")
        r_norm_rpr = template_bullet.findall(W + "r")[1].find(W + "rPr")

        # 4 bestehende überschreiben
        for idx, (code, desc) in enumerate(jel_items[: len(bullet_ps)]):
            set_paragraph_runs(
                bullet_ps[idx],
                [
                    {"rpr": r_bold_rpr, "text": code},
                    {"rpr": r_norm_rpr, "text": desc},
                ],
            )
        # Weitere JEL-Codes direkt dahinter einfügen
        last_p = bullet_ps[-1]
        for code, desc in jel_items[len(bullet_ps) :]:
            new_p = copy.deepcopy(template_bullet)
            set_paragraph_runs(
                new_p,
                [
                    {"rpr": r_bold_rpr, "text": code},
                    {"rpr": r_norm_rpr, "text": desc},
                ],
            )
            parent = last_p.getparent()
            parent.insert(list(parent).index(last_p) + 1, new_p)
            last_p = new_p

    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    replacements = {"word/document.xml": new_xml}
    replacements.update(
        update_core_and_app_props(
            src,
            title="Abstract, Keywords & JEL-Codes – Flensburger Hefte Nr. 24",
            subject="VR im Mittelstand: Investieren oder abwarten?",
            creator="Prof. Dr. Till Albert · Robin Grebe · Phillip Jatzke",
        )
    )
    save_docx_with_xml(src, dst, replacements)
    print(f"✓ Erstellt: {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    build_titelblatt_impressum()
    build_abstract_jel_keywords()
