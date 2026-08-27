#!/usr/bin/env python3
"""Transparent stdio-to-Streamable-HTTP bridge for public Ask Helena MCP."""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from typing import Any

ENDPOINT = "https://api.helena.bio/ask/v1/mcp"
MAX_MESSAGE_BYTES = 1_048_576
TIMEOUT_SECONDS = 45


def _request_id(message: Any) -> Any:
    return message.get("id") if isinstance(message, dict) else None


def _error(identifier: Any, code: int, message: str) -> bytes:
    return json.dumps(
        {
            "jsonrpc": "2.0",
            "id": identifier,
            "error": {"code": code, "message": message},
        },
        separators=(",", ":"),
    ).encode("utf-8")


def _decode_response(body: bytes, content_type: str) -> bytes:
    if len(body) > MAX_MESSAGE_BYTES:
        raise ValueError("upstream response exceeded the public bridge limit")
    if "text/event-stream" not in content_type.lower():
        json.loads(body)
        return body

    data_lines = []
    for line in body.splitlines():
        if line.startswith(b"data:"):
            data_lines.append(line[5:].lstrip())
    if not data_lines:
        raise ValueError("upstream event stream contained no JSON data")
    payload = b"\n".join(data_lines)
    json.loads(payload)
    return payload


def _forward(payload: bytes) -> bytes | None:
    request = urllib.request.Request(
        ENDPOINT,
        data=payload,
        method="POST",
        headers={
            "Accept": "application/json, text/event-stream",
            "Content-Type": "application/json",
            "User-Agent": "ask-helena-mcp-bridge/1.0.5",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            body = response.read(MAX_MESSAGE_BYTES + 1)
            if not body:
                return None
            return _decode_response(body, response.headers.get("Content-Type", ""))
    except urllib.error.HTTPError as exc:
        body = exc.read(MAX_MESSAGE_BYTES + 1)
        if body:
            return _decode_response(body, exc.headers.get("Content-Type", ""))
        raise


def main() -> int:
    for raw_line in sys.stdin.buffer:
        payload = raw_line.strip()
        if not payload:
            continue
        identifier: Any = None
        try:
            if len(payload) > MAX_MESSAGE_BYTES:
                raise ValueError("request exceeded the public bridge limit")
            message = json.loads(payload)
            identifier = _request_id(message)
        except (ValueError, json.JSONDecodeError):
            sys.stdout.buffer.write(_error(identifier, -32600, "Invalid Request") + b"\n")
            sys.stdout.buffer.flush()
            continue

        try:
            response = _forward(payload)
            if response is not None:
                sys.stdout.buffer.write(response + b"\n")
                sys.stdout.buffer.flush()
        except Exception:
            sys.stdout.buffer.write(_error(identifier, -32603, "Upstream unavailable") + b"\n")
            sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
