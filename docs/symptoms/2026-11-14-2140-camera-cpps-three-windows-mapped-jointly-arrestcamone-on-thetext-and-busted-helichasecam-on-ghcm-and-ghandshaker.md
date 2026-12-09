# Camera.cpp's three count-fragile functions, mapped jointly: ArrestCamOne on TheText and BUSTED, HeliChaseCam on gHCM and gHandShaker

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** after a header change, one of `CCam::ProcessArrestCamOne` (518500), `Process_DW_HeliChaseCam` (51a740) and
`Process_DW_CamManCam` (51b120) flips, and a single symbol's window (as earlier notes give them) doesn't explain it.
Two of the three depend on two symbols together. Measured on 5eca68be6 with pads at three places in Camera.cpp: ahead of
`text.h` (moves everything), and in the top-of-file block (moves `gHCM` and the `"BUSTED"` literal only). That is 4,096
compiles. The windows below are numbers mod 64 as `tools/il-dump.py` prints them, and still held on bb0cf1269.
- CamMan: `gHandShaker` (S) at 21-63, nothing else.
- Heli: `gHCM` (H) at 0-2 or 7-19, but only while S is 25 or more. With S at 8-24 the top end is S - 1, and with S at
  0-7 nearly every H matches.
- Arrest: `TheText` (T) and `"BUSTED"` (B) together. T 45-62: B at 0 or 8-62. T 8-44: B at 0 or 45-62. T 63: B at 0 or
  63. T 0: B at 1-63. T 1-7: B at 0 only.

**Try:** read T, S, H and B with il-dump and check them against the map before sweeping. Headers move all four by the
same amount, Camera.cpp's top block moves H and B, and nothing in Camera.cpp moves S, which sits right after the includes
where the DWARF puts it (Camera.cpp:155). On bb0cf1269, B is H - 1, so Arrest and Heli together leave H at 9-19 while T
is 45-62, and at 1 only while T is 8-44. A header change of more than 9 symbols (T 53 to 63) or more than 25 (S past 63)
can't be fixed from inside Camera.cpp. hud.h's `sFilename` (+9) is: T goes to 62, and moving 5 of the top block's
declarations from ahead of `gHCM` to behind it puts H at 17 (all three match).

**Update (hdrpad, 2026-11-15):** the Arrest map above no longer holds on its own. With the PedIntelligence.h, Pool.h and
Camera.h items in, T is 8, B 57 and S 58. 518500 then fails at the T/B pair that the uniform `/FI` sweep on main passes
(main shifted by 12 gives the same T and B). The items move header symbols ahead of T by 4 or 10 instead of 12, so some
earlier symbol counts too. Holding T and that earlier symbol fixed, 518500 follows B alone. A pad just ahead of
`ProcessArrestCamOne`, which moves only B and the function's own locals, matches at +2..+5 and +7 (B at 59-62 or 0).
A pad after the includes, which also moves S and H, gives the same. Moving the top block from ahead of `gHCM` to
behind it moves H by -13 and leaves B. Hoisting `fRangePlayerRadius` and `fCloseNearClipLimit` (Android's place, ahead of
`PLAYERPED_LEVEL_SMOOTHING_CONST_INV`) from line ~9140 into the block moves B by +2. Together they give H 16 and B 59,
and all three match. **Try:** after a header change that isn't a uniform shift, sweep a pad at the edited function itself
(possweep in helpers/hdrpad) before trusting the T/B map.
