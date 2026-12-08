#!/usr/bin/env python3
"""Write one office one-liner to /output/entry.txt."""

import os

# The gag in one beat: a standup so endless the coffee cools, comes back,
# and climbs the corporate ladder faster than the person drinking it.
ONE_LINER = (
    "Our standup ran so long yesterday the coffee went cold, "
    "came back, and got promoted before I did."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
