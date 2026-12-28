"""0.18: app quality – rights ("Who may change"), backups, watchdog, builder, versions. Invented data only."""

from __future__ import annotations

import json
import socket
import sqlite3
import struct
import threading
import tomllib
from pathlib import Path

import pytest
import yaml

from worldmap import __version__, access
from worldmap import backup as wbackup
from worldmap.server import serve
from worldmap.settings import from_dict

ROOT = Path(__file__).resolve().parents[1]
ADDON = ROOT / "worldmap"
ADMIN = "a" * 32
CHILD = "b" * 32


# ------------------------------------------------------------------ versions, changelog, config
def test_versions_and_changelog_match():
    cfg = yaml.safe_load((ADDON / "config.yaml").read_text(encoding="utf-8"))
    py = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert cfg["version"] == __version__ == py["project"]["version"] == "0.19.1"
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## 0.19.1 – 2026-12-28" in log
    assert "## 0.19.0 – 2026-12-14" in log
    assert "## 0.18.3 – 2026-12-14" in log and "## 0.18.2 – 2026-12-06" in log and "## 0.18.1 – 2026-12-06" in log and "## 0.18.0 – 2026-12-06" in log
    assert log == (ADDON / "CHANGELOG.md").read_text(encoding="utf-8")  # the app store shows this file


def test_config_watchdog_backup_builder():
    cfg = yaml.safe_load((ADDON / "config.yaml").read_text(encoding="utf-8"))
    assert "watchdog" not in cfg  # obsolete: the Dockerfile has a HEALTHCHECK
    assert {"*/tiles/*", "*/atlas-*.json.gz", "*/est-roads.json.gz"} <= set(cfg["backup_exclude"])
    assert cfg["backup_pre"] == "python3 -m worldmap.backup"
    assert cfg["homeassistant"] and cfg["options"]["edit_rights"] == "everyone"
    assert cfg["schema"]["edit_rights"] == "list(everyone|admins)"
    assert not (ADDON / "build.yaml").exists()
    assert cfg["image"] == "ghcr.io/magi1982/worldmap"  # 0.18.1: pre-built image
    docker = (ADDON / "Dockerfile").read_text(encoding="utf-8")
    assert "ARG BUILD_FROM=ghcr.io/home-assistant/base-python:" in docker
    assert "HEALTHCHECK" in docker and "127.0.0.1:8099" in docker
    assert 'org.opencontainers.image.source="https://github.com/magi1982/ha-worldmap"' in docker
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / "builder.yaml").read_text(encoding="utf-8"))
    assert "build" in wf["jobs"] and "manifest" in wf["jobs"]


@pytest.mark.parametrize("lang", ["en", "de"])
def test_every_option_and_port_is_translated(lang):
    cfg = yaml.safe_load((ADDON / "config.yaml").read_text(encoding="utf-8"))
    tr = yaml.safe_load((ADDON / "translations" / f"{lang}.yaml").read_text(encoding="utf-8"))
    for key in cfg["schema"]:
        assert tr["configuration"][key]["name"] and tr["configuration"][key]["description"], key
    for port in cfg["ports"]:
        assert tr["network"][port], port


# ------------------------------------------------------------------ who may change
def test_settings_edit_rights():
    assert from_dict({}).edit_rights == "everyone"
    assert from_dict({"edit_rights": "admins"}).edit_rights == "admins"
    assert from_dict({"edit_rights": "nobody"}).edit_rights == "everyone"


def test_admin_lookup_and_cache():
    calls = []

    def fetch():
        calls.append(1)
        return [{"id": ADMIN, "group_ids": ["system-admin"]}, {"id": CHILD, "group_ids": ["system-users"]}, "junk"]

    lookup = access.AdminLookup(fetch)
    assert lookup.is_admin(ADMIN) is True and lookup.is_admin(CHILD) is False
    assert len(calls) == 1  # kept for a few minutes
    assert access.may_change("everyone", None, lookup)
    assert access.may_change("admins", ADMIN, lookup)
    assert not access.may_change("admins", CHILD, lookup)
    assert not access.may_change("admins", None, lookup)
    assert not access.may_change("admins", "not-an-id", lookup)


def test_admin_lookup_fails_closed():
    def broken():
        raise OSError("Home Assistant not reachable")

    lookup = access.AdminLookup(broken)
    assert lookup.is_admin(ADMIN) is None
    assert not access.may_change("admins", ADMIN, lookup)
    assert access.may_change("everyone", ADMIN, lookup)


@pytest.fixture
def rights_server(engine, tmp_path, monkeypatch):
    monkeypatch.setenv("WORLDMAP_DATA", str(tmp_path))
    # Home Assistant knows one administrator (invented user ids)
    monkeypatch.setattr("worldmap.server.ha_users", lambda: [{"id": ADMIN, "group_ids": ["system-admin"]}])
    httpd = serve(engine, host="127.0.0.1", port=0, allowed_ips={"127.0.0.1"})
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}", engine
    httpd.shutdown()


def test_server_refuses_changes_for_non_admins(rights_server):
    from tests.test_server import call  # same helper as the other server tests

    url, engine = rights_server
    trip = {"start_date": "2025-07-01", "end_date": "2025-07-03", "destination": "Beispielstadt", "lat": 46.0, "lon": 7.0}
    # default: everyone may change (as before)
    st, raw, _ = call(url + "/api/trips", "POST", trip, headers={"X-Remote-User-Id": CHILD})
    assert st == 201, raw
    tid = json.loads(raw)["id"]
    engine.s = from_dict({**engine.s.__dict__, "edit_rights": "admins"})
    st, raw, _ = call(url + "/api/config", headers={"X-Remote-User-Id": CHILD})
    assert json.loads(raw)["can_change"] is False
    for method, path, body in (("POST", "/api/trips", trip), ("PATCH", f"/api/trips/{tid}", {"destination": "X"}), ("DELETE", f"/api/trips/{tid}", None)):
        st, raw, _ = call(url + path, method, body, headers={"X-Remote-User-Id": CHILD})
        assert st == 403 and json.loads(raw)["code"] == "admins_only", (method, path)
    st, _, _ = call(url + "/api/trips", headers={"X-Remote-User-Id": CHILD})
    assert st == 200  # looking always works
    st, raw, _ = call(url + "/api/config", headers={"X-Remote-User-Id": ADMIN})
    assert json.loads(raw)["can_change"] is True
    st, _, _ = call(url + f"/api/trips/{tid}", "PATCH", {"destination": "Beispieldorf"}, headers={"X-Remote-User-Id": ADMIN})
    assert st == 200
    st, _, _ = call(url + f"/api/trips/{tid}", "DELETE", headers={"X-Remote-User-Id": ADMIN})
    assert st == 200


# ------------------------------------------------------------------ Home Assistant user list over WebSocket
def _fake_ha(replies):
    """A tiny WebSocket server: answers the handshake, then sends ``replies`` one after each client frame."""
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)

    def send(conn, obj):
        data = json.dumps(obj).encode()
        head = bytes([0x81]) + (bytes([len(data)]) if len(data) < 126 else bytes([126]) + struct.pack(">H", len(data)))
        conn.sendall(head + data)

    def read_frame(conn):
        b1, b2 = conn.recv(2)
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack(">H", conn.recv(2))[0]
        mask = conn.recv(4)
        data = b""
        while len(data) < n:
            data += conn.recv(n - len(data))
        return bytes(b ^ mask[i % 4] for i, b in enumerate(data))

    def run():
        conn, _ = srv.accept()
        req = b""
        while b"\r\n\r\n" not in req:
            req += conn.recv(1024)
        conn.sendall(b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n\r\n")
        send(conn, {"type": "auth_required"})
        for reply in replies:
            read_frame(conn)
            send(conn, reply)
        try:
            read_frame(conn)  # close frame
        except (OSError, ValueError):
            pass
        conn.close()
        srv.close()

    threading.Thread(target=run, daemon=True).start()
    return f"http://127.0.0.1:{srv.getsockname()[1]}/core/websocket"


def test_ha_users_over_websocket():
    users = [{"id": ADMIN, "name": "Example admin", "group_ids": ["system-admin"]}]
    url = _fake_ha([{"type": "auth_ok"}, {"id": 1, "type": "result", "success": True, "result": users}])
    assert access.ha_users(url, token="example-token", timeout=5) == users


def test_ha_users_errors():
    url = _fake_ha([{"type": "auth_invalid"}])
    with pytest.raises(RuntimeError):
        access.ha_users(url, token="example-token", timeout=5)
    with pytest.raises(RuntimeError):
        access.ha_users("http://127.0.0.1:1/x", token="", timeout=1)


# ------------------------------------------------------------------ backup
def test_checkpoint_before_backup(tmp_path, monkeypatch, capsys):
    path = tmp_path / "worldmap.db"
    con = sqlite3.connect(path)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("CREATE TABLE t (x)")
    con.executemany("INSERT INTO t VALUES (?)", [(i,) for i in range(500)])
    con.commit()
    assert (tmp_path / "worldmap.db-wal").stat().st_size > 0
    monkeypatch.setenv("WORLDMAP_DATA", str(tmp_path))
    assert wbackup.main() == 0
    assert (tmp_path / "worldmap.db-wal").stat().st_size == 0  # everything is in the main file now
    assert "ready for the backup" in capsys.readouterr().out
    con.close()
    assert wbackup.checkpoint(str(tmp_path / "missing.db")) is None
