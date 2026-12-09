# rank-drafts.py's counts are lower than sd.py's, and --stack can hide a swap

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-15.

Family: tools

**Symptom:** `tools/rank-drafts.py` gives a draft a smaller count than the scratch `sd.py` did (7086b0 13 against 134,
48a320 4 against 114 with `--stack`), or a larger one for a draft shorter than the original (563950 39 against 15).
sd.py left a relocated displacement with a base register unmasked on our side, where the object holds only the addend
(`[ecx + 4]` against the original's `[ecx + 0xc4b7ac]`), decoded switch tables as code, and cut the original at our
code's length. Every matching function counts 0 with rank-drafts.py's masking.

**Try:** Rank by rank-drafts.py's default count. `--stack` masks the slot offsets, and with them a product's two stack
operands swapped (5ea220) or two squares in another order (588050), so it says 0 for drafts that don't match: use it to
see what's left once the frame is set aside, not to call a draft done.
