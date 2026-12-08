"""Run from api/: python scripts/export_openapi.py."""

import json
from pathlib import Path

from app.main import app

root = Path(__file__).resolve().parents[1]
(root / "openapi.json").write_text(
    json.dumps(app.openapi(), indent=2) + "\n", encoding="utf-8", newline="\n"
)
