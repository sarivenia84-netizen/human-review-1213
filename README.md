[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/sarivenia84-netizen/human-review-1213/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/sarivenia84-netizen/human-review-1213/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

# Funniest One-Line Review of Being Human Wins

This is the funniest one-line review of being human wins competition entry. The review captures the humorous and relatable experience of human assembly taking eighteen years and still finding mysterious aches with no corresponding parts, rated at 2 stars.

## main.py

main.py is the entry point program that writes the competition ENTRY_LINE to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the directory if needed. It includes a read-back self-check that verifies the written content exactly matches the expected ENTRY_LINE with a trailing newline, raising a RuntimeError on mismatch. The main() function is wired to write_entry() and prints the canonical path to the output file upon success.

Usage: python3 main.py

To test with a custom output directory, set the MAKEFUN_OUTPUT_DIR environment variable, e.g.:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/humancheck python3 main.py
```

This will write to /tmp/humancheck/entry.txt and print the path for verification.