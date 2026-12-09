# Count-fragile functions follow their string literals' symbol numbers mod 64

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** the other pad-tuned functions behave as `Process_DW_CamManCam` does (2026-11-12-1240): each keeps the
original's registers only while a symbol's number mod 64 is in a range, and inserting N declarations at the top of the
unit moves it by N (period 64). But the critical symbol isn't a global: it is a **string literal** first used in the
function, so declarations anywhere ahead of that statement (even unused locals earlier in the same function) move it
and nothing after it does. Measured with `int zzPad<k>;` bisection inside the body; hoisting the literal into a
declaration near the top of the file made the in-body insertions harmless and moved the bad window, which confirms it.
- `CEventHandler::ComputePotentialPedCollideResponse` (4c2610, #1157): `"CompPotPedCollResp"` (the
  `CTaskComplexPartnerShove` line). 9 buckets of 64 swap its two task pointer loads; everything else matches. With the
  28-declaration pad it had 7 symbols of room up and 47 down; with no pad, 35 up and 19 down.
- `cHandlingDataMgr::LoadHandlingData` (5bd830, Init_overlay.cpp, #1600's pad): `"DATA"` in its first
  `CFileMgr::SetDir("DATA")` (the first `"DATA"` of the file). Bad at +22 and +24..+29 (+23 matched); with the
  33-declaration pad, 21 up and 34 down. Without the pad it would have 1 down, so the pad stays. `CStreaming::ReadIniFile`
  (5bccd0), which the pad was added for, matches at every count now.
- `CStats::ConstructStatLine` (55a780, #1259's pad): several literals at once, at least `"ST_PR14"` (in its own body)
  and `"%.2f %s"`/`"ST_MILE"` (in the inlined `BuildStatLine`), plus something ahead of the stat arrays. Only 25 of 64
  counts match, scattered (0-1, 7, 9, 14, 19, 23, 25-26, 28-31, 33-35, 41, 44, 50-53, 56-58), so 1 up and 0 down with the
  2-declaration pad; inserting one declaration right before the function breaks it. `FindCriminalRatingString` (55a210),
  which #1259 is named after, matches at every count now.
- `ComputePedCollisionWithPlayerResponse` (4be7d0, #1233) doesn't depend on the count at all (0-64 all match): its
  FAKEMATCH is the EH state count, not this.

**Try:** a literal can't be moved to a "natural" place: it is born where the code uses it. So size the pad (or drop it)
to put the bucket mid-range, from a 0-64 sweep at line 1 of the unit (`/home/owner/.cache/gtasa-pc/helpers/cntfrag/`,
nsweep.py; nbisect.py/nbody.py find the symbol). EventHandler.cpp's pad is gone (35/19 room). A scattered set like
ConstructStatLine's means several literals; no count gives it more than ~2 either way, so expect to keep re-tuning it.
