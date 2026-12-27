"""Wi-Fi Drops at 99 Percent: The Router's Excuse — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "In my defense, 99% was the free trial; the final 1% requires a "
    "firmware update, a restart, and you holding the laptop overhead "
    "like an offering."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("📶 99%… " + LINE)


if __name__ == "__main__":
    main()
