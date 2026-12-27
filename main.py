"""Compatibility module for running the project from a source checkout."""

from squirrel import app, call_ws, create_app, manager, router, start

__all__ = ["app", "call_ws", "create_app", "manager", "router", "start"]


if __name__ == "__main__":
    start()
