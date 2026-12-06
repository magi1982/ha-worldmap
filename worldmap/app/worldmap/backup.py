"""0.18: run before a Home Assistant backup (``backup_pre`` in config.yaml).

The database runs in WAL mode. A checkpoint writes the WAL into the main file, so the backup holds a complete
database even while the app keeps running. A busy database is not an error: the backup still works, the WAL
file is in it too.
"""

from __future__ import annotations

import os
import sqlite3
import sys


def checkpoint(path: str) -> tuple[int, int, int] | None:
    if not os.path.exists(path):
        return None
    con = sqlite3.connect(path, timeout=10)
    try:
        row = con.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
        return (int(row[0]), int(row[1]), int(row[2])) if row else None
    finally:
        con.close()


def main() -> int:
    path = os.path.join(os.environ.get("WORLDMAP_DATA", "/data"), "worldmap.db")
    try:
        res = checkpoint(path)
    except sqlite3.Error as exc:
        print(f"Worldmap: database checkpoint before the backup failed: {exc}", file=sys.stderr)
        return 0  # never block the backup
    print(f"Worldmap: database ready for the backup ({'busy' if res and res[0] else 'ok'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
