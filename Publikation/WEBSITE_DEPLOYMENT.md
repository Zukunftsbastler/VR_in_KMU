# Veröffentlichungs- & Update-Anleitung für `www.TillAlbert.de`

Das Handbuch wird aus einer einzigen Markdown-Quelle (`Buch/`) mit **Quarto** erzeugt und liefert vollautomatisch sowohl das **statische Online-Handbuch (HTML)** als auch das **E-Mail-/Druck-PDF (Typst)**.

---

## 1. Struktur der erzeugten Publikationsdateien

Nach dem Build (`quarto render Buch/`) liegen alle veröffentlichungsfertigen Dateien in:

- **`Buch/_book/`** — Das komplette, 100 % statische Online-Handbuch (HTML, CSS, JS, Suche, Bilder, SVG-Diagramme) **inklusive** `VR-im-Mittelstand-Handbuch.pdf` (direkt über den Download-Button in der Seitenleiste abrufbar).
- **`Publikation/VR-im-Mittelstand-Handbuch.pdf`** — Kopie des vollständigen Publikations-PDFs (E-Mail-optimiert < 8 MB).
- **`Publikation/VR-im-Mittelstand-Executive-Summary.pdf`** — Eigenständige 2-seitige Management-Kurzfassung als kompakter E-Mail-Appetizer.
- **`Publikation/EMAIL_VORLAGE.md`** — Fertige Anschreiben für Entscheider, Praxispartner und Netzwerke.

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

## 3. Workshop-II-Auswertung in wenigen Minuten nachpflegen

Sobald nächste Woche die Auswertung des abschließenden KI-Avatar-Workshops vorliegt:

1. Ergebnisse (Tabellen, Interpretation) in **`Buch/06_empirische_untersuchung.md`** im vorbereiteten Abschnitt *„Abschlussstudie (Workshop II)“* einfügen und den Hinweis-Kasten in `Buch/index.md` von „Vorab-Publikation“ auf „1. Auflage (vollständige Ausgabe)“ umstellen.
2. Optional neue Diagramme über `scripts/generate_assets.py` ergänzen.
3. Gesamtbau (Online-Handbuch, Voll-PDF & Executive Summary) in einem Schritt neu erzeugen:
   ```bash
   python3 scripts/build_publication.py
   ```
4. Inhalt von `Buch/_book/` erneut nach `www.tillalbert.de/vr-handbuch/` hochladen — fertig!
