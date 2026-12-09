# 2026-11-12: drafts off only in branch structure (brt)

**Done**
- Scanned all 251 cl 13 game drafts (try-func `--flags /DNONMATCHING --diff`) and classified each by whether what's left
  is only branch structure: the same instruction sequence with other jump targets, the same basic blocks in another
  order, or an extra/missing copy of a tail. The classifier keeps stack offsets (nd.py drops them), cuts jump tables
  and padding, and separates scheduling-only drafts (same blocks' instructions in another order). Output:
  `/home/owner/.cache/gtasa-pc/nearmiss/branch-only.txt`; scripts in `/home/owner/.cache/gtasa-pc/helpers/brt/`
  (`scan.sh`, `an.py`).
- Branch-only drafts: 4e1180 (targets only), 650bb0 and 63a690 (block order), 5fc4a0, 62e540 and 583b40 (a tail copy);
  all had been claimed in the 6 h before, so only 583b40 (free at 19:20) was taken. 4f2550 and 5d8980 have a branch
  part plus two or three other instructions.
- Matched `CRadar::DisplayThisBlip` (583b40, 82 bytes): Android's `default: return false;` inside the interior switch
  and each group's tests in one `||` (a template sweep of group endings x where the `return false`s go, 300 forms).
- Matched `CAEStreamingChannel::Service` (4f2550, 371 bytes): `m_lastSlot` and the slot local are unsigned (movzx, and
  `read > 0` for the `jbe`), which left only the layout; a flag set by the starved arm and tested before the other arms
  gave the original's layout.
- `IsEnvirinmentMappingSupprted` (5d8980) unchanged at 23 bytes: about 30 layouts of its `return FALSE` tried; a note
  is at the top of its comment.

**Learned**
- docs/symptoms/2026-11-12-1913-arms-after-the-epilogue-are-a-second-test.md
- docs/symptoms/2026-11-12-1943-one-or-test-keeps-a-shared-return-true.md
- nd 0 in abs-gaps.txt doesn't mean branch-only: 5ea220 (nd 0) is a swapped pair of stack operands, which nd.py's
  stack normalisation hides. Classify with stack offsets kept.
- Most "same instructions, different order" drafts are scheduling inside a block, not layout: compare multisets of basic
  blocks, not of instructions, to tell them apart.
- `var.py` in helpers/brt prints bytes plus the classifier's tier and counts, which shows a layout change even when the
  byte count barely moves (4f2550's second member test: 371 bytes either way, 102 -> 30 instructions).

**Next**
- The other branch-only drafts once their claims are 6 h old: 63a690 and 62e540 and 4e1180 (21:05 UTC), 710d50 (21:28),
  5fc4a0 (21:56), 650bb0 (23:00). Try the flag-tested-again form and the default-inside-the-switch + `||` form first.
