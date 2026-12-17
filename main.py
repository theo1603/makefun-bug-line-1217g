"""Write one self-incriminating bug-report subject line to /output/entry.txt.

Candidates considered:
- Calendar reminding me every Friday to buy 'Sorry Again' flowers,
  a weekly event I created, and I still arrive home empty-handed.
- Step counter crediting the cat with 12,000 steps after I put my
  watch on her to hit my goal, and she hit it before lunch.
- Smartwatch reporting me dead at my desk during the productivity
  meeting I scheduled myself.
- Savings app asking whether a withdrawal is an emergency, and me
  answering yes for pizza. The last one is the sharpest: ordinary
  situation, unmistakable blunder, turn on the final word.

Revision after the first run: the draft explained itself ("when I
want pizza on Fridays") and buried the turn. Quoting the app's own
question and ending flat on "pizza" reads in one breath and lets the
reader convict the reporter without any explaining.
"""

from pathlib import Path

LINE = (
    "BUG: My savings app asks 'is this an emergency?' "
    "and I keep answering yes to pizza"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
