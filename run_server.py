#!/usr/bin/env python3
"""Entry point for running the Free Stock Images MCP server over stdio.

Launching through this file keeps the project root (rather than ``src/``) at the
front of ``sys.path``, so ``src/types.py`` never shadows the standard library
``types`` module. It also makes the server independent of the client's working
directory, which is required when the server is registered globally.
"""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.server import main

if __name__ == "__main__":
    asyncio.run(main())
