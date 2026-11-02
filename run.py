"""Development entry point.

Usage
-----
    python run.py                 # http://127.0.0.1:5000
    python run.py --port 8000

Flask CLI (migrations, seeding, statistics)
-------------------------------------------
    flask --app run:app seed
    flask --app run:app stats
"""

from __future__ import annotations

import argparse
import os

from app import create_app


app = create_app(os.environ.get("FLASK_ENV", "development"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Student Management System")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=5000, help="TCP port (default: 5000)")
    parser.add_argument("--no-debug", action="store_true", help="Disable the reloader/debugger")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    app.run(host=args.host, port=args.port, debug=not args.no_debug)


if __name__ == "__main__":
    main()
