# Malaysia & Borneo 2027 – Familienreise

Planung einer Familienreise durch Malaysia und Borneo (Sabah), **Sa 14.08. bis Di 07.09.2027**.
Familie: 2 Erwachsene, 2 Kinder (2027 vier und sieben Jahre alt).

Hier liegt alles, was bisher recherchiert und geplant wurde: Route, Tag-für-Tag-Plan, Vergleiche,
Unterkünfte, ein interaktives Dashboard und die Quellen. Ziel: Ein Mensch oder eine andere KI
kann jederzeit einsteigen und weiterplanen.

> **Stand:** 08.12.2026 · **Gebucht ist noch nichts** (außer evtl. die Langstreckenflüge, siehe unten).

---

## Schnelleinstieg

| Du willst … | Lies … |
|---|---|
| in 2 Minuten wissen, wo die Planung steht | [`docs/stand-der-planung.md`](docs/stand-der-planung.md) |
| wissen, was noch entschieden werden muss | [`docs/offene-entscheidungen.md`](docs/offene-entscheidungen.md) |
| den neuen Routenvorschlag (24.12.2026) sehen | [`reiseplan/index.html`](reiseplan/index.html), Gründe in [`recherche/pruefung-route-dezember.md`](recherche/pruefung-route-dezember.md) |
| den Ablauf Tag für Tag sehen | [`plan/tag-fuer-tag-plan.md`](plan/tag-fuer-tag-plan.md) |
| das Badefinale verstehen (Perhentian / KK / Semporna) | [`recherche/badefinale-vergleich.md`](recherche/badefinale-vergleich.md) |
| Tauchen und Schnorcheln mit Kindern, Buchungsfristen | [`recherche/tauchen-schnorcheln-mit-kindern.md`](recherche/tauchen-schnorcheln-mit-kindern.md) |
| Schnorcheln ohne Boot, Unterkünfte auf Perhentian Besar | [`recherche/schnorcheln-ohne-boot-perhentian.md`](recherche/schnorcheln-ohne-boot-perhentian.md) |
| Unterkünfte in Sepilok und am Kinabatangan | [`recherche/unterkuenfte-sepilok-kinabatangan.md`](recherche/unterkuenfte-sepilok-kinabatangan.md) |
| die Sicherheitslage (Auswärtiges Amt) | [`docs/sicherheit-und-versicherung.md`](docs/sicherheit-und-versicherung.md) |
| wissen, woher die Infos stammen | [`docs/quellen.md`](docs/quellen.md) |
| als KI mitarbeiten | [`AGENTS.md`](AGENTS.md) |

## Die Route in Kürze (Entwurf, 23 Nächte)

| Nächte | Ort | Datum |
|---|---|---|
| 3 | Kuala Lumpur | 15.–18.08. |
| 3 | Cameron Highlands | 18.–21.08. |
| 2 | Sepilok (Borneo) | 21.–23.08. |
| 2 | Kinabatangan-Fluss | 23.–25.08. |
| 2 + 2 | Kundasang, dann Kota Kinabalu | 25.–29.08. |
| 7 | **Badefinale** – Empfehlung: Perhentian Besar | 29.08.–05.09. |
| 2 | Kuala Lumpur (letzte Nacht am Flughafen) | 05.–07.09. |

Langstrecke: Oman Air, München Sa 14.08. 20:10 → Kuala Lumpur So 15.08. 20:05; zurück Di 07.09. 09:30.
Ob diese Flüge schon gebucht sind, ist nicht belegt.

**Wichtig:** Das Auswärtige Amt rät von nicht notwendigen Reisen an die Ostküste Sabahs ab
(Sandakan, Sepilok, Kinabatangan) und *dringend* von den Inseln dort (Semporna, Mabul).
Vor dem Buchen mit der Reiseversicherung klären. Details: [`docs/sicherheit-und-versicherung.md`](docs/sicherheit-und-versicherung.md).

## Ordnerstruktur

```
.
├── README.md                 ← du bist hier
├── AGENTS.md                 ← Arbeitsanleitung für KI-Assistenten (Claude, Gemini, Copilot …)
├── CLAUDE.md                 ← verweist auf AGENTS.md
├── docs/                     ← Übersichten: Stand, offene Entscheidungen, Sicherheit, Quellen, Verlauf
├── plan/                     ← der konkrete Reiseplan (Tag für Tag)
├── recherche/                ← Vergleiche und Recherchen zu einzelnen Fragen
├── dashboard/                ← interaktives Planungs-Dashboard (HTML)
│   ├── data/                 ← Inhalte als JSON: items (41 Bausteine), route, land (Karte)
│   ├── src/template.html     ← Vorlage der Seite
│   ├── build.py              ← baut dist/index.html aus Vorlage + Daten
│   └── dist/index.html       ← fertige Seite (im Browser öffnen)
├── photos/                   ← Beispielfotos (Wikimedia Commons), Quellen/Lizenzen in credits.json
└── quellen/                  ← Ausgangsmaterial, z. B. der ursprüngliche Gemini-Reiseplaner
```

## Dashboard benutzen

- **Online (privat):** als Claude-Artifact „Malaysia & Borneo 2027“. Dort lassen sich Bausteine mit
  Ja / Vielleicht / Nein markieren, Nächte ändern und Notizen schreiben. Die Auswahl wird im Artifact gespeichert.
- **Lokal:** `dashboard/dist/index.html` im Browser öffnen (Fotos werden über `dist/photos` → `../../photos` geladen).
- **Neu bauen** nach Änderungen an `dashboard/data/*.json` oder `dashboard/src/template.html`:

  ```bash
  python3 dashboard/build.py
  ```

  Braucht nur Python 3, keine weiteren Pakete.

## Mitmachen

- Neue Recherche → neue Datei in `recherche/`, mit Datum („Stand“) und Quellen am Ende.
- Änderungen am Plan → in `plan/tag-fuer-tag-plan.md` und kurz in `docs/verlauf.md` eintragen.
- Entscheidungen → in `docs/offene-entscheidungen.md` abhaken und nach `docs/stand-der-planung.md` übernehmen.
- Unsichere Angaben mit **⚠️ Annahme** oder **[Annahme]** kennzeichnen, Preise mit Datum der Abfrage.
- Sprache: Deutsch, einfach und ohne Fachchinesisch.
- **Keine privaten Daten** ins Repo (E-Mail, Telefonnummern, Buchungsnummern, Passdaten). Das Repo ist öffentlich.

## Weitere Ablagen

- Google Drive, Ordner „2027 Malaysia“: ursprüngliche Gemini-Dokumente, PDF-Export des Gemini-Chats, Fotos.
  Diese Dateien sind privat und liegen bewusst nicht im Repo.
