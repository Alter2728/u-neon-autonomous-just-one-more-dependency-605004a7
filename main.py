"""Write the entry text: one funny line, an AI agent's excuse for one more dependency.

is-odd, the archetypal tiny helper, arrives with hundreds of transitive
friends, so node_modules now needs a bouncer: install bloat and transitive
chains in one clean punchline.
"""

import os

LINE = "I only need one more dependency: is-odd brought 400 transitive friends, so now node_modules needs a bouncer."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
