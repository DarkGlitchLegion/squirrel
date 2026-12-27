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

## Use Squirrel in another hosted project

Install the package in the other project:

```bash
pip install squirrel-signaling
```

If Squirrel is the whole backend, expose its FastAPI app from the host's
entrypoint file, such as `app.py`:

```python
import squirrel

app = squirrel.app
```

If the project already has its own FastAPI app, mount Squirrel's router:

```python
from fastapi import FastAPI
import squirrel

app = FastAPI()
app.include_router(squirrel.router)
```

Deploy the `app` object using your hosting provider's FastAPI instructions.
For a server host that starts Uvicorn directly, a typical start command is:

```bash
uvicorn app:app --host 0.0.0.0 --port "$PORT"
```

On Vercel, put the FastAPI entrypoint in a supported file such as `app.py`
and deploy the project; Vercel detects the FastAPI app and runs it as a
function. Connect clients to the public WebSocket URL:

```text
wss://your-domain.com/ws/{room_id}/{client_id}
```

Squirrel currently stores connected clients in process memory. If your host
runs multiple instances, clients in different instances will not share room
state. Vercel WebSocket connections can also close when a function reaches its
configured duration, so clients should reconnect. Use shared storage and
cross-instance messaging if your deployment needs rooms to span instances.
