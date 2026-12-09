# 2026-11-16: AddAudioEvent matches with one case's `return;` (rsplit)

**Done** (#120):

- `CAEFrontendAudioEntity::AddAudioEvent` (4dd4a0, 6400 bytes) matches. It was a draft 0xc2 bytes longer: the zero the
  original keeps in ebx was dropped, so ours zeroed eax and pushed immediates. The fix is `return;` in place of the
  `break;` that ends the LOADING_TUNE_START case. Tagged FAKEMATCH #2830, since Android has `break;` and libGTASA's rows
  can't tell the two apart. VC10 compiles both texts to the same code (Steam's but for the one re-release constant), so
  Steam doesn't choose.

**Learned** (the new symptom file):

- #2829's lever (a shared return split per edge) was the starting point, but what moved this function was the case's
  own exit. With `break;` the block list before colouring has a join block at that `break`'s line after the last case.
  With `return;` that case's block stays in place and the function gets a separate return block. Then a weight-5 piece of
  the zero, cut away from the three cases whose constants take ebx, gets ebx.
- Only that one case works: `return;` everywhere, everywhere but the three constant cases, or in the RESPRAY or
  TIMER_COUNT case alone doesn't.
- A per-site sweep over the drafts didn't move anything else. Each `return;` became a `goto` to the end, each `break;` a
  return, each `VAR = x; break;` a `return x;`, and in the bool drafts every return went through one `bail:`. 4c4570 got
  2 lines closer with one found block's return as a goto (84 against 86), not enough to keep. The break-to-return wins
  in 42de80 and 6513a0 skip code after the loop or switch, so they aren't the same function. Table:
  `~/.cache/gtasa-pc/nearmiss/rsplit.txt`.

Scratch tools: `.wt/rsplit/build/rs/` (fv.py runs a variant through try-func and counts lines with nd.py; sweep.py,
sweep2.py and sweep3.py are the per-site exit sweeps; lc.py logging-compiles a variant).
