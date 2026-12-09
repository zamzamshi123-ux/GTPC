# 2026-11-16: fm1, FAKEMATCH tags taken off where libGTASA's columns or location lists back the form

**Done:** listed main's 290 `FAKEMATCH (#` sites (by mechanism: about 53 brackets, 19 pads and unused locals, 16 dead
flag or debug blocks, 20 invented locals, 7 volatile reads, 5 gotos, the rest single forms) and ran
`tools/line-diff.py --drafts --fakematch` over them (112 of the 209 functions compile in Android's file). Two levers
found backed forms:

- **Macros in the columns.** A scan of every tagged function's rows for lines whose float operations all sit at one
  column found four tagged brackets that are a macro's own (placeholder names, the bodies fully bracketed):
  - `CCam::Process_DW_PlaneCam2` (51cc30): `fwd *= UNK_MACRO_51CC30(t)`, #1766;
  - `CVehicle::AddSingleWheelParticles` (6de880): vel.z's random range, #1766;
  - `CCam::Process_DW_HeliChaseCam` (51a740): the source lerp, all three components, #2103's bracket;
  - `CCam::Process_DW_BirdyCam` (51b850): the eased source lerp, all three components, #2756's bracket (its pad stays).
- **Location lists.** `CBike::ProcessControl` (6b9250): `fAdhesiveLimit`'s list starts right after the steer limit's
  product, so the original assigns it there, as ours does; #2155's only site, comment only.

Tags removed: 5 (#1766 2, #2103 1, #2756 1, #2155 1). #2155 can close; the others keep sites.

**Tried, tags kept** (new information on the issues):

- `FindPlayerVehicle` (56e0d0, #2515): libGTASA's nested test still makes `CPlayerInfo::Process` 0x14 bytes longer (its
  copies test bInVehicle as a byte where the original tests the dword through ebx).
- `CCam::Process_Editor` (50f3f0, #1766): the rows put a constant ahead of XValues; `DEGTORAD(1.5f) * XValues / 19.0f`,
  `(1.5f * PI / 180.0f) * XValues / 19.0f` and Android's text fold the 1/19 in; only `(DEGTORAD(1.5f) * XValues) / 19.0f`
  matches, a bracket still.
- Location lists against #2713 (NormalisedDistance starts at the division, never holding the getter's value), #1328
  (42f3c0's Distance starts after the vsqrt) and #1162 (the DWARF inlines GetMatrix at 1137, so m_pMat stays tagged).
- #2193's getters are inlined in PlayerControlFighter's DWARF (GetWeaponLockOnTarget at 1093, 1118, 1203), so the
  member-read lever doesn't apply there (TaskPlayer is zyqvolt's; nothing edited).
- The pads (#2518, #2101, #2104, #2351, #2371, #1153, #2116) were left alone: retried by others since #2520, and #2518
  was under zsrv's live claim.

**Learned:** two symptom files: a lerp or random range whose operators share one column is a macro whose brackets a tag
stood for; and the local whose location list starts after a value's last instruction is the one assigned.

**Next:** the same column scan for the drafts; and Camera.cpp's other written-out sine-eased lerps (Android 2308, 2428,
12751) may be the same macro, untested as they match already.
