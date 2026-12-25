# Lin et Champagne

**denkakt.design · Plasma 6 · Atelier 0.4.0**

**Deutsch · KI-Hinweis**  
Lin et Champagne wurde mit künstlicher Intelligenz erstellt. OpenAI Codex unterstützte die Gestaltung, Programmierung und Dokumentation. Das Leinen-Hintergrundbild wurde mit OpenAI ImageGen erzeugt. [Quellen und Mitwirkende](CREDITS.md)

**English · AI disclosure**  
Lin et Champagne was created with the help of artificial intelligence. OpenAI Codex assisted with design, programming, and documentation. OpenAI ImageGen generated the linen wallpaper. [Sources and credits](CREDITS.md)

Warme Papierflächen, Ordner in Salbeigrün und dunkle Bronzeakzente. Das Theme verbindet KDE Plasma, Dolphin, Konsole, fish, Firefox und VS Code. Jedes Element lässt sich einzeln auswählen.

[Gesamtes Repository herunterladen](https://github.com/kaylib/lin-et-champagne/archive/refs/heads/main.zip) · [MIT für das Haupttheme](LICENSE) · [Credits](CREDITS.md)

## Atelier 0.4.0 · Globales Design

![Beispielansicht der Leinenleiste mit aktivem Dateimanager in Salbei und Bronze beim Überfahren](Leiste.png)

**[Atelier 0.4.0 für Plasma 6 herunterladen](https://github.com/kaylib/lin-et-champagne/raw/refs/heads/main/downloads/Lin-et-Champagne-Atelier-0.4.0.zip)** · [Prüfsummen](nachweise/SHA256SUMS)

Atelier kombiniert die Fensterdekoration Fokus, Mint Salbei II, Oxygen Ivoire und das Leinenbild. Auf der Kontrollleiste markiert ein salbeigrüner Strich die aktive Anwendung. Beim Überfahren erscheint ein Bronzeakzent. Die Abbildung zeigt eine gerenderte Beispielanordnung. Deine Widgets und ihre Positionen bleiben erhalten.

1. Entpacke das **Atelier-ZIP** vollständig und öffne im Ordner `Atelier` ein Terminal.
2. Prüfe die geplanten Dateien und installiere sie ohne sudo mit Python 3.

   ```bash
   python3 install-atelier.py --dry-run
   python3 install-atelier.py
   ```

3. Öffne die Systemeinstellungen neu. Wähle unter **Globales Design → Lin et Champagne – Atelier** nur das Erscheinungsbild aus. Um zuerst die Leiste auszuprobieren, wähle den gleichnamigen **Plasma-Stil**.
4. Optional kannst du im Bearbeitungsmodus eine schwebende Kontrollleiste mit etwa 46 px Höhe einstellen.

Die Installation überspringt identische Dateien und stoppt bei abweichenden Dateien, bevor sie Änderungen schreibt. Um zurückzuwechseln, wähle das vorherige Design. Das Archiv enthält die Lizenzen und Quellen der Erweiterungen. Die Bezeichnung „Testfassung“ in der beiliegenden Anleitung stammt vom geprüften Paketstand.

Für die folgenden Einzelkomponenten, Firefox, VS Code und fish gelten die Anweisungen im Hauptprojekt. Der separate Installer `install.py --apply` wechselt zurück zur ursprünglichen Plasma-Gestaltung. Die Deinstallation des Hauptprojekts kann gemeinsam genutzte Komponenten entfernen.

## Optionale Erweiterungen

Die beiden eigenständigen Pakete enthalten ihre Quellgrafiken, Generatoren und Lizenzhinweise. Die Installation des Hauptthemes aktiviert sie nicht automatisch.

| Download | Installation unter Plasma 6 | Herkunft und Lizenz |
| --- | --- | --- |
| [Mint Salbei II · ZIP](https://github.com/kaylib/lin-et-champagne/raw/refs/heads/main/downloads/Mint-Salbei-v002.zip) | Entpacken, nur `Mint-Salbei/LinMintAtelier` nach `~/.local/share/icons/` kopieren. Unter **Symbole** auswählen. | [Linux Mint · Mint-X](https://github.com/linuxmint/mint-x-icons) · GPL-3.0-or-later |
| [Oxygen Ivoire · TAR.GZ](https://github.com/kaylib/lin-et-champagne/raw/refs/heads/main/downloads/LinOxyIvoire-v003.tar.gz) | Unter **Mauszeiger** aus Datei installieren oder den entpackten Ordner `LinOxyIvoire` nach `~/.icons/` kopieren. | [KDE · Oxygen](https://github.com/KDE/oxygen/tree/2a9a8989be69309773d382990402ebab563038fe/cursors) · LGPL-3.0 |

Vorhandene Ordner nicht überschreiben. Starte die Systemeinstellungen nach dem Kopieren neu. Zur Rückkehr das vorherige Symbol- oder Zeigerthema auswählen. Die Erweiterungen werden separat verwaltet und bei der Deinstallation des Hauptthemes nicht entfernt.

## Fokus · Neu in 0.3.1

Die aktive Titelleiste trägt einen dunkleren Champagnerton (`#D6CCBA`). Inaktive Fenster behalten den hellen Leinenton (`#EBE8E1`). Die bisherige Fensterdekoration bleibt auswählbar.

![Gerenderter Vergleich der aktiven und inaktiven Titelleiste](Fokus.png)

[ Nur die Fensterdekoration herunterladen ](https://github.com/kaylib/lin-et-champagne/raw/refs/heads/main/downloads/LinEtChampagneFokus.tar.gz)

Entpacke den Ordner `LinEtChampagneFokus` aus dem Archiv nach `~/.local/share/aurorae/themes/`. Wenn du bereits die Vorschau installiert hast, kannst du sie weiterverwenden. Bei einer kompletten Installation oder Aktualisierung legt das Skript die Variante automatisch mit ab.

Wähle anschließend in **Systemeinstellungen → Fensterdekoration** den Eintrag **Lin et Champagne – Fokus**. Der Schalter `--apply` aktiviert weiterhin die ursprüngliche Dekoration. Anwendungen mit eigener Titelleiste können abweichen.

## Hintergrundbild

![Helles Leinen im Morgenlicht, KI-generiertes Hintergrundbild](Lin.png)

![Dokumente](icons/places/folder-documents.svg) ![Downloads](icons/places/folder-download.svg) ![Bilder](icons/places/folder-pictures.svg) ![Musik](icons/places/folder-music.svg) ![Videos](icons/places/folder-videos.svg)

## Neu in 0.3.0

| Komponente | Gestaltung |
| --- | --- |
| Plasma-Stil | Helle, leicht durchscheinende Kontrollleiste. Die Anordnung der Widgets bleibt erhalten. |
| Mauszeiger | Dunkles Salbei mit heller Kontur und champagnerfarbener Spitze. Acht Formen von 24 bis 64 px. |
| Firefox | Helle Adressleiste, bronze markierte Tabs und kontrastierende Auswahlfarben. |
| Installation | Automatische Erkennung früherer Pakete, lokale Sicherung und Deinstallation. |

![Pfeil](art/left_ptr.svg) ![Link](art/pointer.svg) ![Text](art/text.svg) ![Ziel](art/crosshair.svg) ![Bewegen](art/move.svg) ![Horizontal](art/ew-resize.svg) ![Vertikal](art/ns-resize.svg) ![Gesperrt](art/not-allowed.svg)

## Von 0.2.x oder 0.3.0 aktualisieren

Entpacke die neue Version in einen eigenen Ordner. Öffne dort ein Terminal. Verwende kein sudo.

```bash
python3 install.py --update --dry-run
python3 install.py --update --extras
```

Der zweite Befehl aktualisiert die Dateien und wählt den Plasma-Stil sowie das Zeigerdesign aus. Melde dich anschließend ab und wieder an. Die bisherige Auswahl für Fenster, Farben, Hintergrund und Konsole bleibt bestehen. Für eine schwebende Leiste wähle im Bearbeitungsmodus der Kontrollleiste die schwebende Darstellung und etwa 46 px Höhe.

Ohne --extras werden nur Dateien installiert. Der Abgleich erfolgt beim Aufruf aus einem neuen lokalen Paket. Es gibt keinen Netzwerkabruf oder Hintergrunddienst. Bekannte Originale aus 0.2.0 bis 0.2.2 werden automatisch ersetzt. Bei unbekannten Änderungen bricht die Vorprüfung ab. Sichere eigene Anpassungen separat.

## Erstinstallation

Vorausgesetzt werden Python 3.10 oder neuer, Plasma 6 mit Aurorae und Breeze, Konsole und fish. Die Pfade für VS Code beziehen sich auf die klassische Linux-Installation.

```bash
python3 install.py --dry-run
python3 install.py --apply
```

Der zweite Befehl aktiviert zusätzlich Farbschema, Ordnersymbole, Fensterdekoration mit 4 px Ecken, Leinenbild und Konsole-Profil. Der fish-Prompt wird über conf.d auch bei reiner Dateiinstallation geladen. Fenster mit eigener Titelleiste können anders aussehen. Nach dem Wechsel neu anmelden.

- **VS Code** neu starten und das Farbdesign „Lin et Champagne“ auswählen.
- **Firefox** über `about:debugging#/runtime/this-firefox` öffnen und das temporäre Add-on aus `firefox/manifest.json` laden. Nach einem Neustart erneut laden. Der Neubau erzeugt das unsignierte Paket unter `dist/lin-firefox.zip`. [Mozilla zur Signaturpflicht](https://support.mozilla.org/en-US/kb/add-on-signing-in-firefox).
- **Plasma** bietet den Stil und die Mauszeiger in den Systemeinstellungen jeweils unter „Lin et Champagne“ an. Für weitere Zeigerformen dient Breeze als Ersatz.

## Entfernen

Wähle zuerst andere Farben, Symbole, Fensterdekoration, Plasma-Stil, Mauszeiger und Hintergrund sowie ein anderes Konsole-Profil und VS-Code-Farbdesign. Beende die temporäre Firefox-Erweiterung. Prüfe anschließend die Dateiliste.

```bash
python3 install.py --uninstall --dry-run
python3 install.py --uninstall
```

Der Installer sichert unveränderte erkannte Dateien vor dem Entfernen. Veränderte Dateien, Sicherungen und deren Verzeichnisse bleiben erhalten. Die Konfigurationsauswahl wird nicht zurückgesetzt. Sicherungen liegen normalerweise unter `~/.local/share/LinEtChampagne/backup/`. Sie können private Einstellungen enthalten und gehören nicht in Git.

## Entwicklung und Freigabe

Für den Neubau werden zusätzlich Pillow und rsvg-convert benötigt. `python3 build.py` generiert die Komponenten neu. `python3 pruefen.py` prüft eine isolierte Installation und vorhandene ältere ZIPs unter dist/. Mit `sha256sum -c nachweise/SHA256SUMS` lässt sich der Paketstand vergleichen.

[Credits und Quellen](CREDITS.md) · [Mediennachweise](nachweise/medien.yaml) · [Farbstudie](vorschau.html)

Firefox benötigt für die dauerhafte Installation eine Mozilla-Signatur.
