"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (1-180 chars) describing the single
best real-world upgrade to a packet of instant noodles to /output/entry.txt.
"""

import os

ENTRY = (
    "Halve a soft-boiled egg with a jammy golden yolk over the steaming broth "
    "and stir once \u2014 it melts into silky, restaurant-grade richness in seconds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
