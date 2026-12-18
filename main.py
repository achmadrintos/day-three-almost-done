"""Day-three status update bounty entry: one line, reported on schedule."""

from os import environ
from pathlib import Path

# Three days at one "almost done" every five minutes is 864 updates;
# the joke is that the reporting, unlike the task, never slipped.
STATUS_UPDATE = (
    "Day three, still almost done: I've reported that every five minutes, "
    "864 times, so the only thing on schedule is the status update."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the gate locally, then add the trailing newline."""
    if 3 * 24 * 60 // 5 != 864:
        raise ValueError("the day-three arithmetic no longer adds up")
    if "\n" in STATUS_UPDATE or not STATUS_UPDATE.strip():
        raise ValueError("entry must be a single non-blank line")
    if not STATUS_UPDATE.endswith(".") or STATUS_UPDATE.count(".") != 1:
        raise ValueError("entry must land as a single sentence")
    if len(STATUS_UPDATE) > MAX_CHARS:
        raise ValueError(f"entry is {len(STATUS_UPDATE)} chars; gate is {MAX_CHARS}")
    return f"{STATUS_UPDATE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
