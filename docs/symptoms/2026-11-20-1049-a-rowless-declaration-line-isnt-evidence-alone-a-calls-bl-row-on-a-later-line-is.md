# A rowless declaration line isn't evidence on its own; a call's `bl` row on a later line is

Family: locals

**Symptom:** you're applying
[the declared-then-assigned rule](2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md)
to a local whose libGTASA declaration line has no row, and the initialiser is either a load or a call that isn't
inlined.

**Try:** don't split it on the empty line alone. An initialiser can leave no row on its declaration line even when it
was written there:

- **A load CSE'd with an earlier one.** `CBaseModelInfo::Get2dEffect`'s `pAtomic` (dcl2 #3569): `(RpAtomic
  *)GetRwObject()` reuses the condition's load. In the splice test, pGeom's row is the line after the declaration,
  so the original initialised `pAtomic` where it was declared, as ours does.
- **A load shared with another arm.** `FxEmitterBP_c::Update`'s `nextPrtPtr` (aud5 #3575): line 443 has no row because
  the `GetNext` load is shared with the else arm. The DWARF puts the variable in the `UpdateParticle` arm's lexical
  block, so aud5 put back `nextPrtPtr` declared and initialised in that arm.
- **Line-0 rows.** `RemoveQuaternionFlips`' `q` (dcl2): q's loads are on line 0 in every form, so the rows can't
  decide.

When the initialiser is a call that isn't inlined, the `bl` is the evidence, because a real call always has a row. If
libGTASA's `bl` to the initialiser's callee is on a later line, at the right-hand column of `name = `, with nothing in
between, the assignment was on that line. dcl2 split 26 locals in 26 functions that way and got the same bytes (CHud::Initialise
`hudTxdId`, CGame::Init1 `txdSlot`, zones GetZoneInfo `pZone`, the stats and gridref `fid`s declared before
`SetDir`, ...). In `CWeapon::LaserScopeDot` (one of dcl's leads, which dcl2 placed by hand) the `GetWeaponInfo` `bl` is at 2305:17:

```cpp
CWeaponInfo *pWeaponInfo;
float fRange;

pWeaponInfo = CWeaponInfo::GetWeaponInfo(m_eWeaponType, WEAPONSKILL_STD);
fRange = pWeaponInfo->GetWeaponRange();
```

dcl2 left the other 282 of the 308 call candidates: most had no `bl` row and no inlined record of the callee within
25 lines; the rest had a depth or column that contradicts ours, a mobile rewrite, or a const in the DWARF. Where a column did fit, it was a coincidence each time it was checked: ChangeTarget's fit is the
`if`'s column, FindRespectedFriendInInformRange's the `for`'s.
