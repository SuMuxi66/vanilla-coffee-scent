"""Emit a kitchen vanilla-coffee room scent recipe."""

from pathlib import Path

TEXT = """Hotel Lobby Simmer Pot (room scent only)
500g water, 30g cracked coffee beans, 1 split vanilla pod (or 5g extract), 20g brown sugar, 2g cocoa, 1 cinnamon stick, 3 strips orange peel, pinch of salt.
1. Toast beans in a dry pan 60 seconds until glossy; this blooms the roast without bitterness.
2. Add everything else, bring just to a simmer, then hold at the lowest heat, uncovered.
3. Top up with hot water hourly; never let it boil dry. Strain, refrigerate, reuse twice.
Scent: warm espresso crema under vanilla custard, with cocoa depth and a bright orange lift — plush, not sweet-shop."""


def main() -> None:
    assert 1 <= len(TEXT) <= 800
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
