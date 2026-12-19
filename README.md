# HCR2 Setup Demo – GitHub Pages Grundstruktur

Diese Struktur ist für **GitHub Pages** vorbereitet. GitHub Pages kann statische Dateien direkt aus einem Repository veröffentlichen, und als Quelle kann dabei die **Root** oder ein **`/docs`-Ordner** verwendet werden.

https://johannes-auer.github.io/hcr2-adventure-guide/

## Ordnerstruktur

```text
hcr2-adventure-guide/
├─ README.md
├─ docs/                  ← wird von GitHub Pages veröffentlicht
│  ├─ index.html          ← Website (Reiter: Setups, Maps, Fuel)
│  └─ data.json           ← Maps, Fahrzeuge, Tuning-Teile, Setups, Sprit
├─ scripts/
│  └─ validate_data.py    ← prüft data.json auf Fehler
└─ .github/workflows/
   └─ validate-data.yml   ← führt die Prüfung bei jedem Push aus
```

## Warum `docs/`?

GitHub Pages unterstützt bei Projekt-Repositories das Veröffentlichen aus dem Repository-Root oder aus einem **`/docs`-Ordner** auf dem gewählten Branch. Das ist praktisch, weil du später im gleichen Repository auch Notizen, Quellen oder Arbeitsdateien ablegen kannst, ohne dass alles direkt öffentlich als Website ausgeliefert wird.

## Was liegt wo?

- `docs/index.html` → deine eigentliche Website
- `docs/data.json` → deine Maps, Fahrzeuge und Setups
- `scripts/validate_data.py` → prüft, ob alle Map- und Fahrzeug-IDs existieren, keine Kombination doppelt ist und jedes Tuning-Teil auf dem Fahrzeug erlaubt ist
- `README.md` → Erklärung für dich oder andere Mitwirkende

Die Website lädt die JSON-Datei mit `fetch('./data.json')`, deshalb liegen `index.html` und `data.json` im selben veröffentlichten Ordner.

## So gehst du auf GitHub vor

1. Erstelle ein neues **öffentliches Repository** auf GitHub.
2. Lade den Inhalt dieses Ordners hoch.
3. Öffne auf GitHub **Settings → Pages**.
4. Wähle bei **Build and deployment** als Source: **Deploy from a branch**.
5. Wähle deinen Branch, meist **main**.
6. Wähle als Folder **/docs**. GitHub Pages veröffentlicht dann genau diesen Ordner.
7. Nach kurzer Zeit bekommst du eine URL im Stil:
   `https://DEINNAME.github.io/REPO-NAME/`

## So pflegst du später neue Daten

Du bearbeitest nur `docs/data.json`. Jede Zeile ist ein Eintrag:

```json
{"mapId": "forest", "vehicleId": "offroader", "parts": ["Magnet", "Wings", "Nitro"]}
```

- Optionale Felder pro Setup: `src` (Quelle, Schlüssel aus `setupSources`), `note`/`noteDe` (Hinweis EN/DE), `easier` (einfachere Variante), `alternative` (gleichwertige Alternative), `community` (abweichendes Weltrekord-Setup zu deinem eigenen), `confirmedBy` (Quelle bestätigt dein Setup), `unsure: true` (unsicherer Eintrag, wird markiert).
- Die meisten Setups (`"src": "zorro"`) stammen aus Zorros Adventure-Setup-Discord über https://reference.hcr2info.com/adventure-setups/ (Weltrekord-Setups, Stand Juni 2024, pro Fahrzeug teils später aktualisiert). Deine eigenen Setups (`"src": "notes"`) haben Vorrang.
- Neues Setup: eine Zeile in `setups` ergänzen. Die `mapId` muss in `maps` stehen, die `vehicleId` in `vehicles`, die Teile in `parts`.
- Fahrzeug fertig: bei dem Fahrzeug `"status": "done"` setzen (sonst `"wip"`).
- Neue Map: Eintrag in `maps` mit `"type": "normal"` oder `"special"`.
- Sprit: Feld `fuel` beim Fahrzeug (`fixed`, `mastery`, `upgrade`, `battery` oder `unknown`).

Danach prüfen:

```bash
python3 scripts/validate_data.py
```

Auf GitHub läuft die Prüfung automatisch bei jedem Push (Reiter **Actions**).

## Lokal testen

Wenn du lokal testen willst, starte im Projektordner einen kleinen Webserver:

```bash
python -m http.server 8000
```

Dann öffnest du:

```text
http://localhost:8000/docs/
```

## Später sinnvoll erweiterbar

- `docs/admin.html` für eine kleine Admin-GUI
- `docs/assets/` für Logos oder Vorschaubilder
- `docs/data/` für mehrere JSON-Dateien statt nur einer Datei
- GitHub Actions für automatische Prüfungen oder Deployments

## GitHub Pages kurz erklärt

##Notes
stocker -> all maps -> jump shocks, landing boost, wings
stocker -> mountain -> wings, winter tires, wheele boost
muscle car -> Forest -> magnet, wings, overcharged turbo
muscle car city -> wings, magnet, thrusters
muscle car -> mountain -> wings, winter tires, wheelie boost
muscle car -> unter wasser -> wings, Overcharged Turbo, jump shocks
muscle car -> winter -> wings, Overcharged Turbo, jump shocks
muscle car -> bergwerk kangaroo
buscle car -> wüste/sand -> wings, winter tires, Overcharged Turbo
buscle car -> Schlamm -> wings, winter tires, Overcharged Turbo
buscle car -> harter winter -> kangoroo
muscle car -> beim rest der welten ist auch kangoroo zu nehmen
off-roader -> Countryside -< nitro, wheelie boost, wings
off-roader  -> Forest ->  magnet, wings, nitro
off-roader ->stadt -> magnet, wings, nitro
off-roader -> mountain -> magnet, wheelie boost, wings
off-roader -> unter wasser -> magnet, wings, nitro
off-roader ->  winter -> magnet, wings, nitro
off-roader -> Berg -> magnet, wings, nitro
off-roader -> dessert einfache map?-> wheelie boost, wings, nitro
off-roader -> sandstrand -> wheelie boost, wings, nitro
off-roader -> schlamm -> wheelie boost, wings, nitro
off-roader -> harter winter-> wheelie boost, wings, nitro
off-roader -> robotter -> wheelie boost, wings, nitro
off-roader -> karusel-> magnet, wings, nitro
off-roader -> savanna-> magnet, wings, nitro
off-roader -> wunderland -> wheelie boost, wings, nitro
off-roader -> canyon -> wheelie boost, wings, nitro
off-roader -> stadt bei nacht -> wheelie boost, wings, nitro
off-roader -> Spring Falls -> magnet, wings, nitro
off-roader -> moon -> wheelie boost, wings, nitro
rock bouncer -> Countryside -> wings, coin boost, wheelie boost
rock bouncer -> Forest -> magnet, wings, (wheelie boost, oder fume boost)
rock bouncer -> stadt -> wings, thrusters, magnet
rock bouncer -> mountain -> jump shocks, wings, fume boost
rock bouncer -> wasser -> wings, fume boost,  magnet
rock bouncer -> winter -> wings, fume boost,  magnet
rock bouncer -> bergwert -> wings, jump shocks, fume boost
rock bouncer -> dessert -> wings, jump shocks, fume boost
rock bouncer -> sand  -> wings, fume boost,  magnet
rock bouncer -> schlamm  -> wings, fume boost,  magnet
rock bouncer -> harter winter-> wings, jumps, wheelie boost
rock bouncer ->robot -> kangoroo
rock bouncer -> mystic-> wings, wheelie boost, jump shocks
rock bouncer -> karusell-> nitro, jump shocks, wings
rock bouncer -> canyon -> kangoroo
rock bouncer ->finstere stadt -> wings, jump shocks, wheelie boost
rock bouncer -> moon -> kangoroo

GitHub Pages ist ein **Static Site Hosting Service** für HTML-, CSS- und JavaScript-Dateien direkt aus einem GitHub-Repository. Für dein Projekt ist das ideal, weil du keine Datenbank und keinen Server brauchst, solange deine Inhalte in `data.json` liegen.
