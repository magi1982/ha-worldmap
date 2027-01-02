<p align="center">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/banner.de.png" width="100%" alt="Worldmap – alle Reisen auf einer Karte, ganz lokal">
</p>

<h1 align="center">Alle deine Reisen auf einer Karte – ganz lokal.</h1>

<p align="center">
  <a href="https://github.com/magi1982/ha-worldmap/releases"><img src="https://img.shields.io/badge/dynamic/yaml?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmagi1982%2Fha-worldmap%2Fmain%2Fworldmap%2Fconfig.yaml&amp;query=%24.version&amp;label=version&amp;color=1E63E9&amp;style=for-the-badge" alt="Version"></a>
  <a href="https://www.home-assistant.io/"><img src="https://img.shields.io/badge/Home%20Assistant-app-18A0D8?style=for-the-badge" alt="Home Assistant app"></a>
  <a href="https://github.com/magi1982/ha-worldmap/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/magi1982/ha-worldmap/ci.yml?branch=main&amp;label=CI&amp;style=for-the-badge" alt="CI"></a>
  <a href="https://github.com/magi1982/ha-worldmap/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-2DA44E?style=for-the-badge" alt="License: MIT"></a>
</p>


<p align="center">
  <a href="README.md"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/pill-en-off.png" height="32" alt="English"></a>
  <a href="README.de.md"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/pill-de-on.png" height="32" alt="Deutsch"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/stats-de-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/stats-de-light.png" width="100%" alt="Zahlen">
</picture>

Worldmap ist eine Home-Assistant-App, die sammelt, wo du überall warst – live von den Handys, aus Exporten der
Google-Zeitachse und aus Reiselisten. Sie erkennt Reisen, stellt ein paar kluge Fragen („Wer war dabei?“) und zeigt alles
auf einer schnellen, schönen Karte mit fünf Ansichten. Alles läuft in der App, kein Cloud-Dienst nötig.

> Alle Bilder zeigen erfundene Beispieldaten.

<!-- magi-glance:start -->
### Auf einen Blick

- **Was es macht:** Worldmap ist eine Home-Assistant-App, die alle deine Reisen auf einer Karte zeigt. Sie sammelt Orte live von deinen Handys (Home Assistant oder OwnTracks), aus Google-Timeline-Exporten und aus Reiselisten. Sie erkennt Reisen und zeigt sie in fünf Kartenansichten.
- **Für wen:** Personen und Familien, die eine private Reisekarte und einen Standortverlauf wollen, der zu Hause bleibt.
- **Was es ersetzt:** Eine lokale Alternative zu Google Maps Timeline und Online-Reisekarten. Alles läuft in der App und funktioniert offline.
<!-- magi-glance:end -->

## Das Wichtigste

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/tiles-de-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/tiles-de-light.png" width="100%" alt="Das Wichtigste">
</picture>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmagi1982%2Fha-worldmap"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-install-de.png" height="48" alt="Zu Home Assistant hinzufügen"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-coffee-de.png" height="48" alt="Kaffee spendieren"></a>
</p>

## Funktionen

| | |
|---|---|
| 🗺️ **Vier Reiter: Übersicht · Karte · Orte · Film** | Auf der Karte wechseln Chips zwischen **Reisen** (wer war wo und womit, Ziele, Flugbögen, Flächen, die zu einer Form verschmelzen, geschätzte Wege mit Fähren für Reisen ohne GPS), **Spuren** (jeder Weg, gefärbt nach Verkehrsmittel, Jahr oder Person), **Orte & Tage** (wo ihr Zeit verbracht habt, Kalender mit jedem Tag), **Regionen** (Kantone, Bundesländer und Provinzen weltweit) und **Reisefilm** (die Kamera fliegt von Reise zu Reise, jede Route zeichnet sich mit Flugzeug, Zug, Auto oder Fähre, Titelkarten, Jahres-Kapitel und Zähler – auch als Video speicherbar). |
| 🛤️ **Echte Bahn- und Strassenlinien** | Lücken zwischen GPS-Punkten werden auf das echte Bahn- und Strassennetz aus OpenStreetMap gelegt. Das Netz entsteht aus Kartenkacheln, die einmal per Kachelnummer geladen und in der App gespeichert werden – es werden nie Positionen gesendet, danach läuft alles offline. Reisen ohne GPS (von Hand erfasst) bekommen für Auto, Wohnmobil und Bus den **echten Weg von einem Routendienst** – OpenStreetMap (gratis) oder Google, jede Etappe einmal angefragt und gespeichert; nur Start und Ziel, auf ~2 km gerundet, verlassen die App. Ohne Dienst und bei langen Lücken folgen die Linien den Hauptstrassen, Bahnlinien und Fähren eines Offline-Weltnetzes (gerade fliegen nur Flugzeuge); kurze Lücken ohne plausiblen Weg werden fein gepunktet verbunden (einstellbar: gepunktet, gerade, offen). Flüge beginnen und enden am echten Flughafen (OurAirports, offline). |
| ❓ **Kluge Fragen – ohne KI** | Ähnliche Reisen (gleiche Gegend, gleiche Art Tag, gleicher Vorschlag) kommen als **eine** Frage – eine Antwort für alle. Antworten lassen sich als **Regel** merken, dieselbe Frage kommt nie wieder. Antworten: jede Person und Gruppe, „Keine Reise (Alltag)“, „Mit Reise davor zusammenlegen“, „Einzeln fragen“. Reisen, bei denen nur das Land bekannt ist, bekommen die Frage **„Wo genau?“** – Ort, Insel oder Region eintippen. |
| 👥 **Personen & Gruppen** | Einzelpersonen und Gruppen (Paar, Familie …) mit Farben. Oben in jeder Karte: alle, eine Person oder eine Gruppe antippen. Zuhause und Arbeit mit Umkreis; die Arbeit erscheint nur auf der Karte, wenn du es einschaltest. |
| 📋 **Reiseliste wie in Excel** | Jede Reise hat einen **Namen** und ihre **Stationen** – Orte oder Flughäfen der Reihe nach, jede mit eigenem Verkehrsmittel (Auto, Zug, Bus, Flug, Wasserflugzeug, Schiff, Wohnmobil, Velo, zu Fuss); Länder und Verkehrsmittel ergeben sich aus den Stationen. In den Einstellungen: Filter pro Spalte, sortieren (neueste oder älteste, km, Nächte, Name, Land, Person – leere Werte zuletzt), Zellen direkt bearbeiten, Zeilen löschen, Zeilen direkt aus Excel oder Google Sheets einfügen (Strg+V). Doppelte werden erkannt. |
| 💾 **Alles in einer Datei** | Das *Worldmap-Paket* enthält alle Reisen mit „Wer war dabei“ und alle GPS-Positionen mit Person – als Sicherung herunterladen und überall wieder importieren. |
| 📦 **Daten & Import** | Eine Seite, die jeden Weg erklärt, wie Daten hineinkommen – von Hand, Worldmap-Paket (das Standardformat dieser Karte), Google-Zeitachse, Home-Assistant-App, OwnTracks, iPhone, Fotogalerien mit **exiftool**, **Claude** die GPS-Daten deiner Fotos auflisten lassen – mit kurzen Knöpfen und pulsierenden ⓘ-Info-Knöpfen für die Details. **Mit KI umwandeln:** eine fertige Anleitung mit dem Worldmap-Format (Kopieren-Knopf und Beispieldatei) – zusammen mit Daten in einem anderen Format einer KI geben und die Antwort hier ablegen. |
| 📥 **Alles importieren** | Reiselisten (CSV/Excel mit Wann oder Von/Bis, Name oder Ziel, Stationen …) – die Ziele landen automatisch auf der Karte –, Google-Zeitachse (Takeout und Export vom Handy, Android und iPhone), iCloud-/exiftool-Foto-CSV, jede CSV/Excel mit Koordinaten, GPX, KML. Aufgezeichnete Reisen (Google-Zeitachse, OwnTracks, Home Assistant, Fotos, GPX) bekommen ihre Stationen aus den Orten, an denen ihr übernachtet habt, mit dem Verkehrsmittel aus den Daten – ein Flug landet am echten Flughafen. Eine Vorschau zeigt, was gefunden wurde; Vorhandenes wird nicht doppelt gespeichert. |
| 📡 **Live ohne Cloud** | Positionen aus `person.*`- / `device_tracker.*`-Entitäten und ein eingebauter **OwnTracks**-Empfang: das Handy sammelt unterwegs und schickt alles, sobald es wieder im Heimnetz ist – ohne Nabu Casa, ohne offenen Port ins Internet. |
| 📅 **Ungenaue Daten** | Eine Reise kann genaue Tage, nur einen Monat oder nur ein Jahr haben – „13.–25.07.2009“, „Juli 2009“ oder „2009“ in die Spalte *Wann* tippen (auch in importierten Listen und Paketen). Karten, Film und Statistik legen sie in die Mitte des Monats oder Jahres und zeigen sie mit „~“. |
| ✍️ **Reisen von Hand** | Der „+“-Knopf fragt kurz nach (Name und Stationen, wann, wie lange, wer, wie gross war die Gegend) – für alte Reisen ohne Daten, überall auf der Welt. Mehrere Stationen mit eigenem Verkehrsmittel, beliebig sortierbar (nach oben und unten schieben) (Flug nach Teneriffa, Schiff nach La Gomera; Flug nach Malé, **Wasserflugzeug** zum Atoll – es fliegt direkt von der vorherigen Station); eine Station kann auch ein **Flughafen** sein – Suche nach Stadt, Flughafen-Name oder Code („Dubai“ → DXB, DWC; „Male Flughafen“ → MLE), das Flugzeug landet genau dort und die nächste Station startet von dort, und „Abflug ab“ wählt einen anderen als deinen Heimatflughafen; Orte aus der eingebauten Liste, aus OpenStreetMap, Google Maps oder einem eingefügten Google-Maps-Link. Autos folgen den echten Strassen (Routendienst), Züge Bahnlinien, Schiffe dem Meer. Ungenaue Reisen (nur ein Land) sind in der Reiseliste markiert. |
| 📊 **Dashboard** | Die Reisen als Zahlen und kleine Bilder statt als Karte: Kennzahlen, um die Erde (und zum Mond), Rekorde, ein Länder-Pass mit Stempeln, eine **Postkarte** pro Reise – die echte Karte mit der Route (Flugbögen, Strassen, Fähren, GPS-Spuren), „Grüsse aus“-Schriftzug, Briefmarke des Landes und Poststempel; antippen dreht sie um (Grüsse, Daten, km pro Verkehrsmittel, wer dabei war, Stationen), wischen oder ‹ › blättert, 🎲 zeigt eine zufällige Erinnerung, ⬇ speichert sie als Bild – ein Kalender der Reisetage, ein Zeitstrahl mit einer Spur pro Person, ein Reise-Rad (wann im Jahr und womit), Lieblingsorte, km und geschätztes CO₂ pro Jahr und „weisse Flecken“ (wie viele Regionen pro Land ihr kennt). Fünf fertige Dashboards als Bildkarten – **Übersicht, Jahresrückblick, Familie, Entdecker, Wandtablet** (grosse Schrift, die Postkarte wechselt alle 15 Sekunden) – oder eine eigene Auswahl mit ✏️ *Anpassen*; Personen und Gruppen als runde Avatare. Jede Kachel hat eine ⓘ-Erklärung. Das Dashboard ist der erste Tab; Worldmap öffnet aber weiterhin auf der Karte. |
| 🔔 **Benachrichtigungen** | Eines deiner Handys wählen (wird automatisch gefunden) oder Hinweis in Home Assistant, wie oft (sofort, täglich, wöchentlich), Test senden. |
| ✨ **Animierte Karte** | Kleine Flugzeuge in der Farbe der Reise fliegen die Flugbögen ab, Züge und Autos fahren Reisen ins Ausland nach. Ein Schalter auf jeder Karte, flüssige 60 fps. |
| 🎨 **Kartenstil mit Versionen** | Jede Karte hat ihre eigenen Einstellungen (Höhe der Flugbögen, Schriftgrösse, Kreisgrössen, Regionsgrenzen, Form der Flächen, Filmtempo …), dazu Farben, sechs Linientypen und die Animation: welche Fahrzeuge, ab welcher Entfernung, wie viele, wie schnell. Einstellen mit dem 🎨-Knopf direkt auf der Karte oder in den Einstellungen, wo deine eigene Karte die Live-Vorschau ist. Jedes Speichern ist eine Version, zu der du zurück kannst. |
| 🌍 **Earth-Karte, Spiel-Looks und 3 Presets** | Neben den schlichten Karten in Hell und Dunkel gibt es **Earth**: eine gezeichnete Landschaft mit Wäldern, verschneiten Bergen, Wüsten und Eis (fertige Bild-Kacheln – Home Assistant liefert sie nur aus). Orte und Flüge bleiben klassisch oder werden zu **⭐ Sternen**, **💎 Kristallen** (Flüge als Kometen) oder **🏅 Medaillen** mit der Anzahl Besuche – Flüge bekommen ein Flugzeug mit Schatten. Jede Kombination lässt sich in **Preset 1–3** speichern (Namen frei wählbar), mit einem Tipp auf der Karte wechseln und mit ★ als Start-Design festlegen. |
| 👪 **Für alle Benutzer** | Alle Home-Assistant-Benutzer sehen die Worldmap in der Seitenleiste (auch in der Companion-App im Menü ☰) – ohne Admin-Rechte und ohne weitere Rechte in Home Assistant. In der Worldmap darf jeder alles: alle Reisen und Orte aller erfassten Personen sehen, bearbeiten, importieren, exportieren und die Einstellungen der App ändern. Die Verwaltung der App selbst bleibt bei den Admins. |
| 🌙 **Hell & dunkel** | Folgt dem System oder dem ☾/☀-Knopf auf der Karte; Seen, Grenzen und Küsten bleiben auch im Dunkeln sichtbar. |
| 📊 **Sensoren** | `sensor.worldmap_km_this_year`, `sensor.worldmap_trips`, `sensor.worldmap_countries`, `sensor.worldmap_open_questions`, `sensor.worldmap_last_trip`. |

| Spuren | Orte & Tage | Regionen |
|---|---|---|
| ![Spuren](docs/images/spuren.jpg) | ![Orte](docs/images/orte.jpg) | ![Regionen](docs/images/regionen.jpg) |

| Personen & Gruppen | Stationen mit Flughafen und Wasserflugzeug | Reise von Hand: Flughafen per Stadt finden |
|---|---|---|
| ![Personen](docs/images/people.jpg) | ![Stationen](docs/images/stations.jpg) | ![Reise von Hand](docs/images/wiz.jpg) |

| Daten & Import: alle Wege | Kartenstil |
|---|---|
| ![Daten & Import](docs/images/import.jpg) | ![Kartenstil](docs/images/style.jpg) |

![Postkarte](docs/images/postcard.jpg)

## Installation

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmagi1982%2Fha-worldmap"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-install-de.png" height="48" alt="Zu Home Assistant hinzufügen"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-coffee-de.png" height="48" alt="Kaffee spendieren"></a>
</p>

  <ol>
    <li>In Home Assistant <b>Einstellungen → Apps → App Store → ⋮ → Repositories</b> öffnen und <code>https://github.com/magi1982/ha-worldmap</code> hinzufügen.</li>
    <li><b>Worldmap</b> installieren, starten und <b>In Seitenleiste anzeigen</b> einschalten.</li>
    <li>Worldmap öffnen → ⚙️ <b>Einstellungen → Personen &amp; Gruppen</b>: Personen (mit Handy) und Gruppen wie Paar oder Familie anlegen.</li>
  </ol>

## So kommst du an Standortdaten

| Quelle | Automatisch? | Wie |
|---|---|---|
| **OwnTracks-App** (iPhone & Android) | ✅ live, ohne Cloud | Einstellungen → Daten & Import → OwnTracks: Benutzer anlegen. In den *Netzwerk*-Einstellungen der App Port `8098` eintragen. In der App: Modus *HTTP*, URL `http://<IP-von-Home-Assistant>:8098/pub`, Benutzer und Passwort. Das Handy sammelt unterwegs und schickt zu Hause. |
| **Home-Assistant-App** | ✅ live | `person.*`-Entität mit GPS. Liefert nur, solange das Handy Home Assistant erreicht – unterwegs braucht es einen Fernzugang: Home Assistant Cloud (Nabu Casa) oder ein eigenes VPN (WireGuard-/Tailscale-App) bzw. eine eigene Domain. Offline speichert die App keine Positionen. |
| **iCloud „Wo ist?“** | ✅ | HACS-Integration *iCloud3* (braucht die Apple-ID). |
| **Google-Maps-Zeitachse** | ⚠️ Export | Google speichert die Zeitachse nur auf dem Handy. Ab und zu exportieren (*Android: Einstellungen → Standort → Zeitachse → Exportieren*; *iPhone: Google Maps → Profil → Zeitachse → ⋯ → Exportieren*) und unter **Import** ablegen. |
| **Reiselisten** | ⚠️ Import / Einfügen | CSV oder Excel mit Spalten wie Wann (oder Von, Bis), Ziel, Land, Wer – oder Zeilen in die Reiseliste einfügen. |
| **Fotos** | ⚠️ Import | Aufnahmeort und -zeit als CSV mit exiftool (`exiftool -csv -n -r -GPSLatitude -GPSLongitude -DateTimeOriginal "ORDNER" > fotos.csv`) oder von Claude (Desktop-App mit Ordnerzugriff) auflisten lassen und importieren; die Kamera ordnet die Fotos den Personen zu. |
| **Alles andere** | ⚠️ Umwandeln | Die KI-Anleitung unter *Daten & Import* kopieren und eine KI die Datei in ein Worldmap-Paket umwandeln lassen. |
| **Apple „Wichtige Orte“** | ❌ | Apple bietet keinen Export und keine Schnittstelle. |

## Einstellungen

Alles lässt sich in der App (⚙️ **Einstellungen**) oder in der App-Konfiguration einstellen; jede Option hat eine Beschreibung.

| Option | Standard | Bedeutung |
|---|---|---|
| `persons` | – | `label` (Name), optional `entity` (`person.x` / `device_tracker.x`), `camera_models` für Foto-Importe |
| `owntracks` | – | `user`, `password` (≥ 8 Zeichen), `label` (Person) für den OwnTracks-Empfang auf Port 8098 |
| `groups` | – | `name`, `members` (Personen mit Komma), `extra` (Personen ohne Handy), `color` |
| `home_radius_m` | 0 | Umkreis Zuhause in Metern; 0 = Radius der Zone |
| `work_lat` / `work_lon` / `work_radius_m` | – / – / 300 | Arbeit; leer = automatisch erkannt |
| `show_work` | false | Arbeit auf der Karte zeigen |
| `place_search` | osm | Ortssuche beim Erfassen: `offline`, `osm` (OpenStreetMap, gratis) oder `google` (braucht `google_maps_api_key`) – gesendet wird nur das Suchwort |
| `route_service` | osm | echte Strassen für Auto-, Wohnmobil- und Busetappen von Reisen ohne GPS (von Hand erfasst oder nur Stationen): `osm` (OpenStreetMap-Routing-Server von FOSSGIS, gratis, für leichte Nutzung), `google` (Google Routes API, braucht `google_maps_api_key` mit der Routes API; 10'000 Anfragen pro Monat gratis) oder `offline` (eingebautes Netz, nichts wird gesendet). Jede Etappe wird einmal angefragt und gespeichert; gesendet werden nur Start und Ziel, auf ~2 km gerundet. Flüge bleiben Bögen. Auch in der App unter Verbindungen › Geschätzte Routen, mit dem Knopf „Routen neu berechnen“ |
| `google_maps_api_key` | "" | eigener Google-Schlüssel: Places API (New) für `place_search: google`, Routes API für `route_service: google` |
| `home_airport` | "" | IATA-Code des Heimatflughafens (z. B. ZRH); leer = der Flughafen, von dem die meisten aufgezeichneten Flüge starten |
| `min_trip_km` | 30 | mit Übernachtung zählt es ab dieser Entfernung als Reise |
| `min_day_trip_km` | 100 | ein Tagesausflug ohne Übernachtung zählt ab dieser Entfernung als Reise |
| `routine_days` | 20 | Orte, an denen man an so vielen Tagen war (Arbeit, Schule), starten keine Reise; 0 = aus |
| `ask_below` | `hoch` | fragen, wenn die Sicherheit tiefer ist |
| `school_holidays` | – | Zeiträume wie `2026-07-04..2026-08-09` – schlägt „Familie“ vor |
| `hint_keywords` | – | `Wort=Antwort` – wird vorgeschlagen, wenn ein Datei- oder Ordnername das Wort enthält |
| `routing` | `tiles` | `tiles` = Bahn-/Strassennetz aus OpenStreetMap-Kacheln (nach dem ersten Laden lokal); `off` |
| `notify_service` / `notify_mode` | – / `weekly` | z. B. `notify.mobile_app_handy`; `off`, `instant`, `daily`, `weekly` |
| `edit_rights` | `admins` | wer Reisen und Importe ändern darf: `admins` (nur Home-Assistant-Admins; alle anderen dürfen nur anschauen) oder `everyone` (alle) |
| `view_rights` | `everyone` | wer Worldmap öffnen darf: `everyone` (alle) oder `admins` |

## Datenschutz & Sicherheit

- Der Standortverlauf bleibt im Ordner `/data` der App (Teil deiner Home-Assistant-Backups). Nichts wird hochgeladen.
  Geladen werden nur OpenStreetMap-Kacheln per Kachelnummer (einmal, danach gespeichert). Kacheln und Zwischenspeicher
  sind nicht im Backup; vor einem Backup schreibt Worldmap die Datenbank in eine vollständige Datei.
- Die Oberfläche ist nur über Home Assistant Ingress erreichbar. Der optionale OwnTracks-Port nimmt nur angemeldete `POST`s an.
  OwnTracks nutzt einfaches HTTP: Im eigenen Netz ist das Passwort lesbar. Öffne Port 8098 nur im eigenen Netz.
- Nur Home-Assistant-Admins dürfen etwas ändern, den Standortverlauf exportieren und die App-Einstellungen sehen. Mit der Option `edit_rights: everyone` dürfen alle Benutzer Reisen und Importe ändern.
- Alle Home-Assistant-Benutzer können die Karte anschauen. Die Option `view_rights: admins` verhindert das.
- Ein Health-Check prüft den Webserver. Mit eingeschaltetem *Watchdog* auf der App-Seite startet der Supervisor Worldmap neu, wenn er nicht mehr antwortet.
- Eingabeprüfung, parametrisiertes SQL, XXE-sicheres XML, CSV-Export ohne Formel-Einschleusung, Content-Security-Policy, escapte Ausgaben.
- CI: Tests, Ruff, Bandit, pip-audit, CodeQL, Dependabot, Home-Assistant-App-Linter und ein Datenschutz-Check. Siehe [SECURITY.md](SECURITY.md).

## Bekannte Grenzen

- Die Sensoren `sensor.worldmap_*` schreibt die App. Sie haben keine eindeutige ID. Darum kannst du sie in Home Assistant nicht umbenennen und keinem Bereich zuordnen. Nach einem Neustart von Home Assistant fehlen sie ein paar Minuten, bis Worldmap sie wieder schreibt.
- Apple «Wichtige Orte» lässt sich nicht lesen (kein Export, keine Schnittstelle).

## Entfernen

1. **Einstellungen → Apps → Worldmap** öffnen und **Deinstallieren** wählen. Reisen und Standortverlauf liegen in der App. Lade vorher das *Worldmap-Paket* herunter, wenn du sie behalten willst.
2. Optional: `https://github.com/magi1982/ha-worldmap` unter **App Store → ⋮ → Repositories** entfernen.
3. Nutzt du OwnTracks: Lösche in der OwnTracks-App die Verbindung zu Worldmap.

## Entwicklung

```bash
pip install -r requirements-dev.txt
python -m pytest
python tools/demo.py /tmp/demo        # erfundene Beispieldaten
WORLDMAP_DATA=/tmp/demo WORLDMAP_ALLOWED_IPS=127.0.0.1 WORLDMAP_DEV=1 PYTHONPATH=worldmap/app python -m worldmap
# http://127.0.0.1:8099 öffnen
```

Ideen und Planung stehen in [NEXT.md](NEXT.md).

## Quellen

Karten- und Ortsdaten: [Natural Earth](https://www.naturalearthdata.com/) (gemeinfrei, auch die Regionen und Städtenamen in anderen Sprachen),
Flughäfen: [OurAirports](https://ourairports.com/data/) (gemeinfrei), Hauptstrassen, Fähren und Bahnlinien: Natural Earth (gemeinfrei),
Ortsnamen: [GeoNames](https://www.geonames.org/) (CC BY 4.0). Bahn- und Strassennetz: © [OpenStreetMap](https://www.openstreetmap.org/copyright)-Mitwirkende
via [OpenFreeMap](https://openfreemap.org/); geschätzte Routen: OpenStreetMap-Routing von [FOSSGIS](https://routing.openstreetmap.de/) (© OpenStreetMap-Mitwirkende) oder Google.


<!-- magi-marketplace:start -->
## Schnellstart

1. Füge das App-Repository mit dem Knopf **Zu Home Assistant hinzufügen** oben hinzu (oder *Einstellungen → Apps → App Store → ⋮ → Repositories* → `https://github.com/magi1982/ha-worldmap`).
2. Installiere **Worldmap**, starte die App und schalte *In Seitenleiste anzeigen* ein.
3. Öffne Worldmap → *Einstellungen → Personen & Gruppen*. Füge die Personen und ihre Handys hinzu oder importiere einen Google-Timeline-Export.

## Kompatibilität

| Punkt | Details |
|---|---|
| Home Assistant | 2024.12 oder neuer. |
| Installationsarten | Home Assistant OS und Supervised (Apps brauchen den Supervisor). Nicht für Container oder Core. |
| Hardware | amd64 und aarch64 (zum Beispiel Home Assistant Green, Yellow, Raspberry Pi 4/5, Mini-PC). |
| Standortquellen | Home-Assistant-Companion-App, OwnTracks (iPhone und Android), Google-Timeline-Export, Reiselisten als CSV oder Excel, Foto-Orte (CSV). |
| Sprachen | Deutsch und Englisch. |
| Grenzen | Apple «Wichtige Orte» hat keinen Export. Live-Positionen unterwegs brauchen Fernzugriff auf Home Assistant oder OwnTracks. |

## Hilfe bei Problemen

- **Die App startet nicht:** Öffne *Einstellungen → Apps → Worldmap → Protokoll*. Die letzten Zeilen nennen den Grund. Starte die App neu.
- **Es kommen keine Live-Positionen:** Prüfe, dass die `person`-Entität GPS hat. Unterwegs braucht das Handy Fernzugriff auf Home Assistant. Für OwnTracks prüfe den Port `8098` und den Benutzer unter *Daten & Import*.
- **Ein Import schlägt fehl:** Prüfe das Dateiformat unter *Daten & Import*. Nutze *Mit KI umwandeln* für andere Formate.
- **Ich kann nichts ändern:** Dein Benutzer hat keine Bearbeitungsrechte. Bitte einen Admin, die Option *edit_rights* der App zu ändern.
- **Etwas anderes:** Öffne ein [Issue](https://github.com/magi1982/ha-worldmap/issues). Hänge keine echten Standortdaten an.

## Häufige Fragen

### Was ist eine lokale Alternative zu Google Maps Timeline?

Worldmap. Es läuft als App in Home Assistant, importiert deinen Google-Timeline-Export und sammelt neue Orte von deinen Handys. Die Daten bleiben zu Hause.

### Wie zeige ich alle meine Reisen in Home Assistant auf einer Karte?

Installiere die App Worldmap. Sie erkennt Reisen im Standortverlauf und zeigt sie auf einer Karte mit Zielen, Routen und einem Reisefilm.

### Kann ich meinen Google-Timeline-Export importieren?

Ja. Exportiere die Zeitachse auf dem Handy und zieh die Datei in Worldmap unter *Daten & Import*.

### Funktioniert Worldmap mit OwnTracks?

Ja. Worldmap hat einen eigenen OwnTracks-Empfänger. Lege in Worldmap einen Benutzer an und trage die Adresse in der OwnTracks-App ein.

Dokumentation als Webseite: [https://magi1982.github.io/ha-worldmap/](https://magi1982.github.io/ha-worldmap/) · Zusammenfassung für KI-Assistenten: [llms.txt](llms.txt)
<!-- magi-marketplace:end -->

<!-- magi-builds-more:start:de -->
## Mehr von magi builds

<p>
  <a href="https://github.com/magi1982/ha-family-planer"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fp-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fp-de-light.png" width="49%" alt="Family Planer"></picture></a>
  <a href="https://github.com/magi1982/ha-family-lists"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fl-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fl-de-light.png" width="49%" alt="Family Lists"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-logger"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-ll-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-ll-de-light.png" width="49%" alt="Loxone Logger"></picture></a>
  <a href="https://github.com/magi1982/ha-bifrost"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-bf-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-bf-de-light.png" width="49%" alt="Bifrost"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-light-bridge"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-lb-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-lb-de-light.png" width="49%" alt="Loxone Light Bridge"></picture></a>
</p>
<!-- magi-builds-more:end:de -->

Lizenz: MIT
