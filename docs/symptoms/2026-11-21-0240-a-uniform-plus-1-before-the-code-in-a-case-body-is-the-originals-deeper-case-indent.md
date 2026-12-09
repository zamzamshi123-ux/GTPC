# A uniform "+1 characters before the code" in a case body is the original's deeper case indent

Family: tools

**Symptom:** `line-diff.py` reports `shift` hunks on the statements of a `case` body, `(offset +N, the depth's +M: +1
characters before the code)`, and it reads like a base pointer one character longer than ours (`pHeli` for `pVeh`,
[11-20-2353](2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through.md)).

**Try:** check a statement in the same case that reads through no pointer first (ptr, #3650). The original indents a
case body one tab deeper than our text, a column in the rows, so every line of the body is +1 whatever it reads through,
and a statement with no pointer has the same +1. In CCarCtrl::GetAIHeliToAttackPlayer (42f3c0) the +1 on the case
bodies' `pVeh->AutoPilot.Mission = ...` stores was that, and they stay `pVeh`; only the FlightDirection lines and the
TargetCoors store, ahead of the switch, went to `pHeli`. In GetAIPlaneToDoDogFight (429890) the switch and the
FlightDirection lines went through `pPlane`, and the case bodies' TargetCoors stores stayed `pVeh`:

```cpp
    switch (pPlane->AutoPilot.Diversion)
    {
    case 1:
        pPlane->m_FlightDirection = CGeneral::GetATanOfXY(pVeh->AutoPilot.TargetCoors.x - pPlane->GetPosition().x,
                                                          pVeh->AutoPilot.TargetCoors.y - pPlane->GetPosition().y);
        pPlane->m_LowestFlightHeight = pVeh->AutoPilot.TargetCoors.z;
```

A read through a longer pointer at the start of a statement also gives +1 from its first column, so one line can't
tell the two apart: when a pointer-free statement of the same case has the +1 too, take +1 as the case's indent and
read only what's beyond it, growing along the line, as the pointer.

**Braces round a case show the same way, and only a mixed switch tells (stc, #3762; brc, #3775).** A case body in
braces, with the `{` one tab past the `case` label, also puts every statement of the body one tab deeper, and the
DWARF can't show the braces: r15c lists a block's function statics at function level, and a case with no locals has no
lexical block. So the columns are the only evidence. In `CStats::GetFatAndMuscleModifier` (559af0) they decide it. A
tab-indented splice with braces round the cases that hold tuning statics puts every row on libGTASA's line and depth
column, and Android's unbraced form is one column short on each of those rows. `STAT_MODIFIER_CLIMB_HEIGHT`, which
holds no statics, has no braces and sits a tab shallower (Stats.cpp:1924-2079). cl 13 needs those braces anyway
([11-21-0530](2026-11-21-0530-cl-13-rejects-an-initialised-static-in-a-brace-less-case-so-a-dwarf-with-statics-declared-inside-cases-is-mobiles-text-not-pcs.md)).
When every case of a switch is one tab deeper, indented case labels fit as well as braces round every case, and the
rows can't choose. brc found about 25 such all-+1 switches and left them. Only a switch that mixes +1 cases with
unindented ones backs braces round the +1 cases. The one brc found, CShopping::Buy (row 720), already had them. The rows
also can't tell whether a `break` sits inside the braces or after them.
