# f58: CHud::DrawRadar matches (FAKEMATCH #2776)

58a330 went from 12 masked (59 bytes) to a match. Its last difference was scheduling. A logging compile
(`/d2Fg`, sched lines) showed that the disc block's four quarters form three regions. The second quarter's `CRGBA`
pushes landed at region 2's start, two nodes past where the original's do. The fourth quarter's first loads sat at the
end of region 2, apart from their pushes in region 3.

I swept bracket counts on a grid: k1 in the first quarter (ahead of cut 1) and k3 in the third (inside region 2).
k1 = 3 fixed the second quarter. k3 = 4 left the fourth quarter one push off, and one more bracket in region 2
(third quarter, or the second quarter's right/bottom, past cut 1) gave 0. Region 2 needs exactly five extra nodes: six
and seven fail. Brackets in the fourth quarter change nothing. The kept set is the most regular one with eight brackets:
`(HUD_X(94.0f) * 0.5f)` and `(HUD_Y(76.0f) * 0.5f)` in quarters 1-3, plus the whole left in quarters 1 and 3. A
ten-bracket set (the half sizes in all four quarters) also matches, but the rule is the smallest pad.

Android's DrawRadar is the touch widget's, so nothing backs the PC disc geometry. The brackets and wl13b's two invented
forms (the split roll angle and the thumb's y written twice) are tagged under #2776. Scripts are in
.wt/f58/build/f58/ (gen.py, cands.py, v3.py-v5.py over helpers/w13b/rv.py).

Checks: `build.py` ends in `matches`. try-func over hud.cpp and `--all` both report 0 failed. `--nonmatching` links.
check-relocation shows only the 15 known bytes.
