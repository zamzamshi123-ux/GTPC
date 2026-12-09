# Pair a local with a differently named DWARF local by declaration line, block, type and the use rows' columns, and rename only where one candidate is left

Family: locals

**Symptom:** a function has a local the DWARF lacks, and the DWARF has a local our text lacks. That may be one
variable under two names. But a name match can't pair them, and pairing by order alone can pick another statement's
local ([11-22-1330](2026-11-22-1330-several-dwarf-locals-can-share-a-name-so-pair-a-local-with-the-die-at-its-declaration-line-before-taking-its-type.md)).

**Try:** pair them on four things, and rename only where exactly one candidate passes all four (ren, #3920). Then
check each pair's role in the location lists, as the end of this file says: ren's own pairings got one pair wrong
without that check.

1. **The declaration line.** Map our declaration line through a fresh line-diff table (cov's csweep kit, run on the
   current tree) and look for a DIE with that `decl_line`, or the only one in the window between the neighbouring
   mapped rows.
2. **The block.** The DIE's lexical block has to be ours, or one the local could move to.
3. **The type.** It has to be the same underlying kind. `bool` against `bool8` (`unsigned char`), `int32` against
   `uint32` and `uint8 *` against `void *` are tyc's platform-type cases, not renames.
4. **The use rows' columns.** Where a column follows the name, the length difference has to show. In
   `CTaskComplexFacial::CreateNextSubTask` (690dc0), row 500 is `new CTaskSimpleFacial(requestId, ...)`, and its
   second column (:43) sits two further right than `request` gives. In `CVehicle::CanBeDeleted` (6d1180), row 1349
   moves 13 further right with each use of the counter, `passenger_loop` against `i`. In
   `CalculateFadingAtomicAlpha` (732500), row 856 has the compare at :6 and the constant's load at :22. The 16
   characters between them are `lodDistUnscaled `. A one-letter name against another (CHeli's `i` and `C`) shows
   nothing, so the declaration line has to carry it.

ren renamed 29 locals in 20 functions across 14 files this way. Every whole-file try-func gave the same bytes, and the
symbol counts didn't change (cwprobe kept every fragile window). That fits
[11-20-1050](2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md):
a rename is free unless the new name hides a member or global. Five counters went to function level, where their DIEs
are (`CanBeDeleted`'s `passenger_loop`, `EditCodesForControls`' `Key` and `FunctionKeyCheck`, `CShinyTexts::Render`'s
`CurrentText`, `CPlaneTrail::Init`'s `Point`). Two types were respelt to the DIE's (CHeli's first `C` as `Int32`,
`FunctionKeyCheck` as `int`). `CFormation::FindCoverPoints` (69b860) took three renames, `Points`, `Coors` and
`Temp`. Rows 968, 992 and 997 fit their lengths, and ObjPos's declaration maps to 992 exactly. The pairing table is in
`~/.cache/gtasa-pc/fm/ren-result.txt`, and the kit (`rpair.py`, `rcand.py`, `doren.py`) is in
`~/.cache/gtasa-pc/fm/ren/kit/`.

Skip these:

- **Mobile bodies.** About 45 of the 117 functions had no row table, because ours doesn't compile in Android's file.
  Others had touch, widget or rewritten blocks in the DWARF.
- **Different underlying types**, as above.
- **Different roles.** One local of ours can hold what two DWARF locals hold (`PedCreationDistMultiplier`'s `Mult`
  against `Speed`/`Result`). A name can say a size where ours holds an index (`LoadSplashes`' `lastChoice` against
  `sizeOfChoicesArray`).

Check the role even when the four checks above agree, and read it from the DWARF, not Android's text: a located DIE's
register range names a local's role, which beats Android's text. dpos (#3925) doubted ren's
`CAEAudioHardware::AllocateChannels` (5b9340) pairing, `ChannelsInUse` to libGTASA's `ChannelsAllocated` (DWARF 298,
AudioEngineInit_overlay.cpp:51), because in Android's mobile body that local is `int ChannelsAllocated = -1;`, the
function's return value. dpos2 (#3929) resolved it: the DIE's location list puts `ChannelsAllocated` in R2 over
[46cf4c,46cf56) and [46cf60,46cf66), and R2 is what row 307:27's `ldrh r2, [r3, #76]!` (46cf48) loads, the slot's
element, which is our local's role. The DWARF has no constant range for a `-1`, so that initialiser is Android's own
text. The pairing is backed, and #3929 also moves the declaration to function level, where the DIE is.

**A pair that fits the line, block and type can still be swapped (aud32, #3932).** aud32 re-checked 17 of ren's locals
in 13 functions. Sixteen held, and one pair was the wrong way round. In `CQuaternion::Slerp` (59c300) ren renamed
`fStartWeight` to `fAlpha` and `fEndWeight` to `fBeta`. Both DIEs are floats on 258 at function level, so the line,
block and type fit either pairing. The location lists in libGTASA's inlined copy (in the three-argument Slerp, 45074c)
decide it. `fAlpha` is D0 over [450850,4508a0), the `sin(t * theta)` weight, and row 278:36's `vmul.f32 s4, s0, s16`
multiplies it by quatEnd's x (s16 is `[r5]`, the second argument). `fBeta` is D1 over [450854,4508a4), and 278:13's
`vmul.f32 s6, s2, s18` multiplies it by quatStart's x. So `fBeta` weighs quatStart (declared at Quaternion.cpp:65 since
#3932, same bytes). The use rows would have caught it too. 278's `*` at :13, `+` at :27 and `*` at :36 fit `x = fBeta *
quatStart.x + fAlpha * quatEnd.x;` at depth 2 exactly, and the swapped names put the first two one column further right.
Check the columns at every use row, not only one candidate's declaration.

ren also put `CPad::EditCodesForControls`' `Int32 Key;` after `*pRwKeyCode = rsNULL;`. The DIE is on 4461 and the
store's row is 4462:13, so aud32 moved the declaration ahead of the store (Pad.cpp:1803).

The same check caught one of our own pairs. In `CTaskComplexFollowLeaderInFormation::ControlSubTask` (696940), `d2`
(336) is D2 over [54519e,5451ca), which holds what row 336:59's `vmul.f32 s4, s4, s4` computes, the bound radius
squared. `diff2` (338) is D0, the other operand of 341's `vcmpe.f32 s0, s4`. Ours had the names the other way round, and
dpos2 (#3929) swapped them (TaskSeekEntity.cpp:201-203, same bytes).

rol (#3948) ran this role check over the whole tree and fixed five more swaps that Android's text has too
([11-23-1635](2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md)).
