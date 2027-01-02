# Worldmap – working notes for Claude

Home Assistant app (add-on, `worldmap/`): your trips on a map – from Home Assistant, OwnTracks and Google exports. Works offline. Python app with static JS.

## Working rules (from the maintainer)
- Answer in **German** (Swiss spelling: "ss"). Changelog in English; README in English **and** German; app docs in `worldmap/DOCS.md`.
- Ideas go to `NEXT.md` first; write code only after the maintainer says "mach es".
- UI texts in English **and** German. New logic needs tests.
- **Privacy:** this repo is public and the app handles location data. Never commit real data (the `.gitignore` blocks databases, exports, `Records.json`). Use `tools/demo.py` data only. Private context belongs in `CLAUDE.local.md` (git-ignored).
- Ask before every push or release.

## Commands
```bash
pip install -r requirements-dev.txt
python -m pytest -q --cov=worldmap/app/worldmap --cov-fail-under=85
ruff check . && ruff format --check .
bandit -q -r worldmap/app -c pyproject.toml
pip-audit -r worldmap/requirements.txt -r requirements-dev.txt
for f in worldmap/app/worldmap/static/*.js; do node --check "$f"; done
python tools/privacy_check.py
# demo (invented data) on port 8781 – never 8765, 8097–8099 are taken by other projects:
python tools/demo.py /tmp/demo && WORLDMAP_DATA=/tmp/demo WORLDMAP_ALLOWED_IPS=127.0.0.1 WORLDMAP_DEV=1 WORLDMAP_PORT=8781 PYTHONPATH=worldmap/app python -m worldmap
```
Check that the port is free before you start the demo, and stop it when you are done.

## Version
`pyproject.toml`, `worldmap/config.yaml` and `worldmap/app/worldmap/__init__.py` – always the same number.
CHANGELOG: `CHANGELOG.md` and `worldmap/CHANGELOG.md` (the app store shows the second one) – keep both the same.

## Agent team (plugin `agenten-team`)
- General rules, UX and security come from the plugin `agenten-team` (repo `magi1982/claude-agents`).
- German answers use Swiss spelling: always "ss", never the Eszett.
- When the maintainer says "**mach es**": run the skill `agenten-team:mach-es` (plan → build on a `claude/…` branch → UX → tester → security → review → reflect → report). Ask before every push.
- If the plugin is not loaded: follow the same steps with built-in subagents and say in the report that the plugin was missing.
- UI work follows the shared design system (skill `agenten-team:design-system`).
