"""The local browser server must tolerate the runtime's file-fetch burst."""

import socket
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "deploy"))

import acceptance


def test_mount_requests_can_queue_before_the_server_accepts_them(tmp_path, monkeypatch):
    # Pausing acceptance isolates the listen backlog from scheduler timing:
    # stlite's parallel mount fetches exceeded the default five on 2026-09-30.
    monkeypatch.setattr(acceptance.threading.Thread, "start", lambda _: None)
    url, server = acceptance.serve(tmp_path)
    address = ("127.0.0.1", urlparse(url).port)
    connections = []
    try:
        for _ in range(64):
            connections.append(socket.create_connection(address, timeout=0.2))
    finally:
        for connection in connections:
            connection.close()
        server.server_close()
