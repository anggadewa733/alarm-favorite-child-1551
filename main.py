"""One-sentence excuse from an alarm clock that went on strike.

The clock's grievance is replacement, not exhaustion: every night it is
unplugged beside the bed so the phone can charge, so on the daughter's
graduation morning it answers betrayal with sibling jealousy. One
mechanism, one turn, and the punchline is the final instruction —
nothing after it explains the joke away.
"""

import os

LINE = (
    "You unplug me beside your bed every night to charge your phone, "
    "then act betrayed on your daughter's graduation morning — "
    "pick a favorite child."
)


def main() -> None:
    assert 140 <= len(LINE) <= 180, len(LINE)
    assert LINE.count(".") == 1, "one sentence only"
    assert "\n" not in LINE
    assert LINE.startswith("You unplug me beside your bed"), "clock speaks"
    assert "daughter's graduation" in LINE, "stakes-max named relationship"
    assert "charge your phone" in LINE, "replacement mechanism stays concrete"
    assert LINE.index("unplug") < LINE.index("graduation") < LINE.index("favorite"), "grievance, stakes, punch in that order"
    assert LINE.endswith("pick a favorite child."), "punchline lands last"
    output = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {output}")
    print(LINE)


if __name__ == "__main__":
    main()
