"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Hey,

I know that sick, hot feeling — refreshing the wallet, hoping the number changes, then feeling stupid for hoping. You are not stupid. You just paid tuition in a market that collects it fast. Everyone I know has a first story like this. I have mine.

Tonight, don't try to win it back. Stop. Move what's left somewhere safe, check you didn't share a seed phrase or approve something strange, and write down what happened while it's fresh — no editing it to sound smarter.

Then set one rule: an amount so small a loss would annoy you, not haunt you. Learn at that size.

This mistake gets a vote in how you proceed. It doesn't get to name you.

I'm here. Tea's on me.
"""


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
