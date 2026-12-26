"""Santal 33 at the Kitchen Table - entry.

Prints the entry (315 characters).
"""

ENTRY = "100g batch: sandalwood 18g, cedar 14g, papyrus 8g, cardamom 6g, iris 7g, violet 5g, leather accord 6g, ambrox 4g, perfumer's alcohol 32g. Mix oils first, add alcohol, shake, rest dark 14 days, shake daily, chill 24h, filter. Patch-test on inner elbow for 24h; stop if irritated. Inspired-by study, not the original."


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
