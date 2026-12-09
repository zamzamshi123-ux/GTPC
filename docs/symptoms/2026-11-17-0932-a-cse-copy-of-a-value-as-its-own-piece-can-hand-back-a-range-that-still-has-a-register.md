# cl 13: a second variable set from the same expression is a piece of its own, and its pick can hand back a range with a register left

Family: locals

**Symptom:** a callee-saved range that the original keeps in a register (a float passed by its bits, `mov ebx, [dotProd]` once and
`push ebx` at two calls) is reloaded at each use in yours. The colour log has it `dropped` right after some other
range's pick, with no `-> ebx` pick before that could have taken its register. A logging C2 that also prints the free set on
`dropped` lines (call the `registers` routine with esi = the range in the dropped hook) shows it still had a free register
(here ebx). It went in a group hand-back along with the function-wide byte locals, and the pick that triggered it was
a short piece of `colG`, which cl had made a copy of `colR` because both were set from the same
`lightIntensity * 190.0f`.

**Try:** chain the two assignments (`colR = colG = expr;`, or `colR = expr; colG = colR;`). Then they're one range with a
higher priority (34 and 38 -> 48 here) that takes the register before the hand-back can happen. In
`CVehicle::DoVehicleLights` (6e1a60), in the two inlined copies of DoHeadLightEffect(1, ...), this gave dotProd ebx and the
type ebp, and lightFxId1 was worked out again at its push: 74 -> 0 (FAKEMATCH #3027, Android has two statements). The
standalone DoHeadLightEffect (6e0a50), from the same text, still matched. The hand-back itself is C2's pre-pick routine
107278e7, called before the pick 10727e97, and 107289af acts on its result. It wasn't decoded further.
