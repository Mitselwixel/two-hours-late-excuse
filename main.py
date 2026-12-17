#!/usr/bin/env python3
"""Write one panicked excuse text for a boss after oversleeping by two hours."""

import os
import stat
from pathlib import Path

MESSAGE = (
    "boss sorry sorry, sprinting in now — just woke up 2 hours late "
    "because my cat snoozed my alarm with her butt"
)


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(MESSAGE + "\n", encoding="utf-8")
    output_path.chmod(
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    )


if __name__ == "__main__":
    main()
