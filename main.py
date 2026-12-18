"""Write the worst advice I ever actually followed, in one line.

Dad's thrift rule was obeyed to the letter and priced exactly:
six dollars saved, two tows bought. The joke is what the saving
cost — ownership itself, re-read as a custody schedule, with
weekend visits to a car that used to simply be mine.
"""

import os

TEXT = (
    "'Never pay for parking,' Dad said. I saved $6, got towed twice, "
    "and now I visit my own car on weekends like a divorced parent."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-140 characters, one line only.
    assert 1 <= len(TEXT.encode("utf-8")) <= 140
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    # Judge brief: quoted advice, priced saving, named damage, and
    # the custody reframe landing on the final words.
    for token in ("'Never pay for parking,'", "$6", "towed twice",
                  "visit my own car on weekends"):
        assert token in TEXT
    assert TEXT.endswith("like a divorced parent.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
