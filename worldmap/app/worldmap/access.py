"""Who may change things in Worldmap (option ``edit_rights``, 0.18) and who may look (``view_rights``, 0.20).

``admins`` (default of ``edit_rights`` since 0.20): only Home Assistant administrators.
``everyone`` (default of ``view_rights``): every Home Assistant user who can open Worldmap.
Exports and the app settings are for administrators only, whatever the options say.

The Ingress proxy of the Supervisor sends the user as ``X-Remote-User-Id``. Only the Ingress proxy may connect
(IP allow-list), so the header cannot be set by a browser. Whether that user is an administrator is asked from
Home Assistant (WebSocket ``config/auth/list``) and kept for a few minutes. If the answer is missing, a change is
refused (fail closed).
"""

from __future__ import annotations

import base64
import json
import logging
import os
import re
import socket
import struct
import threading
import time
import urllib.parse
from collections.abc import Callable

log = logging.getLogger(__name__)

RIGHTS = ("everyone", "admins")
ADMIN_GROUP = "system-admin"
USER_ID_RE = re.compile(r"^[0-9a-f]{32}$")
CACHE_SECONDS = 300
MAX_FRAME = 2_000_000


class AdminLookup:
    """User id -> administrator?, from a fetch function that returns Home Assistant's user list."""

    def __init__(self, fetch: Callable[[], list[dict]], ttl: float = CACHE_SECONDS):
        self._fetch = fetch
        self._ttl = ttl
        self._admins: set[str] = set()
        self._at = 0.0
        self._ok = False
        self._lock = threading.Lock()

    def is_admin(self, user_id: str) -> bool | None:
        """True / False, or None when Home Assistant could not be asked."""
        with self._lock:
            if not self._ok or time.monotonic() - self._at > self._ttl:
                try:
                    users = self._fetch()
                    self._admins = {str(u.get("id")) for u in users if isinstance(u, dict) and ADMIN_GROUP in (u.get("group_ids") or [])}
                    self._ok = True
                except (OSError, ValueError, RuntimeError) as exc:
                    log.warning("could not read the Home Assistant users: %s", exc)
                    self._ok = False
                self._at = time.monotonic()
            if not self._ok:
                return None
            return user_id in self._admins


def is_admin_user(user_id: str | None, lookup: AdminLookup) -> bool:
    """No Ingress user, or Home Assistant did not answer: no (fail closed)."""
    return bool(user_id and USER_ID_RE.match(user_id)) and lookup.is_admin(user_id or "") is True


def may_change(rights: str, user_id: str | None, lookup: AdminLookup) -> bool:
    """The same rule for ``edit_rights`` and ``view_rights``. Only the exact word opens it to everybody."""
    return rights == "everyone" or is_admin_user(user_id, lookup)


# ------------------------------------------------------------------ Home Assistant WebSocket (one request)
def _frame(payload: bytes, opcode: int = 0x1) -> bytes:
    """One masked client frame (RFC 6455 §5.2)."""
    head = bytes([0x80 | opcode])
    n = len(payload)
    if n < 126:
        head += bytes([0x80 | n])
    elif n < 65536:
        head += bytes([0x80 | 126]) + struct.pack(">H", n)
    else:
        head += bytes([0x80 | 127]) + struct.pack(">Q", n)
    mask = os.urandom(4)
    return head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


class _WebSocket:
    """Just enough RFC 6455 for request/response JSON over ws:// inside the Home Assistant host."""

    def __init__(self, url: str, timeout: float) -> None:
        u = urllib.parse.urlparse(url)
        if u.scheme != "http":
            raise RuntimeError("only local http WebSocket connections")
        host, port = u.hostname or "supervisor", u.port or 80
        self.sock = socket.create_connection((host, port), timeout=timeout)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET {u.path} HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        head = b""
        while b"\r\n\r\n" not in head:
            chunk = self.sock.recv(1024)
            if not chunk:
                raise RuntimeError("WebSocket handshake failed")
            head += chunk
        status, _, self._buf = head.partition(b"\r\n\r\n")
        if b" 101 " not in status.split(b"\r\n", 1)[0]:
            raise RuntimeError("WebSocket upgrade refused")

    def _read(self, n: int) -> bytes:
        while len(self._buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("WebSocket closed")
            self._buf += chunk
        data, self._buf = self._buf[:n], self._buf[n:]
        return data

    def send(self, obj: dict) -> None:
        self.sock.sendall(_frame(json.dumps(obj).encode()))

    def recv(self) -> dict:
        payload = b""
        while True:
            b1, b2 = self._read(2)
            fin, opcode, length = b1 & 0x80, b1 & 0x0F, b2 & 0x7F
            if length == 126:
                length = struct.unpack(">H", self._read(2))[0]
            elif length == 127:
                length = struct.unpack(">Q", self._read(8))[0]
            if b2 & 0x80 or len(payload) + length > MAX_FRAME:
                raise RuntimeError("bad WebSocket frame")
            data = self._read(length)
            if opcode == 0x8:
                raise RuntimeError("WebSocket closed by Home Assistant")
            if opcode == 0x9:
                self.sock.sendall(_frame(data, opcode=0xA))
                continue
            payload += data
            if fin:
                return json.loads(payload)

    def close(self) -> None:
        try:
            self.sock.sendall(_frame(b"", opcode=0x8))
        except OSError:
            pass
        self.sock.close()


def ha_users(url: str | None = None, token: str | None = None, timeout: float = 10.0) -> list[dict]:
    """Home Assistant's user list (id, group_ids …) – needs the Supervisor token (``homeassistant_api``)."""
    token = token if token is not None else os.environ.get("SUPERVISOR_TOKEN", "")
    if not token:
        raise RuntimeError("no Supervisor token")
    ws = _WebSocket(url or os.environ.get("WORLDMAP_HA_WS", "http://supervisor/core/websocket"), timeout)
    try:
        if ws.recv().get("type") != "auth_required":
            raise RuntimeError("unexpected greeting")
        ws.send({"type": "auth", "access_token": token})
        if ws.recv().get("type") != "auth_ok":
            raise RuntimeError("authentication failed")
        ws.send({"id": 1, "type": "config/auth/list"})
        msg = ws.recv()
        if not msg.get("success") or not isinstance(msg.get("result"), list):
            raise RuntimeError("user list refused")
        return [u for u in msg["result"] if isinstance(u, dict)]
    finally:
        ws.close()
