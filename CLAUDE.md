# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Single-file static web app (`edi_analytics.html`) that parses and visualises **REG1TEST EDI v1** amateur radio VHF contest logs entirely in the browser — no server, no build step. Target audience: Slovenian and international amateur radio operators (callsign prefix S5x).

GitHub: https://github.com/s56oa/EDIAnalitika

## Running / developing

Open `edi_analytics.html` directly in any modern browser. No build tools, no package manager, no server needed.

```bash
# Quick local server if needed (avoids browser security restrictions on file:// for some exports)
python3 -m http.server 8080
```

Chart.js 4.4.1 is bundled inline. External dependencies:
- **Google Fonts** – Space Mono + DM Sans (non-blocking, system fallback)
- **Chart.js CDN** – only in the exported interactive HTML

## Tests

```bash
node run_tests.js             # pure functions, extracted from the HTML with extractFn()
python3 run_browser_tests.py  # tests.html in headless Chrome: rendering, exports, narrow screen
```

Both run in GitHub Actions (`.github/workflows/tests.yml`) on every push and pull request. Functions used by the interactive export must be listed in `fns` in `exportHTMLInteractive()`. `extractFn()` is a simple scanner: avoid apostrophes in comments and spaces around `/` inside functions that it extracts.

On a version bump update `APP_VERSION`, the static version badge, `index.html` (`?v=`), both test files and `CHANGELOG.md`.

## Architecture

Everything lives in a single HTML file, divided into clearly delimited JS sections marked with `// ═══ SECTION NAME ═══`.

### Data flow

```
File drop/pick → handleFile() → parseEDI() → render() → [charts + map + tables]
                                           ↘ saveLogToStorage(text, name, meta)
LocalStorage → loadStoredLog(i) → parseEDI() → render()
```

1. **`parseEDI(text)`** — splits on `[QSORecords` section; each semicolon-delimited line becomes a `qso` object `{call, mode, wwl, dist, hh, mi, dd, mm, yy, ...}`. Header key=value pairs go into `header{}`. Mode integers are EDI codes: 0/blank=not stated, 1=SSB, 2=CW, 3=SSB/CW, 4=CW/SSB, 5=AM, 6=FM, 7=RTTY/MGM, 8=SSTV, 9=ATV. Header lines are read only before the first section after `[REG1TEST;1]`, so `[Remarks]` text cannot overwrite them. Records with an invalid date or time are skipped with a warning.

2. **`render(data)`** — called with `{header, qsos}`. Enriches QSOs with azimuth/distance from home locator (`header['pwwlo']`), sorts chronologically, calls `markDupes(qsos, _dupeMode)`, then builds all visualisations. Stores the last data in `_lastRenderData` so language switching can re-render without re-parsing. `valid = qsos.filter(q => q.dist > 0 && !q.isDupe)` — the base for points, squares, countries and most charts (see Charts).

3. **`markDupes(qsos, mode)`** — marks duplicate QSOs in chronological order. `mode='call'` (default): key is callsign only; `mode='call+mode'`: key is `call\x00mode`. Sets `q.isDupe = true` on all but the first occurrence with a valid locator. Must be called after chronological sort.

4. **Locator math** — `locToLatLon(loc)` converts 6-char Maidenhead locator to lat/lon. `bearing()` and `haversine()` compute azimuth and great-circle distance. `haversine()` returns a raw float (no rounding); `iaruDistance()` applies the IARU Region 1 formula (111.2 km per degree, truncate, +1; same locator = 1). There is no fallback home locator: without a valid `PWWLo` a warning is shown and distances are 0.

5. **Country prefix table** — `PFX` array of `[RegExp, 'XX (COUNTRY)']` pairs, order-sensitive (more specific prefixes first, e.g. `HB0` before `HB`). `getCountry(call)` strips portable suffix before matching.

6. **Charts** — Chart.js instances stored in `charts{}` object, destroyed on reload via `destroyCharts()`. Custom canvas compass (`compassCanvas`) drawn with raw 2D API. Charts use `valid` QSOs, except hourly activity and mode breakdown, which show all QSOs including duplicates.

7. **SVG map** — Mercator projection covering lon -12..42, lat 34..72. Country outlines baked in as `EU_SVG_PATHS` array (Natural Earth data). Zoom/pan state in `_vx, _vy, _vz`. Data layer (`#dataLayer`) rebuilt on color-mode change; base layer (`#baseLayer`) built once. Three coloring modes: distance, QSO count, mode (`modeRGB()` per EDI mode code).

8. **PNG export** — `exportPNG(id)` handles three element types: Chart.js `<canvas>` (straightforward), `<svg>` map (serialize → base64 → Image → canvas), and the country bars `<div>` (re-draw manually onto canvas since `foreignObject` is unreliable).

### I18N

`STRINGS` object with `sl` and `en` keys. `t(key)` resolves with `_lang` fallback to `sl`. Static DOM elements use `data-i18n` attribute; dynamic content is re-rendered on language switch via `setLang()`.

### Key global state

| Variable | Purpose |
|---|---|
| `_lang` | Current UI language (`'sl'` or `'en'`) |
| `_lastRenderData` | Last parsed `{header, qsos}` for language re-render |
| `charts` | Chart.js instance registry |
| `_mapQsosData`, `_mapHomeLocStr`, `_mapColorMode` | Map render state |
| `_vx, _vy, _vz` | SVG map pan/zoom |
| `_workedBounds` | Bounding box of worked locators for auto-fit |
| `_dupeMode` | Duplicate detection mode: `'call'` (default) or `'call+mode'` |
| `_allQsos`, `_sortCol`, `_sortDir`, `_allBodyHtml` | All-QSOs table sort/filter state (`var`, not `let`, so accessible via `window` in tests) |

### LocalStorage persistence (v1.6)

Key `ediLogHistory` holds a JSON array of up to `MAX_LOGS=5` entries `{text, name, time, call, contest}`. Entries older than `LOG_MAX_AGE_DAYS=30` are cleaned on each `saveLogToStorage()` call. `saveLogToStorage(ediText, fileName, meta?)` accepts an optional `meta={call, contest}` to avoid re-parsing the EDI text when the caller already has a parsed header.

## EDI format notes

REG1TEST EDI v1 fields used:
- Header: `PCall` (callsign), `TName` (contest name), `PBand` (band), `PWWLo` (own locator), `PSect` (section), `MOpe1` (operators), `SPowe` (TX power), `SAnte` (antenna), `TDate`. Declared totals (`CQSOP`, `CWWLs`, `CDXCs`) are ignored; the app always computes from valid QSOs
- QSO record columns (0-based): `[0]`date YYMMDD, `[1]`time HHMM, `[2]`callsign, `[3]`mode, `[5]`sent serial, `[7]`received serial, `[9]`worked WWL, `[10]`distance km

## Style conventions

- Dark theme CSS variables defined in `:root` (`--bg`, `--bg2`, `--bg3`, `--border`, `--text`, `--muted`, `--accent` blue, `--accent2` green, `--accent3` orange, `--accent4` red)
- Fonts: `'Space Mono'` monospace for callsigns/numbers, `'DM Sans'` sans-serif for body text
- All chart colors use consistent palette: SSB=`#58a6ff`, CW=`#3fb950`, FM=`#f0883e`
