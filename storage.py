import json
from pathlib import Path


def save_history_txt(history: list[str], file_path: str = "calc_history.txt") -> Path:
    path = Path(file_path)
    lines = [f"{i}. {item}\n" for i, item in enumerate(history, start=1)]
    path.write_text("".join(lines), encoding="utf-8")
    return path


def save_history_json(history: list[str], file_path: str = "calc_history.json") -> Path:
    path = Path(file_path)
    path.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
