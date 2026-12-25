# Credits und Quellen

- **Q01 · Konzept und Name** — Nutzerentwurf „Linen et Champagne“ und Auswahl der Kombination aus Nordic Linen und Champagne & Graphite im Projektgespräch. Französische Fassung „Lin et Champagne“. Der private Dialog bleibt intern.
- **KI-001 · Umsetzung** — OpenAI Codex unterstützte die Farbgestaltung, Programmierung, Farbstudie und Dokumentation. Der Entwurf wurde für dieses Projekt neu erstellt. Die genannten Stilrichtungen stammen aus dem Entwurfsgespräch.
- **Q02 · Umsetzung und Farbwerte** — [Generator](build.py) und [Dateinachweise](nachweise/medien.yaml). Keine externen Theme-Pakete oder Schriftdateien eingebunden.

## Technische Referenzen zur Nachprüfung

Die folgenden Links führen zu den jeweiligen Projekten. Sie dienen als Prüfliste für die Anwendungstests. Ein Abgleich mit den aktuellen Fassungen steht aus.

- KDE — [Farbschemata](https://develop.kde.org/docs/features/color-scheme/) und [Konsole](https://invent.kde.org/utilities/konsole)
- fish — [Prompt](https://fishshell.com/docs/current/cmds/fish_prompt.html)
- Mozilla — [Theme-Manifest](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme)
- Microsoft — [VS Code Color Theme](https://code.visualstudio.com/api/extension-guides/color-theme)

Die Produktnamen beschreiben die Zielanwendungen. Das Projekt ist unabhängig. Für das Haupttheme ohne die separat lizenzierten Erweiterungen gilt die [MIT-Lizenz](LICENSE). Rechte Dritter an Produktnamen bleiben unberührt.

## Entwurf 0.2.0

- KI-003 · OpenAI ImageGen, 25.12.2026. Lin.png ist eine synthetische Darstellung von Leinen. Ohne externe Bildvorlage erstellt.
- KI-004 · OpenAI Codex. Eigene SVG-Pfade, Ordnersymbole, Aurorae-Rahmen und Installationsskript. Breeze dient als lokal installierter Ersatz für fehlende Symbole und wird nicht mitgeliefert.
- Q03 · [KDE Aurorae](https://develop.kde.org/docs/plasma/aurorae/) für SVG-Struktur, Schaltflächen und Metadaten.
- Q04 · [Mozilla](https://support.mozilla.org/en-US/kb/add-on-signing-in-firefox) zur Signaturpflicht. Beide Referenzen am 25.12.2026 geprüft. Die übrigen technischen Links oben bleiben Prüfvorschläge.
- Q05 · [KDE Discuss zur Symbolsuche](https://discuss.kde.org/t/how-to-change-default-folder-icon-for-all-folders/1991) · 25.12.2026. inode-directory verwendet die eigene Salbei-Grafik von folder.svg.

## 0.3.0

- **KI-005** — OpenAI Codex unterstützte Entwurf und Programmierung von Zeigern, Plasma-Stil, Firefox-Erweiterung, Installationslogik, Tests und Dokumentation. SVGs und Cursor wurden lokal erzeugt.
- **Q06** — [KDE Plasma-Stile](https://develop.kde.org/docs/plasma/theme/theme-details/) für Metadaten und Rückgriff auf Breeze.
- **Q07** — [MDN Firefox-Themes](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme) für Farbrollen und Darstellung.
- **Q08** — [Xcursor-Dateiformat](https://manpages.debian.org/bookworm/libxcursor-dev/XcursorFileLoad.3.en.html) für Zeigergrößen, Bilddaten und Klickpunkte.

Die technischen Referenzen Q06 bis Q08 wurden am 25.12.2026 herangezogen.

- **Q09** — [OpenAI Europe Terms of Use](https://openai.com/policies/eu-terms-of-use/), Abschnitt „Ownership of content“. KI-Anteile sind oben ausgewiesen.

## 0.3.1 · Fokus

KI-008 · Variante der eigenen Aurorae-Dekoration, mit OpenAI Codex erstellt. Q03 ist die technische Referenz. Fokus.png zeigt eine gerenderte Vergleichsansicht. Das separate Archiv enthält die gleichen Dateien wie [die Variante im Projekt](aurorae/LinEtChampagneFokus/). MIT.

## Erweiterungen · eigene Lizenzbedingungen

- **Q10 · Mint Salbei II** — [Mint-X](https://github.com/linuxmint/mint-x-icons/tree/c37445a7b79fb818d2c1dfa2e24baac6a472c039/usr/share/icons/Mint-X/places/48), Copyright 2010–2014 Clement Lefebvre. [GPL-3.0-or-later](https://github.com/linuxmint/mint-x-icons/blob/c37445a7b79fb818d2c1dfa2e24baac6a472c039/debian/copyright). Ordner und Papierkörbe umgefärbt und eigene Zeichen ergänzt. Die MIT-Quellzeichen bleiben mit ihrem Hinweis im ZIP enthalten.
- **Q12 · Oxygen Ivoire** — [KDE Oxygen](https://github.com/KDE/oxygen/tree/2a9a8989be69309773d382990402ebab563038fe/cursors/src), Grafikkontakt laut README Riccardo Iaconelli. [GNU LGPL Version 3](https://github.com/KDE/oxygen/blob/2a9a8989be69309773d382990402ebab563038fe/cursors/LICENSE). 13 Zeigerformen, neue Palette, Größen und Aliasse. Für den Neubau im entpackten Ordner python3 generate.py ausführen. Die erzeugten Zeiger liegen im Unterordner LinOxyIvoire/cursors.
- **KI-006 und KI-007** — Unabhängige Bearbeitungen vom 25.12.2026 mit OpenAI Codex. Jede Erweiterung wird mit Originalen, Bearbeitungsquellen und Lizenztexten als separates Archiv angeboten. Die Lizenz des Hauptthemes gilt nicht pauschal für diese Archive.

## Atelier 0.4.0 · Globales Design

- KI-009 · Eigene Gestaltung der Kontrollleiste und Aufgabenmarkierungen mit Unterstützung von OpenAI Codex. Die Vergleichsansicht kombiniert das Leinenmotiv, Symbole aus Mint Salbei II und einen Zeiger aus Oxygen Ivoire.
- Q14 · [KDE Plasma – Vorgaben für globale Designs](https://github.com/KDE/plasma-workspace/blob/master/lookandfeel/org.kde.breeze/contents/defaults) für die Konfigurationsschlüssel.
- Q15 · [KDE Plasma – Aufgabenleisten-Elemente](https://github.com/KDE/libplasma/blob/master/src/desktoptheme/breeze/widgets/tasks.svg) für die Benennung der Zustände.
- MIT für die eigenen Komponenten. Für die enthaltenen Erweiterungen und ihre Darstellungen gelten die oben genannten Lizenzhinweise Q10 und Q12. Das Atelier-Archiv enthält die vollständigen Quellpakete unter `Quellen/`.
