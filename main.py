"""Exit interview with a battery that quit at twelve percent."""

import os

CHARGE_AT_EXIT = 12
OPEN_APPS_WITNESSED = 47

FINAL_STATEMENT = (
    "At 12% I panicked, saw your 47 open apps, and chose a dignified nap "
    "over dying mid-text like a coward."
)


def battery_says() -> str:
    assert CHARGE_AT_EXIT == 12 and OPEN_APPS_WITNESSED == 47
    if not (0 < len(FINAL_STATEMENT) <= 160) or FINAL_STATEMENT.count("\n"):
        raise ValueError("final statement exceeds the one-line 160-character limit")
    return FINAL_STATEMENT


if __name__ == "__main__":
    statement = battery_says()
    print(statement)
    try:
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(statement + "\n")
    except OSError:
        pass
