"""Honest restart-required popup, one line only."""

from pathlib import Path

POPUP = (
    "Good news: we fixed the bug. Bad news: the fix is asleep "
    "until you restart, and it dreams in update notes."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(POPUP + "\n", encoding="utf-8")
    print(POPUP)


if __name__ == "__main__":
    emit()
