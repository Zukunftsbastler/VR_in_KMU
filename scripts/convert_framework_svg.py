#!/usr/bin/env python3
"""
Konvertiert die Original-draw.io-Datei `Framework_v2.drawio.svg` in eine
100 % standardkonforme, leichte, verlustfrei zoombare Vektor-SVG-Datei
(`Buch/assets/framework/framework_vollstaendig_vektor.svg`), die sowohl in
allen Browsern (HTML-Buch) als auch im Typst-PDF (Anhang E) gestochen scharf
ohne `<foreignObject>` und ohne `light-dark(...)`-CSS gerendert wird.
"""

from __future__ import annotations

import re
import textwrap
from pathlib import Path
from lxml import etree

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Framework_v2.drawio.svg"
DST = ROOT / "Buch" / "assets" / "framework" / "framework_vollstaendig_vektor.svg"

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
SVG = f"{{{SVG_NS}}}"


def strip_light_dark(css_or_val: str) -> str:
    """Ersetzt alle `light-dark(a, b)` durch den Light-Mode-Wert `a` (auch bei rgb(...))."""
    out = css_or_val
    pattern = re.compile(r"light-dark\(")
    while True:
        m = pattern.search(out)
        if not m:
            break
        start = m.start()
        idx = m.end()
        depth = 1
        comma_pos = None
        while idx < len(out) and depth > 0:
            ch = out[idx]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "," and depth == 1 and comma_pos is None:
                comma_pos = idx
            idx += 1
        if comma_pos is not None:
            light_val = out[m.end() : comma_pos].strip()
            out = out[:start] + light_val + out[idx:]
        else:
            break
    return out


def extract_lines_from_xhtml(el) -> list[str]:
    """Extrahiert Textzeilen aus einem draw.io-XHTML-div sauber inkl. <br>, <div>, <p>."""
    parts: list[str] = []

    def walk(node):
        tag = node.tag.split("}")[-1].lower() if isinstance(node.tag, str) else ""
        if tag in ("br",):
            parts.append("\n")
            return
        if tag in ("div", "p", "h1", "h2", "h3", "li") and parts and not parts[-1].endswith("\n"):
            parts.append("\n")
        if node.text:
            parts.append(node.text)
        for child in node:
            walk(child)
            if child.tail:
                parts.append(child.tail)
        if tag in ("div", "p", "h1", "h2", "h3", "li") and parts and not parts[-1].endswith("\n"):
            parts.append("\n")

    walk(el)
    raw = "".join(parts)
    # Typo-Korrektur aus Original-draw.io-Datei
    raw = raw.replace("Wirschaftlich", "Wirtschaftlich")
    raw = raw.replace("wirschaftlich", "wirtschaftlich")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in raw.splitlines()]
    lines = [ln for ln in lines if ln]
    return lines


def parse_style_dict(style_str: str) -> dict[str, str]:
    d: dict[str, str] = {}
    for part in style_str.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            d[k.strip().lower()] = v.strip()
    return d


def convert():
    raw_txt = SRC.read_text(encoding="utf-8")
    raw_txt = strip_light_dark(raw_txt)
    # Falls noch color-scheme: light dark im Root-Style steht
    raw_txt = raw_txt.replace("color-scheme: light dark;", "")

    parser = etree.XMLParser(huge_tree=True, remove_blank_text=False)
    root = etree.fromstring(raw_txt.encode("utf-8"), parser=parser)

    # Großes Editor-Attribut `content="<mxfile>..."` entfernen (spart ~150 KB Ballast)
    if "content" in root.attrib:
        del root.attrib["content"]

    # Weißen Hintergrund als explizites <rect> ganz vorne einfügen (garantiert weiß in Typst & Browsern)
    vb = root.attrib.get("viewBox", "0 0 2032 2944").split()
    vb_w, vb_h = vb[2], vb[3]
    bg_rect = etree.Element(SVG + "rect", x="0", y="0", width=vb_w, height=vb_h, fill="#FFFFFF")
    root.insert(0, bg_rect)

    # Alle Attribute in allen Elementen nochmals von light-dark befreien (Safety)
    for el in root.iter():
        for k, v in list(el.attrib.items()):
            if "light-dark(" in v:
                el.attrib[k] = strip_light_dark(v)

    # Alle <switch> mit <foreignObject> durch echte SVG-<text>-Elemente ersetzen
    switches = root.findall(f".//{SVG}switch")
    converted = 0
    for sw in switches:
        fo = sw.find(f"{SVG}foreignObject")
        if fo is None:
            continue

        # Alle verschachtelten divs durchsuchen für Position & Typografie
        divs = list(fo.iter())
        outer_style = {}
        mid_style = {}
        inner_style = {}
        div_els = [d for d in divs if isinstance(d.tag, str) and d.tag.split("}")[-1].lower() == "div"]
        if len(div_els) >= 1:
            outer_style = parse_style_dict(div_els[0].attrib.get("style", ""))
        if len(div_els) >= 2:
            mid_style = parse_style_dict(div_els[1].attrib.get("style", ""))
        if len(div_els) >= 3:
            inner_style = parse_style_dict(div_els[2].attrib.get("style", ""))

        # Koordinaten aus outer_style
        def px(val, default=0.0):
            if not val:
                return default
            m = re.search(r"-?\d+(?:\.\d+)?", val)
            return float(m.group(0)) if m else default

        margin_left = px(outer_style.get("margin-left", "0"))
        padding_top = px(outer_style.get("padding-top", "0"))
        box_w = px(outer_style.get("width", "120"))
        align_items = outer_style.get("align-items", "center")
        justify = outer_style.get("justify-content", "center")
        text_align = mid_style.get("text-align", "center")

        # Typografie
        font_size = px(inner_style.get("font-size", "12"), 12.0)
        # Prüfe ob h1 oder <font size=...> im Inneren vorkommt
        has_h1 = any(isinstance(d.tag, str) and d.tag.split("}")[-1].lower() == "h1" for d in divs)
        if has_h1:
            font_size = max(font_size, 22.0)
        font_weight = inner_style.get("font-weight", "bold" if has_h1 else "normal")
        # Auch <b> / <strong> beachten
        if any(isinstance(d.tag, str) and d.tag.split("}")[-1].lower() in ("b", "strong") for d in divs):
            font_weight = "bold"
        color = inner_style.get("color") or mid_style.get("color") or "#102A43"
        if color.lower() in ("rgb(0, 0, 0)", "#000000", "black"):
            color = "#102A43"

        # Textzeilen extrahieren & ggf. sanft auf Box-Breite umbrechen
        raw_lines = extract_lines_from_xhtml(fo)
        if not raw_lines:
            sw.getparent().remove(sw)
            continue

        # Interne draw.io-Arbeitsnotiz ("Schnellverweise BN_01 ...") aus der Publikationsfassung entfernen
        if raw_lines[0].startswith("Schnellverweise"):
            sw.getparent().remove(sw)
            continue

        # Lange Einzelwörter (z. B. Produktivitätssteigerungspotential) sinnvoll trennen oder Font leicht skalieren
        raw_lines = [
            ln.replace("Produktivitätssteigerungspotential", "Produktivitäts- steigerungspotential")
            .replace("Implementierungsempfehlung", "Implementierungs- empfehlung")
            .replace("Kompetenzentwicklungsmaßnahmen", "Kompetenzentwicklungs- maßnahmen")
            for ln in raw_lines
        ]

        # Zeichenbreite konservativ schätzen (0.56 * font_size) für Zeilenumbruch
        max_chars = max(8, int((box_w - 8) / max(font_size * 0.56, 4.0)))
        wrapped: list[str] = []
        for ln in raw_lines:
            if len(ln) > max_chars and box_w > 30:
                wrapped.extend(textwrap.wrap(ln, width=max_chars, break_long_words=False, break_on_hyphens=True) or [ln])
            else:
                wrapped.append(ln)

        # Falls eine einzelne Zeile noch breiter als die Box ist, Schriftgröße sanft skalieren
        longest = max(len(l) for l in wrapped)
        if box_w > 30 and longest * font_size * 0.56 > (box_w - 6):
            font_size = max(8.5, (box_w - 6) / (longest * 0.56))

        # Horizontale Ankerposition bestimmen
        if text_align == "left" or "flex-start" in justify:
            anchor = "start"
            x_pos = margin_left + 4.0
        elif text_align == "right" or "flex-end" in justify:
            anchor = "end"
            x_pos = margin_left + box_w - 4.0
        else:
            anchor = "middle"
            x_pos = margin_left + box_w / 2.0

        line_h = font_size * 1.22
        total_h = line_h * len(wrapped)
        if "flex-start" in align_items:
            y_start = padding_top + font_size * 0.9
        elif "flex-end" in align_items:
            y_start = padding_top - total_h + font_size * 0.85
        else:
            # Vertikal zentriert um padding_top
            y_start = padding_top - (total_h / 2.0) + font_size * 0.85

        text_el = etree.Element(
            SVG + "text",
            x=f"{x_pos:.1f}",
            y=f"{y_start:.1f}",
            fill=color,
        )
        text_el.set("text-anchor", anchor)
        text_el.set("font-family", "Helvetica Neue, Helvetica, Arial, sans-serif")
        text_el.set("font-size", f"{font_size:.1f}px")
        if font_weight == "bold":
            text_el.set("font-weight", "bold")

        for idx, ln in enumerate(wrapped):
            tspan = etree.SubElement(text_el, SVG + "tspan", x=f"{x_pos:.1f}")
            if idx > 0:
                tspan.set("dy", f"{line_h:.1f}")
            tspan.text = ln

        parent = sw.getparent()
        parent.replace(sw, text_el)
        converted += 1

    # PNG-Bilder (Sterne etc.) behalten wir, entfernen aber eventuell kaputte relative Pfade
    DST.parent.mkdir(parents=True, exist_ok=True)
    out_bytes = etree.tostring(root, xml_declaration=True, encoding="UTF-8")
    DST.write_bytes(out_bytes)
    kb = len(out_bytes) / 1024
    print(f"✓ Konvertiert: {DST.relative_to(ROOT)} ({kb:.0f} KB, {converted} Textblöcke als reine SVG-Vektoren)")


if __name__ == "__main__":
    convert()
