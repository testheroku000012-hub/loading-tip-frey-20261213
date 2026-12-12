"""Write one loading screen tip for surviving adult friendship."""

import os
from pathlib import Path

TIP = (
    "Tip: Scheduling your adult friends is co-op where the final boss "
    "is the group chat and the loot is one free Sunday in March."
)


def check_tip(text: str) -> None:
    if len(text) > 160 or len(text.split()) > 25:
        raise ValueError("tip exceeds the loading screen limits")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("tip must stay a single sentence")


def main() -> None:
    check_tip(TIP)
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
