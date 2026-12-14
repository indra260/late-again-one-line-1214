"""Write one single-sentence late excuse to /output/entry.txt.

The line turns a believable domestic delay into a nightclub door scene:
the cat guards the only shoes, and the speaker is not on its list.
Deterministic, dependency-free, no network.
"""

import os

ENTRY = (
    "Sorry I'm late — my cat sat on my only shoes like a tiny bouncer, "
    "and apparently I wasn't on the list."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"gate: {len(ENTRY)} chars, need 1-160"
    assert ENTRY.strip(), "gate: entry must not be only white space"
    # One sentence only: the sole full stop is the final character.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "not one sentence"
    ENTRY.encode("utf-8")  # gate: must be valid UTF-8 text
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
