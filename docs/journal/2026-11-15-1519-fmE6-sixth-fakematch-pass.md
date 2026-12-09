# fmE6: sixth FAKEMATCH pass (newest rules: #2636-#2651, #2640's location lists)

- **Closed #2437.** CPed::ProcessEntityCollision (5e2530) matches on current main with Android's two divisions,
  `vecNormal.x = -m_vecMoveSpeed.x / mag2d;`, which is the form libGTASA's columns give for line 4017. The reciprocal
  local is gone. The issue's 4 bytes (the slope branch's Sqrt loads) disappeared with header changes since 2026-11-14,
  so no new rule was needed. Adding the DWARF's `fHitGround = 0.0f` / `mag2d = 0.0f` initialisers (const 0 from their
  declarations in libGTASA's location lists) changes nothing either way. #2514's fOldZ at the same site still swaps the
  two slots in every combination (16 tried).
- **#2216 backed (asked the maintainer to close).** libGTASA's location lists have StickAlphaOffset and StickBetaOffset
  at `constu 0` from +0x4a of Process_AimWeapon. r15c compiles of Android's Camera.cpp give that only with both declared
  `= 0.0f`. So the tagged zero is the original's declaration. PC takes only StickAlphaOffset's: with both it's 1666
  bytes off. Symptom 2026-11-15-1519-*.
- **#2269 narrowed.** FireSniper's bFiredByPlayer is a single `const_value (0)` in libGTASA, while Android's text gives
  `constu 0` then `constu 1`. So mobile never sets it, and a reader anywhere (the ten code-less lines 2431-2440, or the
  tagged arms on one line) leaves no rows.
- **Ruled out with r15c:** #2403 (any VecTarget initialiser gives no location), #2514's fOldZ (no location either way).
- **Retried on 2eee4f6f6, unchanged:**
  - #2429: 13 bytes. `float Turn = (-OrientationDiff);` matches, but that bracket isn't backed;
  - #2055: 58 bytes;
  - #2011: 4 and 20 bytes;
  - #1622: 4 bytes;
  - #2264: 1 byte. libGTASA's 2239:15 also rules out the reference local;
  - #2335: 4 bytes;
  - #1985: 9 bytes;
  - #2524: 1736 bytes;
  - #2536: 2667 bytes. PlaceCouple is refused before it's scored;
  - #2397: 10 and 10 bytes;
  - #2396 (CDoor::Process): 204 bytes. It's #2623's kill set: the `m_nDoorState` store through `this` forces the reload;
  - #1162: every GetMatrix subset still off;
  - #1164: 4 bytes;
  - #2012: 4 bytes;
  - #2038: 4 bytes;
  - #2116: 16 bytes;
  - #2302: 19 bytes;
  - #628: 3 bytes;
  - #798: 771 bytes;
  - #2165: 319 bytes;
  - #2529: 3584 bytes.
- **Read only, no new evidence:**
  - #2647: col41's own issue, two hours old;
  - #2637, #2611: PC-only, no Steam pair, no rows;
  - #2631: the DWARF lists no local in rows 4740-4749;
  - #2625: libGTASA's [6 7 62] on 3884 fits Android's `!(... & ...)` exactly, so there's no macro;
  - #2303: the comparison at 1247:8 sits at the car block's own depth, so there's no `if (1)` level (#2650);
  - #1223: CamManCam's DWARF has no heightOffset-like local;
  - #2356: mobile's ProcessAnimGroups is another revision;
  - #2197: mobile declares the offsets `= 0.0f` in the sprite block, which doesn't speak to PC's top placement.
- **Skipped:** claims or replies within 6 hours (#2598, #2610, #2103, #2331, #2515, #1067, #2387), count-only and pad tags,
  RW (rwcol3), and #2181, which has been retried at length.

Helpers (~/.cache/gtasa-pc/helpers/fmE6/; paths point at .wt/fmE6):
- initscan.py lists libGTASA locals whose location starts with a constant;
- fmscan.py runs it over every FAKEMATCH-tagged matched function and flags names our text declares without an
  initialiser (output in fmscan.out; mostly loop counters, so check each with an r15c compile);
- ccv.sh compiles a copy of an Android file with r15c;
- vgen.py is a text-replacement variant runner for one function;
- specrun.py runs fmE3's spec files.
