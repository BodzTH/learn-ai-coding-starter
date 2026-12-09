---
description: Start the SlopLang playground server on a port (default 8080) after checking for an existing server.
---

Start the local SlopLang playground server.

Requested port: $ARGUMENTS

If no port was given above, use 8080.

Listening TCP ports right now:

!`lsof -nP -iTCP -sTCP:LISTEN`

Before starting anything, check whether a sloperator/playground server is already running (for example, a listener on the requested port or a `playground/server.py` process). If one already exists, report it and do not start a second server.

Otherwise, start `uv run playground/server.py <port>` in the background using the requested port (default 8080).
