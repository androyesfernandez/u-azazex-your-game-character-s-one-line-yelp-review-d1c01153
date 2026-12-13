"""One-line Yelp review from a long-suffering mount.

Writes the entry line to /output/entry.txt, falling back to a local
entry.txt when /output is not writable in the current environment.
"""

from pathlib import Path

LINE = (
    "★☆☆☆☆ Mount here: he empties my stamina bar galloping me "
    "off cliffs, then blames the horse. Terrible service. I am the service."
)


def write_entry() -> Path:
    assert len(LINE) <= 199, f"entry line too long: {len(LINE)} characters"
    assert "\n" not in LINE, "entry must stay on a single line"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(LINE + "\n", encoding="utf-8")
        return fallback


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
