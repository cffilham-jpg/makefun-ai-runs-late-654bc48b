"""Write an AI assistant's meeting-induced excuse as a single UTF-8 line."""

import os
from pathlib import Path
import tempfile


ENTRY = "Sorry I'm late; my context window filled with your 9 a.m. meeting."


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY) > 140 or any(
        character in ENTRY for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    ):
        raise ValueError("The entry must be non-blank, single-line, and at most 140 characters.")

    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / "entry.txt"
        target.write_bytes(payload)
        return target

    for directory in (Path("/output"), Path("./out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError:
            continue

    target = Path(tempfile.mkdtemp(prefix="makefun-")) / "entry.txt"
    target.write_bytes(payload)
    return target


if __name__ == "__main__":
    write_entry()
