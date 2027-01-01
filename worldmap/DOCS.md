# Worldmap

All your trips on one map. Open **Worldmap** in the sidebar.

1. **Settings › People & groups** – add single persons (with their `person.*` / `device_tracker.*` entity) and groups
   such as couple or family. Set home and work. They appear on top of every map to tap.
   **Connections** – OwnTracks (live without cloud), Google Timeline, Apple; **Notifications** – choose a phone.
2. **Import** – drop Google Timeline exports, CSV/Excel, GPX or KML files. A preview shows what was found.
3. **Questions** – answer "who was there?" for new trips.
4. **+ Trip by hand** – add old trips without any data; they appear as an estimated area on the map.

**Who may change** (option `edit_rights`): `admins` (default) – only Home Assistant administrators may change trips
and imports, everybody else may only look. `everyone` – every user may change them.
**Who may look** (option `view_rights`): `everyone` (default) or `admins` – then only administrators may open Worldmap.
Worldmap shows where people were. Choose `admins` if guests or children have their own Home Assistant user.
Exports and the app settings are always for administrators only.

Privacy: all data stays in this app (`/data`, included in backups; map tiles and caches are left out). The only downloads are OpenStreetMap
map tiles by tile number (for the rail and road network), cached afterwards.

Full documentation (English and German): https://github.com/magi1982/ha-worldmap
