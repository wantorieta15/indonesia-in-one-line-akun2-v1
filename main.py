"""Indonesia in One Line — entry writer (Akun 2).

Writes a single line (at most 280 characters) promoting Indonesia to the
world, then the judge compares it two at a time against other entries.
"""

import os

ENTRY = (
    "At 5:12 a.m. on Mount Bromo, the mist lifts off a 2,329-metre crater "
    "turning gold, and a horseman hands you coffee for 10,000 rupiah. "
    "The flight was fourteen hours. Tomorrow I'd fly it again."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
