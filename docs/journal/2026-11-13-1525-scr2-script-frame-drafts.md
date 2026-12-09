# scr2: the script drafts and two WaterLevel frame drafts (2026-11-13)

Targets from the coordinator: the script drafts left after #2267 and the "slots" rows of nearmiss/triage.txt. Three
match; two more are narrowed down.

- **466de0 CRunningScript::ProcessCommands100To199 matches**: GET_CHAR_COORDINATES and GET_CAR_COORDINATES copy the
  position out as integers (`ScriptParams[0] = *(Int32 *)&TempCoors.x;`), with Android's if/else. The triage note said
  the original copies once after the join; that's what cl does with the integer form, and its frame was already the
  original's. Extended symptom 2026-11-08-0323.
- **47d210 ProcessCommands400To499 matches**: GET_OBJECT_COORDINATES as Android's `TempCoors = pObj->GetPosition();` with
  integer copies (the draft had a const reference and three int locals), plus Android's NewX, NewY, NewZ order in
  SET_OBJECT_COORDINATES (the draft read NewZ first, chasing registers).
- **6e7ef0 CWaterLevel::AddWaterLevelQuad matches**: `OfMin = 0, OfMax = 0` at their declaration, ahead of the MinY
  expression. Symptom 2026-11-13-1525.
- **48b590 ProcessCommands1200To1299**: `frame-model.py original` put temp_float at two offsets (1209's zero with
  LatestCmpFlagResult/NewX, 1235's with NewZ). varlog over renames: 1209's zero held in NewX gives every small slot the
  original's, and try-func agrees: the frame is the original's now and only 1289's squaring (2 bytes) is left. It needs
  9 more symbol numbers ahead of x's split member (`commute` hashes 103.fcb0 against 103.1270; 9 unused valued ints flip
  it). Static pool getters move nothing; Android's eight compare if/elses move x by -32 at once (a pool boundary).
- **48a320 ProcessCommands1100To1199**: the original subtracts straight from GetCoors's returned temporary (Android's
  form), but cl refuses operator- there (early=14 against 11 for a named local, weighted=200 against inlT 74). Open.
- **6ea260 RenderWakeSegment**: the original packs the Min inlines' temporaries before fTexVA..fTexVD; no +/-1
  reference change, pair of them, or added live pair reproduces it. Open.
- **469390 ProcessCommands200To299**: only looked at (the STORE_CAR_CHAR_IS_IN ebx/ebp swap); unchanged.

Helpers in this worktree's build/s2/ (lc.sh, varlog.py, var.py with NM=1 for /DNONMATCHING, probe.py for commute
hashes, refsearch.py for paired reference edits, sd.py for diffs without relocations).
