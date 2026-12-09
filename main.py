#!/usr/bin/env python3
"""Write one lazy one-liner to entry.txt in the output directory."""

import os
from pathlib import Path

# The joke: exercise, stairs, and a delivery rider doing the workout.
JOKE = (
    "I joined the third-floor gym for leg day, then tipped the noodle "
    "rider to haul my protein shake upstairs, so he did the workout "
    "and I supervised the protein."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text: str) -> str:
    """Return the cleaned joke, or raise if it breaks the gate rules."""
    cleaned = " ".join(text.split())
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError(f"joke length {len(cleaned)} outside 1-200")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("joke must be a single line")
    if not cleaned.endswith("."):
        raise ValueError("joke should end with a full stop")
    return cleaned


def output_path() -> Path:
    """Resolve the output file, honouring OUTPUT_DIR (default /output)."""
    directory = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    joke = validate(JOKE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(joke + "\n", encoding="utf-8")
    print(f"wrote {len(joke)} chars to {target}")


if __name__ == "__main__":
    main()
