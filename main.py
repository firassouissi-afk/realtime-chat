"""Room-based WebSocket chat server."""

from __future__ import annotations

import asyncio
from typing import Any
from urllib.parse import parse_qs, urlparse

import websockets


class RoomHub:
    """Track connections by room and distribute messages."""

    def __init__(self) -> None:
        self.rooms: dict[str, set[Any]] = {}

    def join(self, room: str, connection: Any) -> None:
        """Register a connection in a room."""
        self.rooms.setdefault(room, set()).add(connection)

    def leave(self, room: str, connection: Any) -> None:
        """Remove a connection and discard empty rooms."""
        members = self.rooms.get(room)
        if members is not None:
            members.discard(connection)
            if not members:
                self.rooms.pop(room, None)

    async def broadcast(self, room: str, message: str) -> None:
        """Send a message to every active connection in a room."""
        members = tuple(self.rooms.get(room, ()))
        if members:
            await asyncio.gather(*(member.send(message) for member in members))


hub = RoomHub()


async def handle(connection: Any) -> None:
    """Handle one browser connection until it disconnects."""
    query = parse_qs(urlparse(connection.request.path).query)
    room = query.get("room", ["lobby"])[0][:40]
    username = query.get("user", ["guest"])[0][:40]
    hub.join(room, connection)
    try:
        await hub.broadcast(room, f"{username} joined.")
        async for message in connection:
            await hub.broadcast(room, f"{username}: {message}")
    finally:
        hub.leave(room, connection)
        await hub.broadcast(room, f"{username} left.")


async def main() -> None:
    """Serve chat on the local interface."""
    async with websockets.serve(handle, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
