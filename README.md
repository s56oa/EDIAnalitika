# EDI Log Analitika / EDI Log Analytics

Spletna aplikacija za analizo radioamaterskih tekmovalnih dnevnikov v formatu REG1TEST EDI.  
Web application for analysing amateur radio contest logs in REG1TEST EDI format.

**▶ Odpri aplikacijo / Open the app: [s56oa.github.io/EDIAnalitika](https://s56oa.github.io/EDIAnalitika/)**

[Slovenščina](#slovenščina) · [English](#english) · [Spremembe / Changelog](CHANGELOG.md)

![EDI Log Analitika z vzorčnim dnevnikom S59DGO / with the S59DGO sample log](docs/screenshot.png)

![Karta lokatorjev, barva = razdalja / Locator map, colour = distance](docs/map.png)

---

## Slovenščina

### Opis

EDI Log Analitika je enostranska spletna aplikacija, ki uvozi vaš tekmovalni dnevnik v formatu REG1TEST EDI (v1) in ga vizualizira z naborom interaktivnih grafikonov ter kart. Celotna obdelava poteka v brskalniku — datoteka se nikoli ne pošlje na strežnik.

Namenjena je radioamaterjem, ki tekmujejo v VHF (in UHF) tekmovanjih, kjer se za izmenjavo dnevnikov uporablja format EDI. Vmesnik je na voljo v slovenskem in angleškem jeziku.

### Funkcionalnosti

- **Uvoz EDI datoteke** — povleci in spusti ali klasična izbira datoteke
- **Metrike tekmovanja** — število QSO, točke, kvadranti WWL, DXCC, maksimalna razdalja, moč oddajnika
- **Aktivnost po urah (UTC)** — stolpični grafikon z upoštevanjem preseka polnoči
- **Porazdelitev razdalj** — histogram po korakih 100 km; zadnji razred zajame vse nad 700 km
- **Način dela** — tortni grafikon po načinih dela (SSB, CW, FM in drugi načini iz specifikacije EDI)
- **Kompasni diagram** — polarni diagram azimut + razdalja z interaktivnim povečanjem posameznih QSO ob premiku miške
- **Scatter: azimut vs. razdalja** — razpršeni diagram po načinu dela
- **Zveze po državah** — vrstičasti grafikon z detekcijo prefiksa
- **Geografska karta lokatorjev** — SVG karta z Mercatorjevo projekcijo, premaknljiva in z možnostjo povečave; trije načini barvanja (razdalja / število QSO / način dela)
- **Timeline QSO** — točkovni grafikon čas (UTC) vs. razdalja, obarvan po načinu dela
- **Kumulativne točke** — stopničasti grafikon naraščanja skupnih km skozi čas tekmovanja
- **Heatmap aktivnosti** — barvna matrika ura × razdalja (razredi po 100 km); izpostavi "zlato uro"
- **Animirana karta zvez** — kronološko predvajanje QSO na SVG karti s časovnim drsnikom, prikazom UTC časa in statistike; nastavljiva hitrost, povečava in premikanje
- **Tabeli QSO** — Top 15 po razdalji in celotna tabela vseh zvez
- **Izvoz PNG** — vsak grafikon in karta se izvozi kot PNG slika z imenom postaje
- **Izvoz poročila v HTML** — gumb "Izvozi HTML" ustvari samostojno `.html` datoteko z vsemi grafikoni kot vgrajenimi PNG slikami, karto kot inline SVG in tabelami kot statičen HTML brez JavaScript ali zunanjih odvisnosti; primerno za WordPress, e-pošto ali arhiviranje
- **Izvoz interaktivnega HTML** — gumb "Izvozi interaktivni HTML" ustvari polno interaktivno `.html` datoteko z vgrajenimi QSO podatki (JSON); vsi grafikoni, karta, animacija in filter so funkcionalni; iz glave EDI se prenesejo le prikazana polja; za grafikone je potreben internet (Chart.js s CDN); primerno za gostovanje na statičnih straneh
- **Detekcija duplikatov** — samodejno zazna dvojne zveze; privzeti način `po znaku`; opcija `po znaku + načinu`; gumba v glavi tabele "Vse zveze" preklopita med načinoma; duplikati so označeni z značko DUPE in ne štejejo za točke, kvadrante in države; skupno število QSO, aktivnost po urah in način dela prikazujejo vse zveze
- **Izvoz CSV** — gumb "Izvozi CSV" prenese celotno QSO tabelo kot `.csv` datoteko z UTF-8 BOM; semicolon-ločena; stolpci: `#`, `Date`, `Time (UTC)`, `Callsign`, `Mode`, `Locator`, `Distance (km)`, `Azimuth (°)`, `Duplicate`; vse zveze vključene (veljavne in duplikati)
- **Shranjevanje dnevnika** — zadnjih 5 naloženih dnevnikov se avtomatsko shrani v `localStorage`; gumbi "Nadaljuj z zadnjim dnevnikom" omogočajo takojšen ponovni dostop brez ponovnega nalaganja datoteke; vnosi se samodejno počistijo po 30 dneh
- **Filter tabele QSO** — iskalno polje za takojšnje filtriranje tabele vseh zvez po klicnem znaku, lokatorju ali načinu dela
- **Razvrščanje stolpcev tabele** — klik na glavo stolpca tabele "Vse zveze" razvrsti naraščajoče ali padajoče (▲/▼); razvrščanje se ohrani ob hkratnem filtriranju; stolpec `#` prikazuje izvirni kronološki vrstni red
- **Validacija EDI datoteke** — `parseEDI()` preverja datum (YYMMDD), čas (HHMM) in kodo načina dela (0–9 ali prazno); zveza z neveljavnim datumom ali časom se preskoči, neznan način dela se upošteva kot SSB; če manjka lastni lokator, se točke ne izračunajo; opozorila z vrstico in vzrokom se prikažejo v oranžnem panelu pod metrikami
- **Svetla / temna tema** — gumb ☀️/🌙 v glavi preklopi temo; izbira se ohrani v `localStorage`
- **Tisk / PDF** — gumb za tiskanje oziroma shranjevanje v PDF neposredno iz brskalnika
- **Dvojezičnost** — SL / EN preklapljanje brez ponovnega nalaganja datoteke
- **Footer z licenco MIT** — klik na "MIT License" v nogi strani odpre overlay z besedilom licence

### Uporaba

1. Odpri [spletno aplikacijo](https://s56oa.github.io/EDIAnalitika/) ali preneseno datoteko `edi_analytics.html` v brskalniku (Chrome, Firefox, Edge, Safari).
2. Povleci EDI datoteko na označeno polje ali klikni **Izberi datoteko**.
3. Analize se prikažejo takoj.
4. Za izvoz klikni **PNG** pri želenem grafikonu ali **Natisni / PDF** za celotno poročilo.
5. Za uvoz novega dnevnika klikni **↩ Nov dnevnik**.

Za preizkus lahko uporabiš vzorčni dnevnik [S59DGOJulijsko2021.edi](S59DGOJulijsko2021.edi).

### Format EDI

Aplikacija podpira format **REG1TEST EDI v1** — standardni format za izmenjavo dnevnikov VHF tekmovanj v Evropi. Datoteka mora imeti končnico `.edi` ali `.EDI`. Dnevnik se ne pošilja nikamor; celotna obdelava je lokalna v brskalniku.

Tipične vrednosti iz glave, ki jih aplikacija prebere:

| Ključ EDI | Pomen |
|---|---|
| `PCall` | Klicni znak postaje |
| `PWWLo` | Lokator domače postaje (Maidenhead, 6 znakov); obvezen za izračun točk |
| `PBand` | Band (npr. `144 MHz`) |
| `TName` | Ime tekmovanja |
| `MOpe1` | Operatorji (ločeni s podpičji) |
| `TDate` | Datum tekmovanja |
| `PSect` | Kategorija |
| `SPowe`, `SAnte` | Moč oddajnika in antena |

Deklarirane vrednosti v glavi (`CQSOP`, `CWWLs`, `CDXCs`) se ne upoštevajo; aplikacija rezultate vedno izračuna sama.

Stolpci zapisa QSO (od 0): `[0]` datum YYMMDD, `[1]` čas HHMM, `[2]` klicni znak, `[3]` način dela (0/prazno=ni navedeno, 1=SSB, 2=CW, 3=SSB/CW, 4=CW/SSB, 5=AM, 6=FM, 7=RTTY/MGM, 8=SSTV, 9=ATV), `[9]` lokator korespondenta.

### Točkovanje

Točke se računajo po pravilih IARU Region 1 (VHF Handbook) za tekmovanja z 1 točko na kilometer: razdalja med središčema lokatorjev z 111,2 km na stopinjo, odrezana na cel kilometer, plus 1. Zveza v istem lokatorju šteje 1 točko. Množitelji za milimetrske pasove in posebna pravila za tekmovanja MGM niso podprti.

Rezultat se lahko za kakšno točko razlikuje od tekmovalnega programa: v vzorčnem dnevniku je DH2UAK oddaljen natanko 695 km, kar po pravilu da 696 točk, program pa je zapisal 695.

### Prepoznavanje držav

Država se določi iz prefiksa klicnega znaka z vgrajeno tabelo, ki pokriva večino evropskih entitet DXCC. Ločeno se štejejo tudi GM, GW, GI, GD, GJ, GU, Korzika, Sardinija, Baleari, Kanarski otoki, Ceuta/Melilla, Alandski otoki, Kreta, Dodekanez in Kaliningrad. Nekatere manjše entitete, npr. Madeira in azijski del Rusije, niso ločene. Pripone, kot sta `/P` in `/M`, se pri tem ne upoštevajo; pri iskanju duplikatov pa sta `S57M` in `S57M/P` različni postaji.

### Tehnične podrobnosti

- Ena datoteka HTML, CSS, JavaScript — brez ogrodij, brez strežnika, brez namestitvenih korakov.
- **Brez internetnih odvisnosti za osnovno delovanje**: Chart.js 4.4.1 je vgrajen neposredno v HTML (offline grafikoni); Google Fonts se nalagajo neblokirno z `<link rel="preload">` vzorcem — brskalniški sistemski font se uporabi kot fallback.
- Karta Evrope je vgrajena kot SVG poti (Natural Earth podatki) — ne zahteva internetne povezave.
- Podprti brskalniki: Chrome 99+, Firefox 112+, Edge 99+, Safari 15.4+.

### Testiranje

Testi se samodejno poženejo na GitHubu ob vsakem pushu in PR-ju ([tests.yml](.github/workflows/tests.yml)).

Testi v ukazni vrstici (`run_tests.js`, 279 primerov) pokrivajo čiste funkcije: `parseEDI`, `locToLatLon`, `haversine`, `bearing`, `getCountry`, `escapeHTML`, `modeName`, `mapThemeColors`, `exportCSV`, `markDupes`, `formatLogTime`, `getLogHistory`, `saveLogToStorage`, `clearStoredLog`, točkovanje vzorčnega dnevnika in razvrščanje tabele. Brskalniški testi (`tests.html`, 212 primerov) preverjajo tudi izris, izvoze in ozek zaslon.

**V brskalniku** (`tests.html`) — zahteva lokalni strežnik zaradi same-origin politike za `iframe`:
```bash
python3 -m http.server 8080
# nato odpri http://localhost:8080/tests.html
```
Rezultati se prikažejo vizualno v strani (zeleno ✓ / rdeče ✗).

Isti testi brez okna, potrebna sta Python 3 in Chrome ali Chromium:
```bash
python3 run_browser_tests.py
```

**V ukazni vrstici** z Node.js — brez strežnika, brez zunanjih odvisnosti:
```bash
node run_tests.js
```

### Zasebnost

- Datoteka EDI se obdela v brskalniku in se ne pošlje na noben strežnik. Brez piškotkov, sledenja in analitike.
- Zadnjih 5 dnevnikov, vključno z naslovom in telefonom iz glave, ostane v `localStorage` tega brskalnika; starejši od 30 dni se odstranijo ob shranjevanju naslednjega dnevnika. Na skupnem računalniku uporabi **Počisti zgodovino**.
- Pisave se nalagajo z Google Fonts, zato Google ob tem vidi tvoj naslov IP.
- Interaktivni HTML, izvožen pred v1.8, vsebuje celotno glavo EDI (naslov, telefon, e-pošta). Če je javno objavljen, ga izvozi znova.

### Avtor

**S56OA — Ognjen Antonič**  
GitHub: [https://github.com/s56oa/EDIAnalitika](https://github.com/s56oa/EDIAnalitika)

### Licenca

Projekt je objavljen pod [licenco MIT](LICENSE).

---

## English

### Description

EDI Log Analytics is a single-page web application that imports your REG1TEST EDI (v1) amateur radio contest log and visualises it with a set of interactive charts and maps. All processing happens in the browser — the file is never sent to any server.

It is aimed at amateur radio operators who participate in VHF (and UHF) contests where the EDI format is used for log exchange. The interface is available in Slovenian and English.

### Features

- **EDI file import** — drag & drop or classic file picker
- **Contest metrics** — total QSOs, points, WWL squares, DXCC count, maximum distance, TX power
- **Hourly activity (UTC)** — bar chart with correct handling of midnight crossovers
- **Distance distribution** — histogram in 100 km bins; the last bin holds everything over 700 km
- **Mode breakdown** — doughnut chart by mode (SSB, CW, FM and the other modes of the EDI specification)
- **Compass diagram** — polar chart of azimuth + distance with per-QSO hover tooltip
- **Scatter: azimuth vs. distance** — scatter plot grouped by mode
- **QSOs by country** — horizontal bar chart with automatic prefix detection
- **Locator map** — pannable and zoomable SVG map (Mercator projection) with three colour modes: distance / QSO count / operating mode
- **QSO timeline** — scatter plot of time (UTC) vs. distance, colour-coded by mode
- **Cumulative points** — stepped line chart of accumulated km over contest time
- **Activity heatmap** — colour matrix of contest hour × distance bucket (100 km bins); highlights the "golden hour"
- **Animated QSO map** — chronological replay of QSOs on a zoomable SVG map with play/pause, time slider, UTC clock, QSO/km counter and adjustable speed
- **QSO tables** — Top 15 by distance and full log table
- **PNG export** — each chart and the map can be saved as a PNG image named after the station callsign
- **HTML report export** — "Export HTML" button generates a self-contained `.html` file with all charts as embedded PNG images, the map as inline SVG, and tables as static HTML — no JavaScript or external dependencies; suitable for WordPress, email, or archiving
- **Interactive HTML export** — "Export interactive HTML" button generates a fully interactive `.html` file with QSO data embedded as JSON; all charts, map, animated replay, and QSO filter work without a file reader; only the displayed EDI header fields are included; charts need internet access (Chart.js from a CDN); suitable for static hosting
- **Duplicate detection** — automatically detects duplicate QSOs; default mode `by callsign`; option `by callsign + mode`; toggle buttons in the "All QSOs" table header switch between modes; duplicates are marked with a DUPE badge and do not count for points, squares or countries; the QSO total, hourly activity and mode breakdown show all QSOs
- **CSV export** — "Export CSV" button downloads the full QSO table as a `.csv` file with UTF-8 BOM; semicolon-delimited; columns: `#`, `Date`, `Time (UTC)`, `Callsign`, `Mode`, `Locator`, `Distance (km)`, `Azimuth (°)`, `Duplicate`; all QSOs included (valid and duplicates)
- **Log history** — last 5 loaded logs are saved automatically to `localStorage`; "Resume last log" buttons allow instant reload without re-selecting the file; entries expire after 30 days
- **QSO table filter** — instant search box above the full QSO table; filters by callsign, locator, or mode
- **Table column sorting** — click any column header in the "All QSOs" table to sort ascending or descending (▲/▼); sort order is preserved when filtering; the `#` column shows the original chronological index
- **EDI validation** — `parseEDI()` checks the date (YYMMDD), time (HHMM) and mode code (0–9 or blank); a QSO with an invalid date or time is skipped, an unknown mode is treated as SSB; without an own locator no points are calculated; warnings with line number and reason are shown in an amber panel below the metrics
- **Light / dark theme** — ☀️/🌙 toggle in the header switches themes; preference is saved in `localStorage`
- **Print / PDF** — one-click print or browser Save-as-PDF for a complete statistics report
- **Bilingual UI** — SL / EN switching without re-loading the file
- **MIT License footer** — clicking "MIT License" in the page footer opens an overlay with the full license text

### Usage

1. Open the [web app](https://s56oa.github.io/EDIAnalitika/) or a downloaded `edi_analytics.html` in a browser (Chrome, Firefox, Edge, Safari).
2. Drag your EDI file onto the marked area or click **Choose file**.
3. All analytics appear immediately.
4. To export, click **PNG** next to any chart or **Print / PDF** for the full report.
5. To load a new log, click **↩ New log**.

To try it out, use the sample log [S59DGOJulijsko2021.edi](S59DGOJulijsko2021.edi).

### EDI Format

The application supports the **REG1TEST EDI v1** format — the standard log exchange format for VHF contests in Europe. The file must have a `.edi` or `.EDI` extension. No data leaves the browser; all processing is local.

Key EDI header fields read by the application:

| EDI key | Meaning |
|---|---|
| `PCall` | Station callsign |
| `PWWLo` | Home locator (Maidenhead, 6 characters); required for scoring |
| `PBand` | Band (e.g. `144 MHz`) |
| `TName` | Contest name |
| `MOpe1` | Operators (semicolon-separated) |
| `TDate` | Contest date |
| `PSect` | Section |
| `SPowe`, `SAnte` | TX power and antenna |

Declared values in the header (`CQSOP`, `CWWLs`, `CDXCs`) are ignored; the application always computes the results itself.

QSO record columns (0-based): `[0]` date YYMMDD, `[1]` time HHMM, `[2]` callsign, `[3]` mode (0/blank=not stated, 1=SSB, 2=CW, 3=SSB/CW, 4=CW/SSB, 5=AM, 6=FM, 7=RTTY/MGM, 8=SSTV, 9=ATV), `[9]` worked locator.

### Scoring

Points follow the IARU Region 1 rules (VHF Handbook) for contests with 1 point per kilometre: the distance between locator centres at 111.2 km per degree, truncated to a whole kilometre, plus 1. A QSO within the same locator counts 1 point. Millimetre-band multipliers and the special MGM contest rules are not supported.

The result can differ from a contest logger by a point or so: in the sample log DH2UAK is exactly 695 km away, which gives 696 points by the rule, while the logger recorded 695.

### Technical Details

- Single HTML file — CSS and JavaScript included inline. No framework, no server, no installation.
- **No internet required for core functionality**: Chart.js 4.4.1 is bundled directly in the HTML (offline charts); Google Fonts load non-blocking via `<link rel="preload">` — the browser's system font is used as fallback when offline.
- The European map is embedded as SVG paths (Natural Earth data) and requires no internet connection.
- Supported browsers: Chrome 99+, Firefox 112+, Edge 99+, Safari 15.4+.

### Country Prefix Detection

The application includes a built-in prefix table covering most European DXCC entities. GM, GW, GI, GD, GJ, GU, Corsica, Sardinia, the Balearic and Canary Islands, Ceuta/Melilla, the Aland Islands, Crete, the Dodecanese and Kaliningrad are counted separately. Some smaller entities, such as Madeira and Asiatic Russia, are not. Detection is regex-based, with more specific prefixes (e.g. `HB0` for Liechtenstein) checked before broader ones (e.g. `HB` for Switzerland). Portable suffixes (`/P`, `/M`, etc.) are stripped before matching; for duplicate detection, however, `S57M` and `S57M/P` are different stations.

### Testing

Tests run automatically on GitHub on every push and pull request ([tests.yml](.github/workflows/tests.yml)).

The command-line tests (`run_tests.js`, 279 cases) cover the pure functions: `parseEDI`, `locToLatLon`, `haversine`, `bearing`, `getCountry`, `escapeHTML`, `modeName`, `mapThemeColors`, `exportCSV`, `markDupes`, `formatLogTime`, `getLogHistory`, `saveLogToStorage`, `clearStoredLog`, scoring of the sample log and table sorting. The browser tests (`tests.html`, 212 cases) also check rendering, exports and a narrow screen.

**In the browser** (`tests.html`) — requires a local server due to iframe same-origin policy:
```bash
python3 -m http.server 8080
# then open http://localhost:8080/tests.html
```
Results are displayed visually in the page (green ✓ / red ✗).

The same tests without a window; requires Python 3 and Chrome or Chromium:
```bash
python3 run_browser_tests.py
```

**Command line** with Node.js — no server, no external dependencies:
```bash
node run_tests.js
```

### Privacy

- The EDI file is processed in the browser and is not sent to any server. No cookies, no tracking, no analytics.
- The last 5 logs, including the address and phone number from the header, stay in this browser's `localStorage`; those older than 30 days are removed when the next log is saved. On a shared computer, use **Clear history**.
- Fonts are loaded from Google Fonts, so Google sees your IP address.
- An interactive HTML file exported before v1.8 contains the full EDI header (address, phone, e-mail). If it is published, export it again.

### Author

**S56OA — Ognjen Antonič**  
GitHub: [https://github.com/s56oa/EDIAnalitika](https://github.com/s56oa/EDIAnalitika)

### License

This project is released under the [MIT License](LICENSE).
