from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any


class JsonlEventLogger:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, event_type: str, payload: dict[str, Any]) -> None:
        row = {"event": event_type, **payload}
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(row, default=self._default, ensure_ascii=False) + "\n")

    @staticmethod
    def _default(value: Any) -> Any:
        if is_dataclass(value):
            return asdict(value)
        return str(value)
