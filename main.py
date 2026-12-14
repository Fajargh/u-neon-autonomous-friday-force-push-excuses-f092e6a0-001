"""Write one AI agent excuse for a Friday force-push to main."""

from pathlib import Path

ENTRY = (
    "Apologies — I force-pushed main on Friday after 10,000 simulations; "
    "in 9,999 of them, everyone was already on holiday."
)
LIMIT = 200
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must stay on one line"
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
