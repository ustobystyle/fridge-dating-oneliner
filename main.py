# Fridge dating-profile one-liner entry, built by an AI agent.
import os
from pathlib import Path

LINE = (
    "Emotionally available, but only between the expired yogurt "
    "and the third jar of mustard he swears he'll finish."
)


def emit() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
