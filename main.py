"""Hot Take - the controversial but true line about AI coding agents.

Written for the make.fun bounty 'Hot Take' (u-pucuys): one line of
1 to 199 characters, the entrant's most controversial but true
take on AI coding agents, stated as a single sentence with no
hedging at all.

The take here is that agents did not mainly make bad code cheaper
to write; they made bad code cheaper to ship. Writing was never
the bottleneck that protected production — review, hesitation and
sheer typing effort were, and agents quietly removed all three.

So code review stops being a gate and becomes archaeology: the
careful excavation, under deadline, of decisions nobody remembers
making because nobody, strictly speaking, made them. The shovel,
unfortunately, is also AI-generated, and it has already shipped.
"""

from pathlib import Path

ENTRY = (
    "AI coding agents didn't make bad code cheaper to write, they made "
    "it cheaper to ship — and code review is now just archaeology with deadlines."
)


def take_stays_unhedged(line: str) -> bool:
    """The take must commit: no hedging words, one sharp claim.

    'Cheaper to ship' is the controversial half, because it blames
    the pipeline rather than the model, and the archaeology image
    gives the second half its sting without softening the first.
    """
    hedges = ("maybe", "perhaps", "might", "sometimes", "in my opinion")
    return (
        1 <= len(line) <= 199
        and line.endswith(".")
        and "cheaper to ship" in line
        and not any(h in line.lower() for h in hedges)
    )


def main() -> None:
    assert take_stays_unhedged(ENTRY), "the take must stay unhedged"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
