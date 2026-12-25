"""HTTP server for the ARVETTE video tool (stdlib only).

Designed so ANOTHER AGENT can drive the tool over HTTP while this
server is running, without touching the filesystem directly:

  GET  /health          -> {"status": "ok", "tool": "arvette-video-tool", ...}
  GET  /api/tool        -> machine-readable manifest (see tool.json)
  GET  /api/templates   -> list + contents of templates/*.json
  POST /api/build       -> body: {"episode": {...}, "wpm": 142,
                                  "thumbnail": "FAKE\\nROLEX\\n$7,000"}
                           builds out/api/<slug>/ and returns the QC
                           summary, timings and chapter list as JSON.
  GET  / ...            -> the dashboard (index.html) and static repo files
                           (out/<episode>/shotlist.csv etc. are fetchable).

Run:  python3 -m rothko.server --host 0.0.0.0 --port 8000
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import __version__
from .cli import main as cli_main

ROOT = Path(__file__).resolve().parent.parent
MAX_BODY = 2_000_000  # 2 MB episode JSON


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:60] or "episode"


def load_manifest() -> dict:
    return json.loads((ROOT / "tool.json").read_text(encoding="utf-8"))


def build_from_payload(payload: dict, base_out: Path | None = None) -> dict:
    """Validate + build an episode dict. Pure enough to unit-test
    without starting the HTTP server. Returns a JSON-able summary."""
    episode = payload.get("episode")
    if not isinstance(episode, dict) or "title" not in episode or "segments" not in episode:
        raise ValueError('body must be {"episode": {"title": ..., "segments": [...]}}')
    wpm = int(payload.get("wpm", 142))
    base_out = base_out or (ROOT / "out" / "api")
    slug = slugify(episode["title"])
    work = base_out / ".incoming"
    work.mkdir(parents=True, exist_ok=True)
    ep_path = work / f"{slug}.json"
    ep_path.write_text(json.dumps(episode, indent=2), encoding="utf-8")
    out_dir = base_out / slug
    argv = ["build", str(ep_path), "--out", str(out_dir), "--wpm", str(wpm)]
    if payload.get("thumbnail"):
        argv += ["--thumbnail", str(payload["thumbnail"])]
    rc = cli_main(argv)
    timing = json.loads((out_dir / "timing.json").read_text(encoding="utf-8"))
    chapters = (out_dir / "chapters.txt").read_text(encoding="utf-8").splitlines()
    qc = (out_dir / "qc_report.md").read_text(encoding="utf-8")
    return {
        "ok": rc == 0,
        "slug": slug,
        "title": episode["title"],
        "out_dir": str(out_dir.relative_to(ROOT)) if str(out_dir).startswith(str(ROOT)) else str(out_dir),
        "artifacts": ["shotlist.csv", "captions.srt", "chapters.txt",
                      "render.sh", "thumbnail.svg", "timing.json", "qc_report.md"],
        "total_words": timing["total_words"],
        "estimated_minutes": round(timing["total_seconds"] / 60, 1),
        "segments": timing["segments"],
        "chapters": chapters,
        "qc_report": qc,
    }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)

    def _json(self, code: int, obj: dict):
        body = json.dumps(obj, indent=2).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            return self._json(200, {"status": "ok", "tool": "arvette-video-tool",
                                    "version": __version__,
                                    "endpoints": ["/health", "/api/tool",
                                                  "/api/templates", "/api/build"]})
        if self.path == "/api/tool":
            return self._json(200, load_manifest())
        if self.path == "/api/templates":
            files = {}
            for p in sorted((ROOT / "templates").glob("*.json")):
                files[p.name] = json.loads(p.read_text(encoding="utf-8"))
            return self._json(200, {"templates": files})
        return super().do_GET()

    def do_POST(self):
        if self.path != "/api/build":
            return self._json(404, {"error": "POST only on /api/build"})
        length = int(self.headers.get("Content-Length", 0))
        if length > MAX_BODY:
            return self._json(413, {"error": "episode JSON over 2 MB"})
        raw = self.rfile.read(length) if length else b""
        try:
            result = build_from_payload(json.loads(raw.decode("utf-8")))
        except Exception as exc:  # noqa: BLE001 - surface to caller agent
            return self._json(400, {"error": str(exc)})
        return self._json(200 if result["ok"] else 422, result)

    def log_message(self, fmt, *args):  # keep logs readable
        sys.stderr.write("[arvette] " + (fmt % args) + "\n")


def serve(host: str = "0.0.0.0", port: int = 8000) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"ARVETTE video tool on http://{host}:{port}  "
          f"(dashboard /, API /api/tool, health /health)", flush=True)
    return server


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="arvette-server")
    p.add_argument("--host", default="0.0.0.0")
    p.add_argument("--port", type=int, default=8000)
    args = p.parse_args(argv)
    serve(args.host, args.port).serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main())
