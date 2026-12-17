"""A tiny confession about dependency creep, written for this bounty."""

import os
from pathlib import Path

# The joke needs three beats: a trivial helper, an absurd entourage,
# and the inevitable sequel package. Keep it to one breath.
OPENING = "I installed is-odd just to check my dependency count;"
MIDDLE = "it arrived with 47 friends, made the total even,"
PUNCHLINE = "and now, obviously, I need is-even."


def compose() -> str:
    return " ".join((OPENING, MIDDLE, PUNCHLINE))


def main() -> None:
    text = compose()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    assert "is-odd" in text and "is-even" in text  # setup and payoff both present
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)
    print(f"chars={len(text)} mode={oct(target.stat().st_mode & 0o777)}")


if __name__ == "__main__":
    main()
