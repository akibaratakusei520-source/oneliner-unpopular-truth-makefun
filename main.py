"""One Sentence, One Unpopular Truth — make.fun entry.

Writes exactly one sentence to /output/entry.txt.
"""

import os

ENTRY = "Most meetings exist so nobody has to be the one to decide."


def main() -> None:
    # Gate the entry the same way the scorer does: 1-200 chars, one sentence.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
