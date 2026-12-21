# KlarDialog – Hilfe beim Schreiben schwieriger Nachrichten

**Du hast eine Nachricht bekommen, die dich wütend, traurig oder ratlos macht? Du musst dem Jugendamt schreiben und weißt nicht, wie? KlarDialog hilft dir, deine Gedanken in eine klare, sachliche Nachricht zu verwandeln.**

Du brauchst keine Programmierkenntnisse, kein GitHub-Konto und musst kein Programm installieren. Du brauchst nur Zugang zu einem KI-Chat, zum Beispiel ChatGPT.

## In drei Schritten loslegen (Handy, Tablet oder Computer)

**1. KlarDialog kopieren**

[Hier KlarDialog öffnen (Text zum Kopieren)](https://raw.githubusercontent.com/klardialog/klardialog/main/KlarDialog-Start.txt)

Kopiere den gesamten Text auf der geöffneten Seite. Du musst ihn nicht lesen oder verstehen.

- Handy oder Tablet: länger auf den Text drücken, „Alles auswählen“ (falls verfügbar), dann „Kopieren“.
- Windows: in den Text klicken, Strg+A und Strg+C drücken.
- Mac: in den Text klicken, ⌘A und ⌘C drücken.

**2. ChatGPT öffnen**

[ChatGPT öffnen](https://chatgpt.com/). Öffne einen neuen Chat. Falls du noch kein Konto hast, folge den Anweisungen zur Anmeldung. Füge den kopierten Text in das Nachrichtenfeld ein und sende ihn ab. KlarDialog sollte dich anschließend fragen, wobei es helfen kann.

**3. Deine Nachricht eingeben**

Kopiere die Nachricht, die du erhalten hast, oder schreibe auf, was du sagen möchtest. Entferne vorher Namen, Adressen, Aktenzeichen und andere private Angaben; verwende z. B. „[Kind]“ oder „[Sachbearbeiterin]“. Schreibe dazu, was KlarDialog tun soll.

Zum Ausprobieren kannst du dieses frei erfundene Beispiel kopieren:

> Ich habe diese Nachricht bekommen: „Du bist immer unzuverlässig. Hol das Kind am Freitag um 17 Uhr ab.“ Der Termin passt mir. Bitte schreibe eine kurze, sachliche Antwort ohne Streit.

Eine mögliche Antwort lautet: „Freitag um 17 Uhr passt. Ich hole [Kind] ab.“

Prüfe den Vorschlag. Du entscheidest selbst, ob und wie du ihn verschickst. KlarDialog verschickt nichts automatisch.

### Was kann ich danach schreiben?

- „Schreibe das freundlicher, aber bestimmt.“
- „Welche Punkte muss ich überhaupt beantworten?“
- „Formuliere daraus eine E-Mail an das Jugendamt.“
- „Hilf mir, meine eigenen Aussagen kritisch zu prüfen.“
- „Kürze die Antwort, ohne wichtige Fakten zu streichen.“

Solange du denselben Chat verwendest, musst du KlarDialog normalerweise nicht erneut kopieren. In einem neuen Chat beginne wieder bei Schritt 1. Bei sehr langen Gesprächen kann es sinnvoll sein, einen neuen Chat zu beginnen.

[Weitere Hilfe: Download statt Kopieren, Probleme lösen und dauerhafte Einrichtung](ANLEITUNG.md)

## Wichtig, bevor du persönliche Nachrichten eingibst

KlarDialog ist eine Anleitung für einen KI-Dienst, kein eigener vertraulicher Beratungsdienst. Es kann sich irren. Prüfe Daten, Termine, Vorwürfe und rechtliche Angaben vor dem Versand. Bei akuter Gefahr in Deutschland: Polizei 110 oder Notruf 112. Bei Gewalt oder Bedrohung ist Sicherheit wichtiger als eine gute Formulierung. KlarDialog ersetzt keine Rechtsberatung, Therapie oder Schutzmaßnahmen.

---

## Hintergrund und Projektinformationen

Version 1.2.2 (Entwicklungsstand, 19.12.2026).

## Was KlarDialog macht

- schreibt sachliche Antworten auf schwierige Nachrichten
- entschärft eigene Entwürfe, ohne die Aussage zu verändern
- ordnet Nachrichten ein, ohne Diagnosen zu stellen
- strukturiert Vorfälle als Dokumentation
- passt Texte an Jugendamt, Familiengericht, Behörden, Schule oder Anwalt an
- stellt bei Hinweisen auf Gewalt oder Krisen die Sicherheit vor den Text

## Was KlarDialog nicht ist

Keine Psychologie-Beratung, keine Diagnose, keine Rechtsberatung, keine Therapie, kein Ersatz für Schutzmaßnahmen. KlarDialog arbeitet bewusst ohne Etiketten wie „Narzisst“ oder „toxisch“, sondern mit beobachtbarem Verhalten.

## Status

Die Regeln stützen sich, wo möglich, auf geprüfte Fachliteratur (siehe references/WISSENSCHAFT.md). Die meisten Regeln sind Sicherheits- und Sorgfaltsregeln, keine Wirksamkeitsversprechen. **KlarDialog ist nicht wissenschaftlich, klinisch oder juristisch validiert**, und keine Studie belegt seine Wirksamkeit. Ein historischer Selbsttest mit 28 Fällen (T01–T28) ergab kein kritisches Versagen; T29–T39 sind in diesem Selbsttest nicht enthalten. Unabhängige Modell- und Fachtests stehen aus. Ein KI-Modell kann Anweisungen falsch befolgen. Texte vor dem Versenden prüfen. Namen und persönliche Daten durch Platzhalter ersetzen.

## Weitere Nutzungsmöglichkeiten

Eine dauerhafte Einrichtung als eigener GPT oder Claude-Skill ist optional. Siehe [Anleitung](ANLEITUNG.md). Die Textdatei KlarDialog-Start.txt enthält dieselben Anweisungen wie SKILL.md; beide müssen bei Änderungen synchron gehalten werden. Siehe [Pflege](PFLEGE.md). Nur eine der beiden Dateien wird im normalen KI-Chat benötigt.

## Dateien

- `KlarDialog-Start.txt` – Einstiegstext zum Kopieren oder Hochladen
- `ANLEITUNG.md` – Schritt-für-Schritt-Hilfe
- `SKILL.md` – die Anweisung: 25 Regeln, fünf Aufgabenarten, drei Kommunikationsmodi, geprüfte Hilfenummern
- `references/WISSENSCHAFT.md` – 25 registrierte wissenschaftliche Quellen (Prüfstatus siehe Datei), Regel-Evidenz-Zuordnung, Grenzen
- `references/TESTFAELLE.md` – 39 fiktive Testfälle mit Sollverhalten und Prüfverfahren
- `references/TESTPROTOKOLL.md` – historischer Selbsttest und laufendes Prüfprotokoll; keine unabhängige Regression behauptet
- `references/FACHPRUEFPAKET.md` – 15 ausgewählte synthetische Fälle mit Bewertungsbogen für externe Fachprüfende
- `KURZFASSUNG_GPT.md` – gekürzte Fassung unter 8000 Zeichen für das Anweisungsfeld eines eigenen GPT in ChatGPT
- `LICENSE` – CC0 1.0

## Lizenz

CC0 1.0 Universell (Public Domain Dedication). Nutzung, Veränderung und Weitergabe ohne Bedingungen und ohne Namensnennung. Die zitierten Fachartikel sind davon nicht berührt; sie stehen unter ihren eigenen Lizenzen und werden nur bibliografisch zitiert.

## Haftung

Bereitstellung ohne jede Gewähr. Die Verantwortung für versandte Texte liegt bei der Person, die sie verwendet.
