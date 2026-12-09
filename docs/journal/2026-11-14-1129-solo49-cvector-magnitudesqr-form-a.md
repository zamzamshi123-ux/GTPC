# 2026-11-14: CVector's MagnitudeSqr in the DWARF's layout, re-matched as far as it goes (solo49)

**Done**
- Applied form A to Vector.h (2026-11-14-1034): Magnitude in the class as `CMaths::Sqrt(MagnitudeSqr())`, MagnitudeSqr
  declared in the class and defined after it with `return (x * x + y * y + z * z);`. `try-func.py --all` gave
  `11 failed`, the eleven 1034 lists.
- Re-matched what has a natural form under A (details and measurements in
  docs/symptoms/2026-11-14-1129-*). Each of these only matches with A, and on main they'd break again:
  - `CVehicle::ProcessWheel` (6d6c00): fMassRot without the bracket round its quotient,
    `1.0f / (1.0f / m_fMass + CrossProduct(vecOffset, vecNormalisedRotSpeed).MagnitudeSqr() / m_fTurnMass)`.
  - `CVehicle::UpdateTractorLink` (6e0050): Android's line, without the outer brackets.
  - `CPhysical::ApplySoftCollision(CPhysical *)` (54a2c0): the last branch's Ma and Mb as Android's and the DWARF's single
    statements, with no TurnMassA/TurnMassB. The two one-ped branches keep theirs.
  - `CBike::ProcessControl` (6b9250): FAKEMATCH #2345's bracket in the static-frames test comes off. That fixes its
    `m_vecAveGroundNormal +=`, but a later Magnitude (line 1743) then sums its squares in another order.
  - `CVehicle::ProcessBikeWheel` (6d73b0): one of fMassRot's two bracket pairs comes off. The other is still needed.
- With those, `try-func.py --all` under A gives `7 failed`: `GetControllerSettingTextKeyBoard` (52fe10),
  `CTaskSimpleFight::FightStrike` (6240b0), `LookForChatPartners` (66fda0), `CAutomobile::ProcessControl` (6b1880),
  `CBike::ProcessControl` (6b9250) and the Stats and PedGroup pads.
- Stopped there, as the brief says, and put the tree back to main. This entry and the symptoms file are all this
  branch changes.

**Learned**
- A direct MagnitudeSqr() under A is one more C2 node, and Magnitude() is the same count as on main. Several brackets
  and locals that matched functions carry on main stand for that node: ProcessWheel's, UpdateTractorLink's, #2345's,
  half of ProcessBikeWheel's and ApplySoftCollision's last TurnMassA/B. They come off under A, which is cl 13's own
  evidence for the DWARF's header, alongside VC10's 4619c0.
- What resists is all node or symbol counts that our text gets right only on main:
  - 66fda0: the call order of an `==`'s two virtual calls.
  - 6b1880: an address temporary's number mod 4.
  - 6b9250: a square's 16-bit hash wrapping.
  - 6d73b0: a DotProduct's sum order.
  - 54a2c0's ped-ped dot product: a valued-locals count.
  - 52fe10 and 6240b0: the one extra symbol.
  Neither the DWARF nor Android's text shows where the original's counts differ from ours.
- `try-func.py --flags /FI<N externs>` under A: 52fe10 and 6240b0 both match at N = 1, one symbol more than A gives.

**Decided:** Vector.h stays as main has it. A partial switch flips 52fe10 and 6240b0, which have no pads, and three more
functions with no natural form, so it can't merge. No FAKEMATCH issues opened, as no code changed.

**Next:** look for the original's missing node counts in 66fda0, 6b1880 and 6b9250 (`tools/logging-cl.py`'s `commute`
and `colour` lines, compared between main and A, show which temporary moved). The DWARF's CVector members that ours
lacks (FromDivide, FromUnitCross, Eq, the members at lines 95-96) are a lead for 52fe10's and 6240b0's one symbol. The
edits above are in this entry, to apply with A once the rest is found.
