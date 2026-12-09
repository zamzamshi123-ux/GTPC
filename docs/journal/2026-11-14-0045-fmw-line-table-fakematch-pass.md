# 2026-11-14: fmw, a FAKEMATCH pass with Android's line table (nothing closed)

## Done

Ran the order-type and loop-form tags through `../gtasa-android/tools/lines.py ... --cols` (V2) and the DWARF
(`tools/locals.py`, `llvm-dwarfdump --name=`). Each result is on its issue, and a line about it in the tag comment.

- **#1893 (RwTextureCreate 7f37c0): the tag is the original's order.** The columns pin each row to its statement
  (the `=` of each assignment, at RW's 8-space body indent): name 1909, mask 1910, raster 1912, `refCount = 1` 1914,
  `filterAddressing = 0` 1916, then the macros. That is fm2's `dnmrcfAF`, the only order matching both copies. Asked
  the maintainer to drop the tag rather than closing it.
- **#2181 (CalcPedRoute 453690): the original has `for`s.** `98:45`/`100:46` are exactly the `++` columns of Android's
  `for (LoopY = ...; LoopY++)`/`for (LoopX = ...; LoopX++)`, and the aDistList clear's step sits at the `<` of
  `for (C = 0; C < 416; ...`. With the `for`s the eight PossiblyAddThisNode sites log 56/57 (inlined) against 74/87;
  pre-increment, declared counters, 60 blank lines, `for (; !Done;)` and a `while` node walk don't move it.
- **#788 (CRope::Render 556800): the original has a `for`.** Its test and step are on header line 1058 (columns of
  `for` and `<`), ahead of the body (1060-1061), not on a trailing `while`. `Int16 C` stops the unrolling but counts
  down (184 bytes); `<= 31` and the Alpha types change nothing (374).
- **#973 (GetLightingFromCol 5447b0): neither the sum nor the header is the tagged form.** The three calls are one flat
  `R + G + B` (columns 29/76/125, no inner brackets), and the DWARF declares Red, Green, Blue at TimeCycle.h 313-315 in
  a header whose every colour triplet goes R, G, B. The getters read the same members on both platforms.
- **#2193 (PlayerControlFighter 687530, CTaskSimpleSwim::ProcessControlInput 688a90): getters.** Every load of
  m_pPedIntelligence (0x440), m_pEntLockOnTarget (0x720) and m_pPlayerData (0x444) sits on a Ped.h getter line
  (1104, 939, 1101), none on a TaskPlayer.cpp line.
- Looked at without a result (no claim): #2237 (a register copy leaves no row), #2244 (Android's corner tests differ),
  #1082 (the switch's column fits neither form cleanly), #1751's UsePairedAttractor (the NULL rides on the call's
  row), the DiCo brackets of #1766 (the divide is hoisted into the `if`'s row), #2264 (see Learned).

## Learned

- Column arithmetic settles a lot: with the indent known from a plain statement, a row's column is the `=` of an
  assignment, the member name of a member read or call, the first operand of a compare (an `if`'s branch sits on its
  `(`), the keyword of a loop test and the `++` of a `for` increment. A strength-reduced step lands on the `<`.
  Extra brackets shift every later column by one, so a long expression on one line shows whether it had any.
- A statement whose store clang merges (`strd` of two members) takes the LATER statement's row; the constant it stores
  may keep the earlier row (RwTextureCreate's `movs r2, #1` on 1914).
- #2264: the original's `int index = m_iProgress;` (2238:15) and the declared-then-assigned `vec_to_current` (2244 decl,
  2246 assignment, 2247 z, 2248 Normalise) are our form, and the GO_TO_POINT test returns early (both ifs at one tab).
  The clamp's m_pPointRoute load at `2239:15` fits a one-character operator (`>` or `<`), not `>=`; `index > GetSize() - 1`
  changes code (12 bytes), `<` with an empty arm is the known 1 byte.

## Next

- #2181: with the `for`s fixed by the line table, look for what lowered the eight call blocks' frequency: the
  original's search loop sits deeper (`189:5`, `191:10`, `228:9`, `232:16`) than Android's text implies.
- #788: something other than the loop form stopped the unrolling.
- Helpers: `/home/owner/.cache/gtasa-pc/helpers/fmw/` (lc.sh, lcvar.py, varm.py repointed; v/v2181.py, v788.py,
  v2264.py).
