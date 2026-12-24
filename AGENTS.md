# Anleitung für KI-Assistenten

Diese Datei richtet sich an jede KI (Claude, Gemini, ChatGPT, Copilot …), die an der Reiseplanung mitarbeitet.

## Worum es geht

Familienreise Malaysia + Borneo (Sabah), 14.08.–07.09.2027, 2 Erwachsene, 2 Kinder (4 und 7 Jahre in 2027).
Die Familie entscheidet selbst; deine Aufgabe ist recherchieren, vergleichen, Vorschläge machen und sauber festhalten.

## Zuerst lesen (in dieser Reihenfolge)

1. `docs/stand-der-planung.md` – was feststeht, was nur Entwurf ist
2. `docs/offene-entscheidungen.md` – woran gerade gearbeitet wird
3. `plan/tag-fuer-tag-plan.md` – der aktuelle Ablauf
4. `docs/sicherheit-und-versicherung.md` – Hinweise des Auswärtigen Amts
5. bei Bedarf `recherche/*.md` und `dashboard/data/items.json` (41 Bausteine mit Infos)

## Was die Familie mag (wichtig für jeden Vorschlag)

- Tiere beobachten, am liebsten vom Boot aus (Flusssafari, Mangroven).
- Flaches Schnorcheln für die Kinder; ein Elternteil taucht.
- Nachtmärkte und Straßenessen – sie essen alles, Kinder mögen es nicht scharf („tak pedas“).
- Alle 5–7 Tage eine Unterkunft mit Pool zum Ausruhen.
- Budget: untere Mittelklasse.
- Lieblingsblog: betterbeyond.de; außerdem sommertage.com, kommwirmachendaseinfach.de, faszination-suedostasien.de.

Ausführlich, mit Planungsregeln: `docs/reisestil.md`.

## Regeln

- **Sprache:** Deutsch, einfach, kurze Sätze, kein Fachchinesisch.
- **Belege:** Jede Zahl (Preis, Zeit, Entfernung) mit Quelle und Abrufdatum. Geschätztes mit „⚠️ Annahme“ markieren.
- **Preise:** in € für alle 4 Personen, wenn nicht anders gesagt. Umrechnung grob 1 € ≈ 4,9 RM (vor Buchung prüfen).
- **Sicherheit:** Hinweise des Auswärtigen Amts immer beachten und erwähnen, wenn ein Vorschlag Ost-Sabah betrifft.
- **Nichts buchen** und keine Nachrichten an Anbieter schicken, ohne ausdrückliche Zustimmung der Familie.
- **Datenschutz:** Das Repository ist öffentlich. Keine E-Mail-Adressen, Telefonnummern, Buchungsnummern,
  Passdaten oder anderen privaten Details der Familie eintragen.
- **Fotos:** nur von Wikimedia Commons mit freier Lizenz; Datei als `photos/<item-id>.jpg`,
  Quelle/Urheber/Lizenz in `photos/credits.json`.

## So hältst du Ergebnisse fest

- Neue Recherche → `recherche/<thema>.md` mit „Stand: TT.MM.JJJJ“, Kurzfazit oben, Quellen unten.
- Plan geändert → `plan/tag-fuer-tag-plan.md` anpassen.
- Danach immer: `docs/stand-der-planung.md`, `docs/offene-entscheidungen.md` und `docs/verlauf.md` nachziehen.
- Dashboard-Inhalte ändern → `dashboard/data/*.json`, dann `python3 dashboard/build.py`.
- Commit-Nachrichten auf Deutsch, kurz, was sich geändert hat.

## Dashboard-Daten (Kurzreferenz)

- `dashboard/data/items.json` → `{"items": [...]}`; ein Item hat u. a. `id`, `title`, `stop`, `lat`, `lon`,
  `cat` (`draft` = im Entwurf, sonst Alternative), `kids`, `budget`, `pros`, `cons`, `subs`, `why`, `photo`.
- `dashboard/data/route.json` → `start`, `end`, `flights`, `stops` (je Station `id`, `name`, `n` = Nächte, `pool`, `what`, `stay`, `leg`).
- `dashboard/data/land.json` → Umriss der Karte.
- Die Entscheidungen der Familie (Ja/Vielleicht/Nein, Notizen) liegen nicht im Repo, sondern in der
  Datenbank des Claude-Artifacts. Wer keinen Zugriff hat: in `docs/offene-entscheidungen.md` nachsehen.
