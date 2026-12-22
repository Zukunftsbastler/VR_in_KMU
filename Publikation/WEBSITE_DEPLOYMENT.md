# Veröffentlichungs- & Update-Anleitung für `www.TillAlbert.de`

Das Handbuch wird aus einer einzigen Markdown-Quelle (`Buch/`) mit **Quarto** erzeugt und liefert vollautomatisch sowohl das **statische Online-Handbuch (HTML)** als auch das **E-Mail-/Druck-PDF (Typst)**.

---

## 1. Struktur der erzeugten Publikationsdateien

Nach dem Build (`quarto render Buch/`) liegen alle veröffentlichungsfertigen Dateien in:

- **`Buch/_book/`:** Das komplette, 100 % statische Online-Handbuch (HTML, CSS, JS, Suche, Bilder, SVG-Diagramme) **inklusive** `VR-im-Mittelstand-Handbuch.pdf` (direkt über den Download-Button in der Seitenleiste abrufbar).
- **`Publikation/VR-im-Mittelstand-Handbuch.pdf`:** Kopie des vollständigen Publikations-PDFs (E-Mail-optimiert < 8 MB).
- **`Publikation/VR-im-Mittelstand-Executive-Summary.pdf`:** Eigenständige 2-seitige Management-Kurzfassung als kompakter E-Mail-Appetizer.
- **`Publikation/Flensburger_Hefte_Nr24/`:** Versandfertiges Word-Paket (`.docx`) für das Jackstädt-Zentrum Flensburg (Titelblatt & Impressum, Abstract/Keywords/JEL-Codes sowie vollständiges Manuskript).
- **`Publikation/EMAIL_VORLAGE.md`:** Fertige Anschreiben für Entscheider, Praxispartner und Netzwerke.

---

## 2. Deployment unter `www.tillalbert.de/vr-handbuch/`

Da `Buch/_book/` eine rein statische Website ohne Datenbank und ohne serverseitiges PHP/Node ist, funktioniert das Deployment auf jedem klassischen Webhosting (Strato, Ionos, All-Inkl, Hetzner, Netcup, WordPress-Webspace, Netlify, GitHub Pages etc.):

### Option A: Klassischer Webserver / FTP / SFTP (z. B. parallel zu WordPress oder statischer Seite)
1. Verbinden Sie sich per SFTP/FTP (z. B. FileZilla oder Cyberduck) mit dem Webroot von `www.tillalbert.de`.
2. Legen Sie im Webroot den Unterordner **`vr-handbuch/`** an.
3. Laden Sie den **gesamten Inhalt** von `Buch/_book/` in `vr-handbuch/` hoch.
4. Sofort erreichbar unter:
   - Online-Buch: `https://www.tillalbert.de/vr-handbuch/`
   - Direktlink PDF: `https://www.tillalbert.de/vr-handbuch/VR-im-Mittelstand-Handbuch.pdf`
5. Auf der Startseite bzw. Publikationsseite von `www.tillalbert.de` eine kurze Ankündigungskarte mit Cover (`Buch/assets/cover/cover.jpg`) und Button **„Handbuch online lesen“** → `/vr-handbuch/` verlinken.

### Option B: Git-basiertes Hosting (GitHub Pages / Netlify / Cloudflare Pages)
- Den Ordner `Buch/_book/` als Publish-Directory konfigurieren (oder per `quarto publish gh-pages` / Subdomain `vr.tillalbert.de` per CNAME einbinden).

---

## 3. Spätere Aktualisierungen in einem Schritt ausrollen

Die Auswertungen beider Workshops (2025 & 2026) sind bereits vollständig integriert. Für spätere Ergänzungen (z. B. Entanonymisierung der Vorläufer-Fallstudien oder 2. Auflage):

1. Gewünschte Kapitel in `Buch/` bearbeiten (optional Grafiken über `scripts/generate_assets.py` / `scripts/generate_diagrams_extra.py` aktualisieren).
2. Gesamtbau (Online-Handbuch, Voll-PDF, Executive Summary & Heft-24-Word-Paket) in einem Schritt neu erzeugen:
   ```bash
   python3 scripts/build_publication.py
   ```
3. Inhalt von `Buch/_book/` erneut nach `www.tillalbert.de/vr-handbuch/` hochladen. Fertig!
