# 2026-11-14: x8g, getters and C2 nodes in seven drafts (X5-X8)

**Done**
- Read seven drafts against the original's DWARF (`../gtasa-android/tools/locals.py`) and line table (`tools/line-diff.py`,
  with `tools/line-diff-fixup.py` where Android's file needs a prelude), looking for getters the original called and
  nodes ours lacks. Each draft's comment has the details.
- Matched `CCover::Update` (6997e0, #269): the DWARF inlines `CMaths::Floor` at the sector scan's four clamps, where the
  draft called the C library's `floor`. Floor's unbracketed return opens the pool of C2 temporaries that every earlier
  count probe stood in for (symptom 2026-11-14-1108).
- No byte change, but the original's text now: `LookForTarget` (627600) calls `GetHealth()` for the ped's health test,
  as the DWARF inlines it, and writes the second switch's anims as if/else, as the rows show. `SetupSuspensionLines`
  (6cf1a0) copies the matrix with `RwMatrixCopy` (one column at the statement's start).
- Measured, no fix: 71e5d0's face tests as Android's `!=` chain match libGTASA's rows exactly but compile to `cmp`
  where the PC original has `xor` (155 masked against 13). 5ea220 with the original's text and four spellings of `d`
  stays at 15 or more bytes. 6feda0's DWARF has no inlined call at all, so X8's getter has nothing to come from. 5f1fa0's
  line table pairs line for line with ours.

**Learned**
- Before probing a temporary count, check the DWARF for a `CMaths::` inline where the draft calls the C library: the
  inline's pool is the count. For a loop's temporaries the call can be after the loop.
- Under `source ~/.cache/gtasa-pc/devenv.env`, `$PWD` is the main checkout's (devenv.env exports it): use absolute
  paths for `--out` and the like.

**Next**
- 71e5d0: find the PC spelling or type of the face tests that compiles to `xor` and keeps `!=`'s single comparison.
