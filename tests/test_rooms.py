"""Tests for room membership and broadcast."""

import asyncio

from main import RoomHub


class FakeConnection:
    """Minimal async connection fake."""

    def __init__(self):
        self.messages = []

    async def send(self, message):
        self.messages.append(message)


def test_broadcast_is_limited_to_room():
    """Messages reach members of a room but not other rooms."""
    hub = RoomHub()
    first, other = FakeConnection(), FakeConnection()
    hub.join("lobby", first)
    hub.join("games", other)

    asyncio.run(hub.broadcast("lobby", "hello"))

    assert first.messages == ["hello"]
    assert other.messages == []


def test_leave_cleans_up_empty_room():
    """Removing the final connection removes its room entry."""
    hub = RoomHub()
    connection = FakeConnection()
    hub.join("lobby", connection)
    hub.leave("lobby", connection)
    assert "lobby" not in hub.rooms
