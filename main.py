"""Password Manager Locked -- a one-line excuse for make.fun.

The believable personal detail is the password manager itself: it is
exactly the tool a careful person installs after forgetting one too
many logins, and it genuinely does remember everything perfectly.
The circular twist is what makes the excuse land. The vault that was
supposed to end the forgetting has become the one door I cannot open,
because opening it needs the single password I never wrote down
anywhere else. That login moment is painfully familiar: cursor
blinking in the master-password box, every other credential sitting
safely on the other side of it, close enough to picture and
completely out of reach. The line keeps the setup smug and the
payoff sheepish, so the failure feels personal rather than generic,
and the whole confession fits in a single short sentence.
"""

import os
from pathlib import Path

LINE = "My password manager remembers it perfectly; unfortunately, it is asking me for its password."


def main() -> None:
    # Guard the 140-character bounty limit before writing anything.
    assert len(LINE) <= 140, f"line too long: {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
