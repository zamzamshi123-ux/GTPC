# An address-passed local's lifetime starts with its block

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a script command's frame is a few bytes smaller than the original's, or its 4-byte slots are grouped
differently, and `frame-model.py` finds no reference-count change that fixes it; making an array or a by-reference
out-parameter of one case live with the case's earlier scalars (`NewX`, `NewY`, `NewZ`) in the model gives the
original's slots.

**Try:** declare that local at the top of a block that opens the case, before `CollectParameters`, and keep its uses
where they are. A local whose address goes to a call is live from the start of its block, not from its first use, and
declaring it at the top of the inner block that holds the scalars (after `CollectParameters`) changes nothing.
`ProcessCommands2500To2599` (47a760) matches with 2530's `Char CustomPlateString[9]` (and the generator index) declared in
`case 2530: { ...; CollectParameters(12); { float NewX ... } }`, plus 2533's three colour conversions each written as
`float X = ScriptParams[n]; X /= 255.0f;`; `ProcessCommands2200To2299` (474900) matches with 2208's `pNearestEffect`
and `pNearestEntity` (passed by reference to `GetClosestAttractorOfType`) declared at the top of the case's block and
set to NULL just before the search: frame 0x160 -> 0x168, seven 4-byte slots where ours had four.
