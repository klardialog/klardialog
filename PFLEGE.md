# KlarDialog – Pflege und Weiterentwicklung

Die Nutzung erfolgt direkt über das Repository und die Textdatei. Eine separate Website ist nicht Bestandteil des Projekts.

## Aktualisierung des Skills

SKILL.md ist die einzige redaktionelle Hauptfassung. KlarDialog-Start.txt dient dem einfachen Zugang. Nach Änderungen im Repository-Hauptverzeichnis ausführen:

    python3 scripts/sync_start.py --write
    python3 scripts/sync_start.py --check

Die Textkopie zusammen mit SKILL.md committen. Auch KURZFASSUNG_GPT.md bei relevanten Änderungen abgleichen. Keine echten personenbezogenen Daten als Beispiele veröffentlichen.

## Abnahmetest (noch nicht praktisch durchgeführt)

- Auf Handy und Computer die Anleitung in README.md und ANLEITUNG.md befolgen, Text kopieren oder herunterladen, in einem neuen KI-Chat einfügen und ein fiktives Beispiel eingeben.
- Prüfen, ob der vollständige Skill kopiert wurde und die Anleitung verständlich ist.
- Zwei bis fünf Personen ohne Technikkenntnisse bitten, das fiktive Beispiel ohne Hilfe auszuprobieren. Zeit, Fehler und Rückfragen dokumentieren; keine echten Konfliktnachrichten abfragen.
- Ziel: erster nutzbarer Chat in etwa 60 Sekunden, sofern ein KI-Zugang bereits vorhanden ist. Kein gemessener Wert.

## Statische Qualitätsprüfung

Vor jedem neuen Commit und vor der Freigabe im Repository-Hauptverzeichnis ausführen:

    python3 scripts/check_quality.py

Das Skript benötigt nur Python 3 und keine externen Pakete. Es prüft Dateisynchronität, Zeichenlimit, Quellen- und Testfall-IDs, DOI-Mengen, README-Zähler, Versionsangaben und lokale Markdown-Dateilinks. Ein Fehler führt zu Exit-Code 1. Externe Links, wissenschaftliche Qualität, Bedienbarkeit und Modellverhalten werden damit nicht geprüft. Modelltests separat mit dem Testkatalog und vollständigem Prüfprotokoll durchführen.
