# Pair a line's rows by code offset: an inversion is operand order, and an operator nearer the start than the left operand's shortest spelling puts the operands the other way round

Family: order

**Symptom:** a function's exact r15c splice is byte-identical to libGTASA, but on some line the rows sit at other
columns than libGTASA's. Most such lines are spacing or a name of another length, and nothing in the bytes says which
lines are an operand order instead.

**Try:** the bytes are equal, so the rows pair one to one by code offset. Compare the pairs, not the two sets of
columns. Two tests prove an order:

- **An inversion.** Two rows of one line whose columns come in the other order in libGTASA can't come from spacing or
  a name's length, only from the operands' order. `CQuaternion::Set` (59c600) has `vldr s0, [r4]` at 83:12 and the
  `vmul` at 83:14: the member is loaded at :12, left of the multiply. Ours was `x = fSinRotation * pVec->x;`, which puts
  the load right of the `*`. `\tx = pVec->x * fSinRotation;` puts the `=` at :4, `x` at :12 and `*` at :14, as
  libGTASA has them (Quaternion.cpp:160-162, three lines).
- **lds21's rule (#4000), made exact by opx.** If libGTASA's operator sits fewer columns into the expression than the
  shortest spelling of our left operand (no whitespace, no `Class::`) plus 2 columns of slack, ours can't be the order.
  `CBike::SetUpWheelColModel` (6b67e0) has the `vmul` by the 0.5f constant at 4901:38 and 4915:38, four columns into the
  `Set(` argument that starts at :34 (`\tpColData->m_pSphereArray[0].Set(`, the load at :12 and the call at :30). Only
  `0.5f*` reaches :38; `pModelInfo->m_wheelScale * 0.5f` puts it near :59. All eight calls in Bike.cpp and
  Automobile.cpp became `0.5f * pModelInfo->m_wheelScale(Rear)` (and later the accessor, below), and the splice's `*` at
  :39 is the space after `0.5f`. `CCarCtrl::FindIntersection2Lines` (4226f0) has the `vadd` at 8885:23 and the `vmul` at
  :31, 8 columns after it. That fits `Center1X + Dir1X * AlongLine` (`*` at :31), and the 9-character `AlongLine` can't
  stand before it.

cl 13 gave the same bytes for every swap tried: `+` and `*` of floats, `|` with a shift, `==` with a constant, a
relational flip (`a - f() < 3.0f` to `3.0f > a - f()`) and two swaps in one sum of products. opo's rule still decides
which operand cl 13 evaluates first, and none of these hit a rank tie.

opx's filter (`~/.cache/gtasa-pc/fm/opx/kit/opxscan.py`, over rsw12's #3991 sweep) moves our columns through each
candidate rewrite of a line: one commutative swap, a relational flip, two swaps, a bracket added or dropped. A candidate
fits when every pair lands on libGTASA's column at one constant offset. It keeps a line only when exactly one candidate
fits, at the original's indentation, and ours is ruled out by an inversion or by the rule above. Over 9,348 lines with
row pairs it found 11 PROVEN, 27 by the rule and 43 relational flips; 203 lines are FIT-AMBIG, where a length change
also explains ours and a second anchor (a load column, the operand's own row) is needed. opx's #4020 changed the 50
statements it landed, among them carctrl.cpp:707-708 (FindIntersection2Lines) and
Quaternion.cpp:160-162 above. A per-line constant offset is spacing, and a line that more than one form fits stays as it
is. The off-pin fits (Matrix.cpp's RotateX/RotateZ at +28, birds.cpp at +16) and the FIT-AMBIG lines are leads in
`~/.cache/gtasa-pc/fm/opx/filter-out.txt`.

The same pairing settles a `!` against `== 0`
([11-24-0257](2026-11-24-0257-clang-puts-a-not-tests-compare-at-the-calls-column-and-an-equals-zero-tests-compare-at-the-equals.md)).

Since then the eight wheel-scale calls have become `0.5f*pModelInfo->GetWheelScale(...)`, the accessor the rows ask
for and the spacing that puts the `*` on :38 (lds23, #4048, in
[the getter file](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)).
opx2 (#4037) settled the off-pin fits and some FIT-AMBIG lines with a second anchor
([11-24-0551](2026-11-24-0551-a-row-after-the-swapped-expression-bounds-the-right-operands-room-a-relational-flip-can-change-clangs-bytes-and-a-large-constant-offset-is-a-second-statement-or-a-chained-assignment.md)).
Pair by code offset, never by index: aud42 (#4047) found aud41's `rowtab.py`, `coltab.py` and `basechk.py`, which zip
the two row lists by position, misaligned in 23 of 141 functions, wherever the row counts differ. Its `pairtab.py` and
`coltab2.py` (`~/.cache/gtasa-pc/fm/aud42/`) pair by offset.

**An operator's row left of its operand's first row is an order, even with the line's indentation unknown (lds24,
#4051).** lds24 settled opx2's leftover leads with exact splices, with the same bytes:

- `CAEGlobalWeaponAudioEntity::ProjectileFire` (4df060) has the `*`'s rows at AEGlobalWeaponAudioEntity.cpp:138:43
  and the array's load at :45, so the constant comes first: `1.25f * gfRocketFrequencyVariations[...]`
  (AEGlobalWeaponAudioEntity.cpp:98). The landed rows sit at one offset, +28, which is the continuation line's own
  indentation.
- `CAEWeatherAudioEntity::AddAudioEvent` (506800) multiplies at 639:68, left of the `Log10` argument's first row at
  :84. r15c puts the argument's `+ 0.25` add at the argument's first column, whichever way the add is written, so that
  row marks where the argument starts. Only `20.0f * CMaths::Log10(...)` puts the `*` there
  (AEWeatherAudioEntity.cpp:484).
- `CPostEffects::SpeedFX` (7030a0) converts `shift` at 6393:26, left of the `*` at :36 and the `fFrontBufferU2` load
  at :45, so `shift` comes first: `shift * ms_imf.fFrontBufferU2 / fShiftTweak` (PostEffects.cpp:1689-1690, with the
  DWARF's `fShiftTweak`, in
  [the DWARF locals file](2026-11-24-0257-a-dwarf-local-our-text-lacks-goes-at-its-dies-scope-and-androids-assigned-form-of-it-often-gives-a-range-libgtasa-lacks-where-an-unused-declaration-doesnt.md)).
  The `*`, the load and the `/` land at one offset, +12, and the conversion at +8. No spelling lds24 tried closed that
  gap of 4 columns.

**A constant offset over a whole line can be a statement's prefix, not spacing.** In
`CPed::WorkOutHeadingForMovingFirstPerson` (5e1a00), every row of our `return CGeneral::LimitRadianAngle(...);` was
+10 from libGTASA's (Ped.cpp:2458 :19, :61, :80), which is `CurrentHeading = ` against `return `. libGTASA has no
local DIE for it, and the parameter `CurrentHeading`'s location list is the same either way. So it's an assignment to
the parameter and then `return CurrentHeading;`, whose rows match exactly (Ped.cpp:1064-1066).
