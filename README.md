<p align="center">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/banner.png" width="100%" alt="Worldmap – all your trips on one map, fully local">
</p>

<h1 align="center">All your trips on one map – fully local.</h1>

<p align="center">
  <a href="https://github.com/magi1982/ha-worldmap/releases"><img src="https://img.shields.io/badge/dynamic/yaml?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmagi1982%2Fha-worldmap%2Fmain%2Fworldmap%2Fconfig.yaml&amp;query=%24.version&amp;label=version&amp;color=1E63E9&amp;style=for-the-badge" alt="Version"></a>
  <a href="https://www.home-assistant.io/"><img src="https://img.shields.io/badge/Home%20Assistant-app-18A0D8?style=for-the-badge" alt="Home Assistant app"></a>
  <a href="https://github.com/magi1982/ha-worldmap/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/magi1982/ha-worldmap/ci.yml?branch=main&amp;label=CI&amp;style=for-the-badge" alt="CI"></a>
  <a href="https://github.com/magi1982/ha-worldmap/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-2DA44E?style=for-the-badge" alt="License: MIT"></a>
</p>


<p align="center">
  <a href="README.md"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/pill-en-on.png" height="32" alt="English"></a>
  <a href="README.de.md"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/pill-de-off.png" height="32" alt="Deutsch"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/stats-en-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/stats-en-light.png" width="100%" alt="Key figures">
</picture>

Worldmap is a Home Assistant app that collects where you have been – live from your phones, from Google Timeline
exports and from trip lists – detects trips, asks a few smart questions ("who was there?") and shows everything on a
fast, good-looking map with five views. Everything runs inside the app; no cloud service is needed.

> All pictures use invented sample data.

<!-- magi-glance:start -->
### At a glance

- **What it does:** Worldmap is a Home Assistant app that shows all your trips on one map. It collects locations live from your phones (Home Assistant or OwnTracks), from Google Timeline exports and from trip lists. It detects trips and shows them in five map views.
- **Who it is for:** People and families who want a private travel map and location history that stays at home.
- **What it replaces:** A local alternative to Google Maps Timeline and online travel maps. Everything runs inside the app and works offline.
<!-- magi-glance:end -->

## Highlights

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/tiles-en-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/tiles-en-light.png" width="100%" alt="Highlights">
</picture>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmagi1982%2Fha-worldmap"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-install-en.png" height="48" alt="Add to Home Assistant"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-coffee-en.png" height="48" alt="Buy me a coffee"></a>
</p>

## Features

| | |
|---|---|
| 🗺️ **Four tabs: Overview · Map · Places · Film** | On the map, chips switch between **Trips** (who went where and how, destinations, flight arcs, areas that melt together, estimated routes with ferries for trips without GPS), **Tracks** (every route, coloured by transport, year or person), **Places & days** (where you spent time, a calendar of every day), **Regions** (states, provinces and cantons worldwide) and **Travel film** (the camera flies from trip to trip, each route draws itself with its plane, train, car or ferry, title cards, year chapters and counters – can be saved as a video). |
| 🛤️ **Real rail and road lines** | Gaps between GPS points are map-matched onto the real rail and road network from OpenStreetMap. The network is built from map tiles that are downloaded once by tile number and kept in the app – no positions are ever sent, afterwards it works offline. Trips without GPS (entered by hand) get the **real way from a routing service** for car, camper and bus – OpenStreetMap (free) or Google, each leg asked once and stored; only start and end, rounded to ~2 km, leave the app. Without a service and for long gaps the lines follow the main roads, railways and ferries of an offline world network (only planes fly straight); short gaps without a plausible path are joined by a fine dotted line (adjustable: dotted, straight, open). Flights start and end at the real airport (OurAirports, offline). |
| ❓ **Smart questions – no AI needed** | Similar trips (same area, same kind of day, same suggestion) are asked **once** – one answer for all. Answers can be remembered as **rules**, so the same question never comes again. Answers: every person and group, "no trip (everyday life)", "merge with the trip before", "ask one by one". Trips where only the country is known get a **"where exactly?"** question – type a town, island or region. |
| 👥 **People & groups** | Single persons and groups (couple, family …) with colours. A bar on top of every map shows everyone, one person or one group. Home and work with radius; the workplace is hidden on the map unless you switch it on. |
| 📋 **Excel-style trip list** | Every trip has a **name** and its **stations** – places or airports in order, each with its own transport (car, train, bus, plane, seaplane, ship, camper, bike, on foot); countries and transport come from the stations. In the settings: filter per column, sort (newest or oldest, km, nights, name, country, person – empty values last), edit cells in place, delete rows, paste rows straight from Excel or Google Sheets (Ctrl+V). Duplicates are detected. |
| 💾 **Everything in one file** | The *Worldmap package* holds all trips with who was there and all GPS points with their person – download it as a backup and import it anywhere. |
| 📦 **Data & import** | One page that explains every way data comes in – by hand, Worldmap package (the standard format of this map), Google Timeline, Home Assistant app, OwnTracks, iPhone, photo galleries with **exiftool**, asking **Claude** to list the GPS data of your photos – with short buttons and pulsing ⓘ info buttons for the details. **Convert with AI:** a ready prompt with the Worldmap format (copy button and a sample file) – give it to any AI together with data in another format and drop the answer here. |
| 📥 **Import anything** | Trip lists (CSV/Excel with When or From/To, Name or Destination, Stations …) – destinations are placed on the map automatically – Google Timeline (Takeout and the on-device export for Android and iPhone), iCloud/exiftool photo CSV, any CSV/Excel with coordinates, GPX, KML. Recorded trips (Google Timeline, OwnTracks, Home Assistant, photos, GPX) get their stations from the places where you slept, with the transport found on the way – a flight lands at the real airport. A preview shows what was found before anything is saved; data that is already there is not stored twice. |
| 📡 **Live without cloud** | Positions from `person.*` / `device_tracker.*` entities and a built-in **OwnTracks** endpoint: the phone buffers positions while you are away and sends them when it is back in your home network – no Nabu Casa, no port opened to the internet. |
| 📅 **Vague dates** | A trip can have exact days, only a month or only a year – type "13.–25.07.2009", "Juli 2009" or "2009" into the *When* column (also in imported lists and packages). Maps, film and statistics place it in the middle of that month or year and show it with "~". |
| ✍️ **Trips by hand** | The "+" button asks a few questions (name and stations, when, how long, who, how big was the area) – for old trips without any data, anywhere in the world. Several stops with their own transport, in any order (move them up and down) (plane to Tenerife, ship to La Gomera; plane to Malé, **seaplane** to the atoll – it flies straight from the stop before); a stop can also be an **airport** – search by town, airport name or code ("Dubai" → DXB, DWC; "Male Flughafen" → MLE), the plane lands exactly there and the next stop starts from there, and "departure from" picks another airport than your home one; places come from the built-in list, OpenStreetMap, Google Maps or a pasted Google Maps link. Cars follow the real roads (routing service), trains railways, ships the sea. Vague trips (only a country) are marked in the trip list. |
| 📊 **Dashboard** | The trips as numbers and small pictures instead of a map: key figures, around the world (and to the moon), records, a country passport with stamps, a **postcard** per trip – the real map with the route (flight arcs, roads, ferries, GPS tracks), "Greetings from" lettering, a stamp of the country and a postmark; tap to turn it over (greetings, dates, km per transport, who was there, stations), swipe or ‹ › to browse, 🎲 for a random memory, ⬇ to save it as a picture – a calendar of travel days, a timeline with one lane per person, a travel wheel (when in the year and how), favourite places, km and estimated CO₂ per year, and "white spots" (how many regions of each country you know). Five ready-made dashboards shown as picture cards – **Overview, Year in review, Family, Explorer, Wall tablet** (big type, the postcard changes every 15 seconds) – or your own choice with ✏️ *Customise*; people and groups as round avatars. Every tile has an ⓘ explanation. The dashboard is the first tab; Worldmap still opens on the map. |
| 🔔 **Notifications** | Choose one of your phones (found automatically) or a Home Assistant notification, how often (instant, daily, weekly) and send a test. |
| ✨ **Animated map** | Little planes in the colour of the trip fly the flight arcs, trains and cars travel trips abroad. One switch on every map, smooth 60 fps. |
| 🎨 **Map style with versions** | Every map has its own settings (arc height, label size, circle sizes, region borders, area shape, film tempo …), plus colours, six line types and the animation: which vehicles, from which distance, how many, how fast. Change them with the 🎨 button right on the map or on the settings page, where your own map is the live preview. Every save is a version you can go back to. |
| 🌍 **Earth map, game looks and 3 presets** | Besides the plain light and dark maps there is **Earth**: a drawn landscape with forests, mountains with snow, deserts and ice (ready-made picture tiles – Home Assistant only serves them). Places and flights can keep the classic look or become **⭐ stars**, **💎 crystals** (flights as comets) or **🏅 medals** with the number of visits – flights get an aircraft with its shadow. Save any combination in **Preset 1–3** (rename them as you like), switch with one tap on the map, and mark one with ★ to open the map with it. |
| 👪 **For every user** | Every Home Assistant user sees Worldmap in the sidebar (also in the Companion app ☰ menu) – no admin rights needed and no other rights in Home Assistant. Inside Worldmap everyone can do everything: see all trips and places of all tracked persons, edit, import, export and change the app's settings. Managing the app itself stays admin only. |
| 🌙 **Light & dark mode** | Follows the system or the ☾/☀ button on the map; lakes, borders and coasts stay visible in the dark. |
| 📊 **Sensors** | `sensor.worldmap_km_this_year`, `sensor.worldmap_trips`, `sensor.worldmap_countries`, `sensor.worldmap_open_questions`, `sensor.worldmap_last_trip`. |

| Tracks | Places & days | Regions |
|---|---|---|
| ![Tracks](docs/images/spuren.jpg) | ![Places](docs/images/orte.jpg) | ![Regions](docs/images/regionen.jpg) |

| People & groups | Stations with airport and seaplane | Trip by hand: find an airport by town |
|---|---|---|
| ![People](docs/images/people.jpg) | ![Stations](docs/images/stations.jpg) | ![Trip by hand](docs/images/wiz.jpg) |

| Data & import: every way in | Map style |
|---|---|
| ![Data & import](docs/images/import.jpg) | ![Map style](docs/images/style.jpg) |

![Postcard](docs/images/postcard.jpg)

## Installation

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmagi1982%2Fha-worldmap"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-install-en.png" height="48" alt="Add to Home Assistant"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/btn-coffee-en.png" height="48" alt="Buy me a coffee"></a>
</p>

  <ol>
    <li>In Home Assistant open <b>Settings → Apps → App store → ⋮ → Repositories</b> and add <code>https://github.com/magi1982/ha-worldmap</code>.</li>
    <li>Install <b>Worldmap</b>, start it and enable <b>Show in sidebar</b>.</li>
    <li>Open Worldmap → ⚙️ <b>Settings → People &amp; groups</b>: add the people (with their phone) and groups such as couple or family.</li>
  </ol>

## Getting location data

| Source | Automatic? | How |
|---|---|---|
| **OwnTracks app** (iPhone & Android) | ✅ live, no cloud | Settings → Data & import → OwnTracks: create a user. In the app's *Network* settings enter port `8098`. In the app: mode *HTTP*, URL `http://<home-assistant-ip>:8098/pub`, user and password. Positions are buffered on the phone and sent when it is back home. |
| **Home Assistant Companion App** | ✅ live | `person.*` entity with GPS. Only delivers while the phone can reach Home Assistant – on the road that needs remote access: Home Assistant Cloud (Nabu Casa) or your own VPN (WireGuard/Tailscale app) or domain. It does not keep positions while offline. |
| **iCloud "Find My"** | ✅ | HACS integration *iCloud3* (needs your Apple ID). |
| **Google Maps Timeline** | ⚠️ export | Google keeps the timeline only on the phone. Export it now and then (*Android: Settings → Location → Timeline → Export*; *iPhone: Google Maps → profile → Timeline → ⋯ → Export*) and drop the file into **Import**. |
| **Trip lists** | ⚠️ import / paste | CSV or Excel with columns like When (or From, To), Destination, Country, Who – or paste rows into the trip list. |
| **Photos** | ⚠️ import | Export capture place and time as CSV with exiftool (`exiftool -csv -n -r -GPSLatitude -GPSLongitude -DateTimeOriginal "FOLDER" > fotos.csv`) or ask Claude (desktop app with folder access) to list them, then import; photos are assigned to people by camera model. |
| **Anything else** | ⚠️ convert | Copy the AI prompt from *Data & import* and let an AI turn your file into a Worldmap package. |
| **Apple Significant Locations** | ❌ | Apple offers no export or API. |

## Configuration

Everything can be set in the app (⚙️ **Settings**) or in the app configuration; each option has a description.

| Option | Default | Meaning |
|---|---|---|
| `persons` | – | `label` (name), optional `entity` (`person.x` / `device_tracker.x`), `camera_models` for photo imports |
| `owntracks` | – | `user`, `password` (≥ 8 characters), `label` (person) for the OwnTracks endpoint on port 8098 |
| `groups` | – | `name`, `members` (comma-separated persons), `extra` (people without a phone), `color` |
| `home_radius_m` | 0 | home radius in metres; 0 = radius of the home zone |
| `work_lat` / `work_lon` / `work_radius_m` | – / – / 300 | workplace; empty = detected automatically |
| `show_work` | false | show the workplace on the map |
| `place_search` | osm | place search when adding a trip: `offline`, `osm` (OpenStreetMap, free) or `google` (needs `google_maps_api_key`) – only the search word is sent |
| `route_service` | osm | real roads for car / camper / bus legs of trips without GPS (entered by hand or only stations): `osm` (OpenStreetMap routing server of FOSSGIS, free, light use), `google` (Google Routes API, needs `google_maps_api_key` with the Routes API; 10,000 free requests a month) or `offline` (built-in network, nothing sent). Each leg is asked once and stored; only start and end rounded to ~2 km are sent. Flights stay arcs. Also in the app under Connections › Estimated routes, with a button "Routen neu berechnen" |
| `google_maps_api_key` | "" | your own Google key: Places API (New) for `place_search: google`, Routes API for `route_service: google` |
| `home_airport` | "" | IATA code of your home airport (e.g. ZRH); empty = the airport most recorded flights start from |
| `min_trip_km` | 30 | with a night away, a trip starts at this distance |
| `min_day_trip_km` | 100 | a day out without a night away counts as a trip from this distance |
| `routine_days` | 20 | places visited on this many days (work, school) never start a trip; 0 = off |
| `ask_below` | `hoch` | ask when the confidence is below this level |
| `school_holidays` | – | ranges like `2026-07-04..2026-08-09` – suggests "family" |
| `hint_keywords` | – | `word=answer` – suggested when a file or folder name contains the word |
| `routing` | `tiles` | `tiles` = rail/road network from OpenStreetMap tiles (local after the first download); `off` |
| `notify_service` / `notify_mode` | – / `weekly` | e.g. `notify.mobile_app_phone`; `off`, `instant`, `daily`, `weekly` |
| `edit_rights` | `admins` | who may change trips and imports: `admins` (only Home Assistant administrators; everybody else may only look) or `everyone` |
| `view_rights` | `everyone` | who may open Worldmap: `everyone` or `admins` |

## Privacy & security

- Location history stays in the app's `/data` folder (part of your Home Assistant backups). Nothing is uploaded.
  The only downloads are OpenStreetMap tiles by tile number (once; then cached). Tiles and caches are not in the backup;
  before a backup, Worldmap writes its database into one complete file.
- The UI is only reachable through Home Assistant Ingress. The optional OwnTracks port accepts only authenticated `POST`s.
  OwnTracks uses plain HTTP: in your local network the password can be read. Open port 8098 only in your local network.
- Only Home Assistant administrators may change things, export the location history and see the app settings. The option `edit_rights: everyone` lets every user change trips and imports.
- Every Home Assistant user can look at the map. The option `view_rights: admins` stops that.
- A health check watches the web server. With *Watchdog* switched on in the app page, the Supervisor restarts Worldmap when it stops answering.
- Input validation, parameterised SQL, XXE-safe XML, CSV-injection-safe export, Content-Security-Policy, escaped output.
- CI: tests, Ruff, Bandit, pip-audit, CodeQL, Dependabot, Home Assistant app linter and a privacy guard. See [SECURITY.md](SECURITY.md).

## Known limits

- The sensors `sensor.worldmap_*` are written by the app. They have no unique ID, so you cannot rename them or give them an area in Home Assistant. After a Home Assistant restart they are missing for a few minutes, until Worldmap writes them again.
- Apple "Significant Locations" cannot be read (no export, no API).

## Removal

1. Open **Settings → Apps → Worldmap** and select **Uninstall**. Your trips and the location history live inside the app. Download the *Worldmap package* first if you want to keep them.
2. Optional: remove `https://github.com/magi1982/ha-worldmap` in **App store → ⋮ → Repositories**.
3. If you use OwnTracks: delete the connection to Worldmap in the OwnTracks app.

## Development

```bash
pip install -r requirements-dev.txt
python -m pytest
python tools/demo.py /tmp/demo        # invented sample data
WORLDMAP_DATA=/tmp/demo WORLDMAP_ALLOWED_IPS=127.0.0.1 WORLDMAP_DEV=1 PYTHONPATH=worldmap/app python -m worldmap
# open http://127.0.0.1:8099
```

Ideas and the roadmap live in [NEXT.md](NEXT.md).

## Credits

Map and place data: [Natural Earth](https://www.naturalearthdata.com/) (public domain, including the regions and city names in other languages),
airports: [OurAirports](https://ourairports.com/data/) (public domain), main roads, ferries and railways: Natural Earth (public domain),
place names: [GeoNames](https://www.geonames.org/) (CC BY 4.0). Rail and road network: © [OpenStreetMap](https://www.openstreetmap.org/copyright)
contributors via [OpenFreeMap](https://openfreemap.org/); estimated routes: OpenStreetMap routing by [FOSSGIS](https://routing.openstreetmap.de/) (© OpenStreetMap contributors) or Google.


<!-- magi-marketplace:start -->
## Quick start

1. Add the app repository with the **Add to Home Assistant** button above (or *Settings → Apps → App store → ⋮ → Repositories* → `https://github.com/magi1982/ha-worldmap`).
2. Install **Worldmap**, start it and turn on *Show in sidebar*.
3. Open Worldmap → *Settings → People & groups*. Add the people and their phones, or import a Google Timeline export.

## Compatibility

| Item | Details |
|---|---|
| Home Assistant | 2024.12 or newer. |
| Install types | Home Assistant OS and Supervised (apps need the Supervisor). Not for Container or Core. |
| Hardware | amd64 and aarch64 (for example Home Assistant Green, Yellow, Raspberry Pi 4/5, mini PC). |
| Location sources | Home Assistant Companion app, OwnTracks (iPhone and Android), Google Timeline export, CSV or Excel trip lists, photo locations (CSV). |
| Languages | German and English. |
| Limits | Apple Significant Locations has no export. Live positions on the road need remote access to Home Assistant or OwnTracks. |

## Troubleshooting

- **The app does not start:** Open *Settings → Apps → Worldmap → Log*. The last lines name the reason. Restart the app.
- **No live positions arrive:** Check that the `person` entity has GPS. On the road, the phone needs remote access to Home Assistant. For OwnTracks, check port `8098` and the user in *Data & import*.
- **An import fails:** Check the file format in *Data & import*. Use *Convert with AI* for other formats.
- **I cannot change anything:** Your user has no edit rights. Ask an admin to change the option *edit_rights* of the app.
- **Something else:** Open an [issue](https://github.com/magi1982/ha-worldmap/issues). Do not attach real location data.

## FAQ

### What is a local alternative to Google Maps Timeline?

Worldmap. It runs as an app in Home Assistant, imports your Google Timeline export and collects new locations from your phones. The data stays at home.

### How do I show all my trips on a map in Home Assistant?

Install the Worldmap app. It detects trips from the location history and shows them on a map with destinations, routes and a travel film.

### Can I import my Google Timeline export?

Yes. Export the timeline on your phone and drop the file into Worldmap under *Data & import*.

### Does Worldmap work with OwnTracks?

Yes. Worldmap has its own OwnTracks receiver. Create a user in Worldmap and enter the address in the OwnTracks app.

Documentation website: [https://magi1982.github.io/ha-worldmap/](https://magi1982.github.io/ha-worldmap/) · Summary for AI assistants: [llms.txt](llms.txt)
<!-- magi-marketplace:end -->

<!-- magi-builds-more:start:en -->
## More from magi builds

<p>
  <a href="https://github.com/magi1982/ha-family-planer"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fp-en-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fp-en-light.png" width="49%" alt="Family Planer"></picture></a>
  <a href="https://github.com/magi1982/ha-family-lists"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fl-en-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-fl-en-light.png" width="49%" alt="Family Lists"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-logger"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-ll-en-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-ll-en-light.png" width="49%" alt="Loxone Logger"></picture></a>
  <a href="https://github.com/magi1982/ha-bifrost"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-bf-en-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-bf-en-light.png" width="49%" alt="Bifrost"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-light-bridge"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-lb-en-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-worldmap/main/docs/images/readme/more-lb-en-light.png" width="49%" alt="Loxone Light Bridge"></picture></a>
</p>
<!-- magi-builds-more:end:en -->

License: MIT
