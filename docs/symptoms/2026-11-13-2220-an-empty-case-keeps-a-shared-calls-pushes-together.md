# An empty case keeps a shared call's pushes together

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a switch over two adjacent values with one body comes out as `dec eax; je L; dec eax; jne skip; L:` in
both, but the original's body pushes all its arguments before `mov ecx, OFFSET object` and ours loads ecx between
the last two pushes (`push 0; mov ecx, ...; push 30; call`). `case 1: case 2:` on one body gives a range test instead
(`test eax, eax; jle; cmp eax, 2; jg`), and a copy of the body under each case gets the dec chain but is cross-jumped
(`blocks ... merge sunk n=4`), and the copy the merge keeps has `mov ecx` moved up one place, so the scheduler's tie
goes to it.

**Try:** an empty statement for the first value, falling into the second's body: `case AE_SOUND_VIRTUALLY_PLAYING:;`
then `case AE_SOUND_PHYSICALLY_PLAYING:` and the call. The front end sees two case bodies (the dec chain), and as only
one call is compiled, nothing is merged and its pushes come first. Matched `CAEPedAudioEntity::HandleFootstepEvent`
(4e13a0, six such switches, 18 bytes off). A dead store in the first case does the same. The same shape as #2256's
`case 0:;` ahead of `default:`.
