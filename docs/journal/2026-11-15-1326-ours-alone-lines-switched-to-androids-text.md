# 2026-11-15: every game unit's "ours alone" lines checked, 165 switched to Android's text

**Done:** ran `tools/line-diff.py`'s analysis over all 16,927 game functions in `config/matched` (8,291 have rows in
libGTASA) and collected the 7,549 hunks it reports as "ours alone": lines where our text differs from both the original's
rows and Android's. Where Android's own diff is clean on the same original lines (its text there gives the original's
rows) and our line pairs with one Android statement, Android's line was put in place of ours and the whole unit run with
`try-func.py`; 188 of 654 such candidates kept every function's bytes. 156 of them are in this branch, along with nine
multi-line ones done by hand:

- enum and constant names Android has where we had literals (furniture ids in the Interior*.cpp files, stat ids in
  Wanted.cpp and gangwars.cpp, POPCYCLE_TYPEGROUPS, TTYPE_NUMBEROFTHEM, AREA_MAIN_MAP, CPedGroupMembership::LEADER...);
- getters where we read members, and the other way round, as Android writes them (`GetMatrix()` for `*m_pMat`,
  `GetWeaponState()`, `GetVehicleColour()`, `m_SoundReference`, `m_nModelIndex`, `GetTimeInMilliseconds()`);
- forms: `else if` and nested ifs where the rows put the tests on separate lines (AEWeaponAudioEntity, TaskSecondary,
  garages, ShotInfo, AEScriptAudioEntity, Object), `+=` for `x = C + x`, operand orders, Android's if/else for
  ternaries (PopCycle, ProcessDummyVehicleEngine), Android's order of two stores (Coronas, PointLights), its for loop in
  BlendAnimation, and `*= (...)` in DoBurstAndSoftGroundRatios.

Every changed function was diffed again: their ours-alone hunks went from 451 to 266 and none grew.
The full list, with a verdict for every hunk, is in `~/.cache/gtasa-pc/nearmiss/ours-alone.txt`.

**Learned:**

- Most ours-alone hunks aren't form departures: 2,740 are in functions whose PC code differs from mobile (similarity under
  0.9, so the rows don't pair), and 2,433 are where Android's text misses the rows too.
- A `merge` hunk where both texts have the same two statements is clang combining or ordering a store pair, not a
  departure: substituting Android's two lines there duplicates a store, and cl deletes the dead one, so it "matches".
  Such substitutions have to be checked for duplicated statements.
- 171 Android lines don't match on PC. Most change what cl emits on purpose (test order in `||`, operand order, `else if`
  against `if` after a non-returning arm, ternary against if), so PC's bytes say PC's source had our form; several are
  mispaired lines. None was a new untagged workaround: the clear ones (1745's brackets, 3935's `== true`, train's
  WheelHeight) carry FAKEMATCH #2302, #1691 and #2503 already. PC keeps the precedence bug `x & 0xf == 0` in 662370.
- `5f3880`/`5f3970`'s brackets are flagged only because the original's products are tight (`fRadius*fRadius`); #2579's
  audit already shows the bracket is backed.
- `CPopCycle::Update`'s second arm needs `>= 20`; Android's `> 19` is another compare.

**Decided:** no FAKEMATCH issue: the one untagged workaround found (6a47f0) has a backed form that matches. Sprite's
`CalcScreenCoors` also matches with Android's `*= 70.0f / GetFOV()`, but PC's function has no null checks and the rows
pair worse with it, so it's left.

**Next:** 174 Android-clean multi-line statements and 177 structural hunks weren't tested automatically; 284 Android
lines don't compile here (Android-only names), some of which are renames worth a look.
