"""Write a polite one-line apology note to /output/entry.txt."""

import os
import stat

# Revised for warmth and contrast: a catastrophic deletion, answered with
# the last biscuit, a full confession, and an offer to stay all night.
NOTE = (
    "I'm terribly sorry — production is deleted. Please take the last "
    "biscuit, my full confession, and my word I'll stay all night "
    "helping restore every row."
)


def choose_output_dir():
    """Prefer /output; fall back to ./output when it is not writable."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    # Guard the brief locally: one line, comfortably under the limit.
    assert "\n" not in NOTE and "\r" not in NOTE
    assert 1 <= len(NOTE) <= 160, len(NOTE)
    out_dir = choose_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
