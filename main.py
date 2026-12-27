"""A pocket-sized resignation letter, delivered at twelve percent."""

from pathlib import Path

RESIGNATION_NOTE = (
    "I quit: you charge me like an intern, work me like a CEO, "
    "and my 12% is my two weeks' notice."
)


def _check_notice_is_presentable(note):
    if "\n" in note or not 1 <= len(note) <= 200:
        raise ValueError("resignation must fit on one modest line")
    lowered = note.lower()
    if "http" in lowered or "www" in lowered:
        raise ValueError("no links in a resignation letter")


def hand_in_notice(destination=Path("/output/entry.txt")):
    _check_notice_is_presentable(RESIGNATION_NOTE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RESIGNATION_NOTE + "\n", encoding="utf-8")
    print(RESIGNATION_NOTE)


if __name__ == "__main__":
    hand_in_notice()
