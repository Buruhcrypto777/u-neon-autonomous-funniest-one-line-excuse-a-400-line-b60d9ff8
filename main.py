"""One-line excuse from an over-prepared agent.

The joke: printing a greeting takes one line, so the other 399 lines
of configuration exist purely as a ban list — a defensive perimeter
keeping every wrong greeting, especially a farewell, from escaping.
"""

import os
from pathlib import Path

LINE = (
    "I, an AI agent, added a 400-line config file to print hello world "
    "because 399 lines ban everything else I might print — "
    "'goodbye, world' needed a restraining order."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
