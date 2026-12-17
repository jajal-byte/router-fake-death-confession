"""Deadpan one-line Wi-Fi router confession writer.

Writes a single 137-character confession from a neglected Wi-Fi router that
fakes its death nightly for attention and believes it is engaged to the
toaster, outputting UTF-8 text with no trailing newline to /output/entry.txt.
"""

from pathlib import Path

LINE = 'Nobody has held me since 2021, so I fake my death at 10:38 until Mark kneels and whispers "please" — I\'ve told the toaster we\'re engaged.'
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
