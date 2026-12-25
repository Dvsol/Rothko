#!/usr/bin/env python3
"""ARVETTE video tool — top-level entry point.

This is the file another agent (or you) runs. Equivalent to
`python3 -m rothko ...`. Examples:

  python3 arvette.py timing examples/arvette_pilot.json
  python3 arvette.py check  episodes/001-7000-fake-rolex.json
  python3 arvette.py build  episodes/001-7000-fake-rolex.json \
          --out out/001-7000-fake-rolex --thumbnail "FAKE\nROLEX\n$7,000"

Serve it instead (dashboard + HTTP API for other agents):
  python3 -m rothko.server --host 0.0.0.0 --port 8000
See AGENTS.md and tool.json for the full contract.
"""
import sys

from rothko.cli import main

if __name__ == "__main__":
    sys.exit(main())
