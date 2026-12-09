# 2026-11-09: CTagManager's two rewritten functions as equivalent (#73)

**Done:** `CTagManager::ShutdownForRestart` (49cc60) and `CTagManager::UpdateNumTagged` (49cde0) are recorded with
`--equivalent`. Both already had source in `tag.cpp` that differed only where the crack reassembled them (three nops for
cl's `lea ecx, [ecx]` padding, and `38 d3` for cl's `3a da`), but neither had been recorded, and ShutdownForRestart was
still under `NONMATCHING`.

**Left:** `sub_49D1E0` to `sub_49D210` in #73, as before.
