# padcheck: the in-function count pads checked against libGTASA

Branch `game-pad-check-zsrv`. After #2765 (426ef0's count pad replaced by two DWARF-backed forms), every in-function
count pad on main tagged FAKEMATCH (unused or dummy locals, dead temporaries, dead flag blocks) was read against
libGTASA's DWARF locals and line-table columns, for the same two kinds of form: a local Android leaves unset (or doesn't
declare) that the DWARF shows live, and a counter whose name the `++` column gives.

## Result: no pad removed or shrunk

- **Heli::ProcessControl (6c7050, #2518):** the pad stays, but the search light's two sums are now written in the
  operand order libGTASA's columns give (lines 277/278: `=` 19, `*` 42, `+` 51, `*` 74, `-` 82, which is
  `m_OldSearchLightX[1] * Interp + m_OldSearchLightX[2] * (1.0f - Interp)`). That form needs no tag. cl gives the same
  bytes for either order, so the pad is still needed: 5 masked instructions with 0 to 4 incremented locals, 5 with 1 to
  8 valued ones.
- **Process_DW_BirdyCam (51b850, #2756):** the DWARF has a `distToAcceptLampPostsBirdy` local (18135, no location;
  Android makes it a static 0.9f, and PC compares against a literal 0.9). As a plain `float ... = 0.9f;` local read by
  the four up.z tests, it replaces one pad local, but only when it's declared ahead of curTime (3 pads: 0 masked). At
  its DWARF place after the statics, or inside the lamp block, it does nothing (48). Matching would need an invented
  position, so I didn't apply it.
- **Bike::ProcessControl (6b9250, #2345):** Android's unset `float fMoveSpeedMag;` (2387, no location) changes nothing.
  With the 7 ints it's 0; with 6 ints it's 2 masked; with 5 ints, 6; alone, 6. A local nothing references takes no C2
  number.
- **SteerAIHeliTowardsTargetCoors (42a630, #2518):** the DWARF locals are the text's. Without the pad it's 2 masked, and
  turning either factor's subtraction round (or both) gives 2 to 8.
- **Everywhere else** the DWARF locals with a location are the text's own, or belong to an inlined helper
  (`GetRandomNumberInRange`'s num, RwIm3D macros' tempV3d, the task helpers' pTask), or are Android-only. Rope's
  `bCheckController` is touch-interface code. libGTASA's TestSphereTriangle is another algorithm. 427740's adjacency
  increment (6122:7, 2 tabs) is `Link++`, which is already the text's counter. There's no DWARF for 53fa70 (PC-only) or
  4caea0 (D3D9). The PedGroup declaration pad (#2719) and header pads were left alone.

Per-pad record: `~/.cache/gtasa-pc/nearmiss/pad-check.txt`. Scratch: `.wt/padcheck/build/pc/` (scr.py/scr2.py screen a
function's DWARF locals against our body; vr.py plus the v_*.py files score variants with rank-drafts).
