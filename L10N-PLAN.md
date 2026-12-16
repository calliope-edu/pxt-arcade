# Plan: neue Sprache für die Calliope-Edition

Vorlage für jede neue Sprache, zuerst **Spanisch (`es`)**, danach z. B. **Griechisch (`el`)**.
Deutsch (`de`) und Französisch (`fr`) sind fertig und dienen als Muster: Jede Stelle, an der
heute `de`/`fr` steht, bekommt einen dritten Eintrag.

Reihenfolge: Phase 1–3 ergeben eine nutzbare Grundfassung (≈ 1 Woche), Phase 4–6 den vollen
Umfang wie Deutsch. Nach jeder Phase: lokal testen, committen, auf Wunsch hochladen.

**Umfang:** Nur was Nutzer sehen. Hardware-Varianten (`hw---*`, `core---samd/stm32/rp2040/…`,
Pakete anderer Boards) werden nicht übersetzt, unterstützt wird nur der Calliope mini (n3).
Anleitungen nur, wenn sie angezeigt werden, also nicht auskommentiert und nicht aus den
Galerien entfernt.

Legende: ☐ offen · ◐ teilweise · ☑ fertig

---

## Phase 0 – Bestandsaufnahme (je Sprache, ½ Tag)

| | Aufgabe | es |
|---|---|---|
| 0.1 | Abdeckung der Microsoft-Übersetzungen zählen (`https://makecode.com/api/translations?lang=<l>&filename=<datei>&approved=true`, Dateien siehe 2.1) | ☑ Editor 95 %, Spiel 65 %, Grundlagen 74 %, Controller 60 %, Bilder 20 % |
| 0.2 | Schrift prüfen: font8 in `pxt-common-packages/libs/screen/text.ts` hat alle Buchstaben? | ☑ ñ á é í ó ú ü ¿ ¡ vorhanden |
| 0.3 | Sprachcodes klären: welche Codes liefert pxt (`es`, `es-ES`, `es-MX`)? Alle auf einen Ordner abbilden | ☑ pxt fragt `es-ES`/`es-MX`; alle Tabellen nehmen den Teil vor „-“ |
| 0.4 | Muttersprachliche Person zum Gegenlesen festlegen | ☐ |

## Phase 1 – Technik (1 Tag)

| | Datei / Stelle | Aufgabe | es |
|---|---|---|---|
| 1.1 | `pxtarget.json` → `availableLocales` | Sprache in der Auswahl (es-ES/es-MX sind schon drin; ggf. auf einen Eintrag reduzieren) | ☐ |
| 1.2 | `editor/extension.ts` | Hilfsfunktion „Sprache → Schlüssel“ (`es-ES`/`es-MX` → `es`), damit alle Tabellen unten nur `es` brauchen | ☑ war schon so (`lang.split("-")[0]`) |
| 1.3 | `cloudflare/pages/docs-l10n.js` | Sprachprüfung `/^(en\|de\|fr)$/` erweitern; Index der Kurzbeschreibungen `{ de: 0, fr: 1 }` → `es: 2` | ☑ |
| 1.4 | `cloudflare/pages/_worker.js` | liefert `l10n/<sprache>/…` schon generisch – nur testen (`es-ES` → `es`) | ☑ |
| 1.5 | `scripts/calliope-render-l10n.js` | Lernerfolge-Seiten auch für `es` rendern | ☑ generisch (alle Ordner in l10n/) |
| 1.6 | `targetconfig.json` → `galleries[*].locales` | `es` dort, wo `de`/`fr` stehen | ☑ schon eingetragen |
| 1.7 | Erweiterungen `libs/{jacdac,jacdac-multiplayer,calliope-mini}/_locales/es` | existieren schon – nur prüfen | ☑ |

## Phase 2 – Blöcke und Editor (2–3 Tage)

| | Datei / Stelle | Inhalt | es |
|---|---|---|---|
| 2.1 | `BLOCK_STRING_FIXES[<paket>][<sprache>]` in `editor/extension.ts` | fehlende Blocktexte je Paket ergänzen. Liste der fehlenden Schlüssel: englische `*-strings.json` minus Microsoft-Übersetzung (Skript, siehe unten). Pakete: base, core, game, controller, screen/device, sprites, scene, info, animation, music, mixer, power, settings, … | ☑ Kernpakete in `editor/blockstrings.ts`, 28 Erweiterungen in `libs/*/_locales/es/` |
| 2.2 | `IMAGE_BLOCK_STRINGS` | Kategorie „Bilder“ (Microsoft hat nur 7 von 36) | ☑ |
| 2.3 | `DEFAULT_VARIABLE_NAMES` | Standard-Variablennamen (mySprite, projectile, picture, …) | ☑ |
| 2.4 | `KIND_NAMES`, `SPRITE_KIND_MENU`, `SPRITE_KIND_DIALOGS` | Sprite-Arten (Player, Enemy, …), Statusbalken-Arten, Menü und Dialoge | ☑ |
| 2.5 | `SPRITE_SNIPPET` | Assistent „Sprite erstellen“ | ☑ |
| 2.6 | `CPP_EXTENSION_MESSAGE`, `CONNECT_MENU_LABEL`, `CONNECT_USB_STEP`, `PAIR_FAILED_TEXT` | Verbinden/Koppeln des Calliope mini | ☑ gab es schon |
| 2.7 | `EXTENSION_DIALOG`, `EXTENSION_CARDS`, `USB_ONLY_*`, `CALLIOPE_MINI_DESCRIPTION`, `MULTIPLAYER_DESCRIPTION` | Erweiterungsdialog und -karten | ☑ gab es schon |
| 2.8 | `PROGRAM_TOO_BIG` | Fehlermeldung | ☑ gab es schon |
| 2.9 | `editor/tour.ts` | Einführungstour | ☑ gab es schon |
| 2.10 | Editor-Oberfläche (`strings.json`) | Lücken (≈ 130 Texte) über `BLOCK_STRING_FIXES["strings"]` o. ä. ergänzen, nur sichtbare | ☑ 219 Texte in `editor/blockstrings.ts` → `UI` |

## Phase 3 – Startseite (2–3 Tage)

| | Datei | Inhalt | es |
|---|---|---|---|
| 3.1 | `l10n/<l>/beginner-maps.md`, `inter-maps.md`, `tutorials.md`, `hero-banner.md`, weitere Galerie-Seiten | Kartentitel und -beschreibungen der Startseite | ☑ |
| 3.2 | `l10n/<l>/skillmap/*.md` (Karten) | Einsteiger-Skillmaps zuerst: dino, story, bug-arena, mole, rockstar, 3-in-a-row … | ☑ Karten kommen jetzt für alle Sprachen aus l10n/ (`skillmap-l10n.js`), App-Texte aus `skillmap-strings/` |
| 3.3 | `l10n/<l>/skillmap/<karte>/*.md` | Tutorials der Skillmaps – **inkl. eigener Blöcke in `customts`** (`//% block="…"`, Enum-Werte) und passender `\|\|…\|\|`-Verweise | ☑ |
| 3.4 | `l10n/<l>/tutorials/*.md` | die 25 Tutorials der Startseite | ☑ |
| 3.5 | `l10n/<l>/skillmap/educator-info/*` | Lernerfolge | ☑ |
| 3.6 | `l10n/<l>/faq.md`, `save.md`, `SUMMARY.md` | FAQ (Calliope-Fassung), Speichern-Seite, Menü der Doku | ☑ |

Regeln für Tutorials (wie bei de/fr): Code-Blöcke (`blocks`, `ghost`, `package`, `assetjson`)
unverändert lassen; nur `customts`-Blocktexte und Enum-Texte übersetzen; Verweise
``||kategorie:Text||`` mit den Editor-Texten der Sprache; Du-Form („tú“).

## Phase 4 – Hilfe und Referenz (3–5 Tage)

| | Datei | Inhalt | es |
|---|---|---|---|
| 4.1 | `cloudflare/pages/docs-jsdoc.json` | 113 Kurzbeschreibungen der Referenz → dritte Spalte | ☑ |
| 4.2 | `cloudflare/pages/docs-l10n.js` | Überschriften und Kartentexte der Hilfeseiten (`"Loops": { de, fr }` …), `VARIABLE_NAMES` | ☑ |
| 4.3 | `l10n/<l>/blocks/*`, `concepts/*`, `types/*` | Grundlagen-Seiten (≈ 45 Dateien) | ☑ |
| 4.4 | `l10n/<l>/reference/**` | Referenz (562 Dateien, ≈ 160 000 Wörter) – zuerst sprites, scene, controller, game, info | ☑ 422 Seiten der n3-Pakete (ohne light, pins, serial, radio, input, sevenseg, servos, encoders, mouse, keyboard, feather, edge-connector, power) |

## Phase 5 – übrige Inhalte (optional, 1–2 Wochen)

`skillmap/**` (fortgeschrittene Karten), `courses/**` (214 Dateien), `examples`, `recipes`,
`javascript`, `python`, `github`, `hardware` usw. Nur, was die Startseite oder das Menü
tatsächlich anzeigt (siehe ausgeblendete Kategorien in `CALLIOPE.md`).

Phase 5 für es: ☑ soweit sichtbar – Menü (`SUMMARY.md`), Blöcke, Typen, JavaScript. Kurse, Lektionen,
Hardware usw. sind im Menü ausgeblendet und deshalb nicht übersetzt.

## Spanisch (Mexiko)

`l10n/es` ist die Grundlage. `scripts/calliope-es-mx.py` legt in `l10n/es-mx/` nur die Seiten ab, die
für Mexiko anders sind (Blocktexte von Microsofts es-MX: „Ciclos“, „Controles“, „al inicio“,
„establecer … en la posición“ …; Wörter: computadora, celular, puntaje …). Worker und
`docs-l10n.js` schauen zuerst in `es-mx`, dann in `es`. Im Editor gelten Microsofts es-MX-Texte,
ergänzt um `TEXTS.es` und `TEXTS_REGION["es-MX"]` (`editor/blockstrings.ts`).
**Nach jeder Änderung an `l10n/es` das Skript erneut laufen lassen.**

## Phase 6 – Abnahme

| | Aufgabe | es |
|---|---|---|
| 6.1 | Testlauf: Startseite, neues Projekt, jede Block-Kategorie, Sprite-Assistent, Verbinden-Dialog, Erweiterungen, ein Tutorial je Skillmap, FAQ, Referenz | ◐ Startseite, Intro-Tutorial, Kategorien geprüft |
| 6.2 | Suche nach Resten: englische Texte in `l10n/<l>` (Skript), Blöcke im Editor | ☐ |
| 6.3 | Gegenlesen durch Muttersprachler/in | ☐ |
| 6.4 | `CALLIOPE.md` ergänzen, Commit, Push, Deploy (`wrangler pages deploy --branch main`) | ☐ |

---

## Wichtige Regeln (aus der Arbeit an Spanisch)

- **Parameter-Reihenfolge:** pxt verwirft eine übersetzte Blockzeile, wenn `%x`/`$x` in anderer
  Reihenfolge stehen als im Englischen (Konsole: „block has non matching arguments“), und zeigt
  dann Englisch. Satzbau also um die Parameter herum bauen. Das betrifft auch Microsofts eigene
  Übersetzungen, das Skript meldet solche Texte als fehlend.
- **Variablennamen** in `|handlerParam|` ohne Akzente (`indiceSeleccionado`, nicht `índice…`).
- **Hardware-Varianten:** der Editor lädt die Cloud-Texte von `core---nrf52`, `mixer---nrf52`,
  `screen---st7735`. Eigene Texte stehen unter dem Paketnamen ohne `---…` und gelten für beide.
- **Prüfen:** `python3 scripts/calliope-l10n-missing.py <l>`; im Editor alle Kategorien öffnen
  (Konsole auf „non matching arguments“ achten).

## Hilfsmittel

- **`scripts/calliope-l10n-missing.py <sprache>`** (☑ angelegt): vergleicht die englischen Basisdateien
  (`built/…/*-strings.json`) mit Microsofts Übersetzungen und den eigenen Ergänzungen und listet
  fehlende Blocktexte je Paket – Grundlage für 2.1 und für jede weitere Sprache.
- **Startpunkt für `l10n/<l>/…md`**: Microsofts Fassung (`https://makecode.com/api/md/arcade/<pfad>?lang=<l>`)
  ist oft nur teilweise übersetzt und enthält Fehler (z. B. `@explicitHints verdadero`) – daher
  die deutsche Datei als Struktur-Vorlage nehmen (gleiche Calliope-Anpassungen) und den Text
  aus dem Englischen übersetzen.

## Aufwand je Sprache (Schätzung)

| Phase | es | el |
|---|---|---|
| 0–1 Bestand + Technik | 1 Tag | 1 Tag |
| 2 Blöcke + Editor | 2–3 Tage | 5–7 Tage |
| 3 Startseite | 2–3 Tage | 3 Tage |
| 4 Hilfe + Referenz | 3–5 Tage | 3–5 Tage |
| 5 Rest | 1–2 Wochen | 1–2 Wochen |
