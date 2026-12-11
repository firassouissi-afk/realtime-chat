# Realtime Chat

A small WebSocket chat server with room names and usernames, plus a browser client.

## Features

- Multiple rooms
- Usernames in broadcast messages
- Local WebSocket server

## Tech stack

Python 3.10+, `websockets`, and browser JavaScript.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

Run `python main.py`, open `client.html`, and connect using `ws://127.0.0.1:8765/?room=lobby&user=alice`.

The server binds to loopback only. A sent message is displayed to connections sharing the same room.

## How it works

Each active connection is registered in a room set. Incoming messages are prefixed with the username and broadcast to the room's current connections.

## Project structure

```text
10-realtime-chat/
├── main.py
├── client.html
└── tests/
    └── test_rooms.py
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add private messages and persistent history
- Add authentication and rate limiting

## License (MIT)

See [LICENSE](LICENSE).
