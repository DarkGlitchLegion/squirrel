# Squirrel

Squirrel provides a room based WebSocket signaling endpoint for FastAPI.

## Install

```bash
pip install squirrel-signaling
```

## Run as a server

From synchronous Python code, `start()` runs the server until it is stopped:

```python
import squirrel

squirrel.start(host="0.0.0.0", port=8000)
```

From async code, await it:

```python
import squirrel

await squirrel.start(host="0.0.0.0", port=8000)
```

The endpoint is available at `/ws/{room_id}/{client_id}`. For example,
`ws://localhost:8000/ws/demo/alice`.

## Add the endpoint to your FastAPI app

```python
from fastapi import FastAPI
import squirrel

app = FastAPI()
app.include_router(squirrel.router, prefix="/signaling")
```

This mounts the signaling endpoint at
`/signaling/ws/{room_id}/{client_id}`. You can also run your own app with
Squirrel's server helper:

```python
await squirrel.start(app=app, host="0.0.0.0", port=8000)
```

`squirrel.call_ws` is the WebSocket route handler and can also be imported
directly when composing FastAPI routes.
