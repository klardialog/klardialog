# KlarDialog – Veröffentlichung und Pflege

## Startseite veröffentlichen (einmalig durch den Repository-Inhaber)

Nach Prüfung und Merge des Pull Requests:

1. Repository https://github.com/klardialog/klardialog öffnen.
2. Settings → Pages öffnen.
3. Unter Build and deployment „Deploy from a branch“ wählen.
4. Branch main, Ordner /docs wählen und speichern.
5. Die in GitHub Pages angezeigte Website-Adresse prüfen. Erwartet: https://klardialog.github.io/klardialog/ . Erst nach erfolgreichem Aufruf an Nutzer weitergeben.

Die Seite benötigt keinen eigenen Server, keine API-Schlüssel und keine KI-API. ChatGPT und andere KI-Anbieter haben eigene Nutzungsbedingungen und Limits. Die Startseite verarbeitet keine privaten Nachrichten; der Hostinganbieter kann gewöhnliche technische Zugriffsdaten verarbeiten. Bei Veröffentlichung die erforderlichen Betreiberinformationen und Datenschutzhinweise für den konkreten Betrieb rechtlich prüfen.

## Aktualisierung des Skills

SKILL.md ist die einzige redaktionelle Hauptfassung. Die zwei Textkopien sind ausschließlich für einfachen Zugang gedacht. Nach Änderungen im Repository-Hauptverzeichnis ausführen:

    python3 scripts/sync_start.py --write
    python3 scripts/sync_start.py --check

Beide Kopien zusammen mit SKILL.md committen. Auch KURZFASSUNG_GPT.md bei relevanten Änderungen abgleichen. Keine echten personenbezogenen Daten als Beispiele veröffentlichen.

## Abnahmetest (noch nicht praktisch durchgeführt)

- iPhone/Safari, Android/Chrome, Windows/Edge oder Chrome, Mac/Safari: Seite öffnen, kopieren, in einem neuen KI-Chat einfügen, fiktives Beispiel eingeben.
- Erwartung: vollständiger Skill kopiert, Erfolgsmeldung erst nach erfolgreichem Kopieren.
- Zwischenablage verweigern: manuelle Textauswahl erscheint, alternative Datei bleibt erreichbar.
- JavaScript deaktivieren: Textlink und Download bleiben nutzbar.
- Textdatei nicht erreichbar: verständliche Fehlermeldung statt falscher Erfolgsmeldung.
- Tastatur: Fokus sichtbar, alle Bedienelemente ohne Maus erreichbar.
- 200 % Zoom, schmaler Bildschirm: kein horizontales Scrollen nötig.
- Screenreader: Schritte, Links, Statusmeldung und manuelles Textfeld verständlich.
- Zwei bis fünf Personen ohne Technikkenntnisse bitten, ohne Hilfe das fiktive Beispiel auszuprobieren. Zeit, Fehler, Rückfragen und Erfolg dokumentieren; keine echten Konfliktnachrichten abfragen.
- Ziel: erster nutzbarer Chat in etwa 60 Sekunden, sofern ein KI-Zugang bereits vorhanden ist. Kein gemessener Wert.

## Optional: öffentlich geteilter GPT

Ein öffentlicher GPT muss durch den berechtigten Kontoinhaber erstellt und veröffentlicht werden. Erst nach Prüfung des tatsächlichen Freigabelinks und des Zugriffs mit einem fremden Konto als zusätzliche Option verlinken. Die textbasierte Nutzung bleibt verfügbar.
