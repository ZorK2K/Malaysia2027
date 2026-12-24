# Malaysia & Borneo 2027 – Familienreise

Planung einer Familienreise durch Malaysia und Borneo (Sarawak oder Sabah), **Sa 14.08. bis Di 07.09.2027**.
Familie: 2 Erwachsene, 2 Kinder (2027 vier und sieben Jahre alt).

Hier liegt alles, was bisher recherchiert und geplant wurde: Route, Tag-für-Tag-Plan, Vergleiche,
Unterkünfte, ein interaktives Dashboard und die Quellen. Ziel: Ein Mensch oder eine andere KI
kann jederzeit einsteigen und weiterplanen.

> **Stand:** 24.12.2026 · **Gebucht ist noch nichts** (außer evtl. die Langstreckenflüge, siehe unten).

---

## Schnelleinstieg

| Du willst … | Lies … |
|---|---|
| in 2 Minuten wissen, wo die Planung steht | [`docs/stand-der-planung.md`](docs/stand-der-planung.md) |
| wissen, was noch entschieden werden muss | [`docs/offene-entscheidungen.md`](docs/offene-entscheidungen.md) |
| die drei Routen im Vergleich sehen | [`reiseplan/index.html`](reiseplan/index.html), Gründe in [`recherche/pruefung-route-dezember.md`](recherche/pruefung-route-dezember.md) |
| wissen, wo man Orang-Utans sieht und warum „nur Festland“ raus ist | [`recherche/orang-utans-und-weitere-routen.md`](recherche/orang-utans-und-weitere-routen.md) |
| den Ablauf Tag für Tag sehen | [`plan/tag-fuer-tag-plan.md`](plan/tag-fuer-tag-plan.md) |
| das Badefinale verstehen (Perhentian / KK / Semporna) | [`recherche/badefinale-vergleich.md`](recherche/badefinale-vergleich.md) |
| Tauchen und Schnorcheln mit Kindern, Buchungsfristen | [`recherche/tauchen-schnorcheln-mit-kindern.md`](recherche/tauchen-schnorcheln-mit-kindern.md) |
| Schnorcheln ohne Boot, Unterkünfte auf Perhentian Besar | [`recherche/schnorcheln-ohne-boot-perhentian.md`](recherche/schnorcheln-ohne-boot-perhentian.md) |
| Unterkünfte in Sepilok und am Kinabatangan | [`recherche/unterkuenfte-sepilok-kinabatangan.md`](recherche/unterkuenfte-sepilok-kinabatangan.md) |
| die Sicherheitslage (Auswärtiges Amt) | [`docs/sicherheit-und-versicherung.md`](docs/sicherheit-und-versicherung.md) |
| wissen, woher die Infos stammen | [`docs/quellen.md`](docs/quellen.md) |
| als KI mitarbeiten | [`AGENTS.md`](AGENTS.md) |

## Die Routen in Kürze (drei Alternativen, je 23 Nächte)

| Datum | Route Kuching | Route Sabah | Kuala Lumpur und nur Borneo |
|---|---|---|---|
| 15.–18.08. | Kuala Lumpur (3 Nächte) | Kuala Lumpur (3) | Kuala Lumpur (3) |
| 18.–28.08. | George Town (4), Damai-Strand (2), Kuching (4) | George Town (2), Sepilok (2), Kinabatangan (2), Kundasang (2), Kota Kinabalu (2) | Damai-Strand (2), Kuching (4), Mulu (3, ab 24.08.), Kundasang (2, ab 27.08.) |
| 28.08.–05.09. | Perhentian Besar (8) | Kota Bharu (1), Perhentian Besar (7) | Insel Gaya (5, ab 29.08.), Kota Kinabalu (2) |
| 05.–07.09. | Kuala Lumpur (2) | Kuala Lumpur (2) | Kuala Lumpur (2) |
| Orang-Utans | Schutzgebiet Semenggoh | Schutzzentrum Sepilok und wilde Tiere am Kinabatangan | Schutzgebiet Semenggoh |
| Inlandsflüge | rund 1.090 € | rund 1.210 € | rund 1.110 € |

Gewählt wird später, empfohlen bis Ende März 2027.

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
  Ja / Vielleicht / Nein markieren, zwischen den Routen wechseln, Nächte ändern, Notizen und Ideen schreiben. Die Auswahl wird im Artifact gespeichert.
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
