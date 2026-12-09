# cat-review-101bca70: Your Cat's One-Line Review of Your Life Choices.
# This program writes exactly one line to /output/entry.txt, where the
# gate reads it. The line is the review a cat would write about its
# human's life choices, in the cat's own voice.
import os
import sys
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The review: a two-star verdict from a cat that watches its human work
# all day to afford food it refuses, then brag about a promotion that
# buys neither sunbeam nor nap. Career, hours and money, all judged by
# feline priorities: the food is wrong, the promotion is useless, and
# the only currencies that matter are a sunbeam and a nap.
ENTRY = "Two stars: he works all day to afford food I refuse, then brags about a promotion that buys neither sunbeam nor nap."

if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
    print("entry must be 1-199 non-blank characters", file=sys.stderr)
    sys.exit(1)

# No trailing newline: the file is exactly the one line.
# Rewritten fresh in the post-open session (bounty opened 9 Dec 2026 07:45 WIB).
out = Path(OUTPUT_DIR)
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(f'wrote "{ENTRY}" ({len(ENTRY)} chars) to {out / "entry.txt"}')
