# An early `continue` in place of a nested loop body puts the next loop's blocks back in order

Family: flow

**Symptom:** a function with several loops one after another has the right code, but a sequence diff shows one large
hunk of about a hundred instructions moved: a run of the second loop's blocks (its sequence lookup, node load and
link tests, from just after its first `idiv`) sits about 0x80 bytes later in ours than in the original. With registers masked it is
most of the remaining count. Seen in `CCarCtrl::PickNextNodeRandomly` (42de80), whose three loops each wrap the rest of
their body in `if (ThePaths.IsRegionLoaded(NewNode)) { ... }`, as Android has them.

**Try:** turn the outer test of each loop body into an early way out, `if (!ThePaths.IsRegionLoaded(NewNode)) continue;`,
with the rest of the body un-nested. 42de80 went from 291 to 207 masked instructions (209 to 62 with registers masked,
136 to 53 with stack slots masked too). It changed the first two loops' code; the third loop compiled the same either
way. The same turn on the inner `IsRegionLoaded(TempLink)` test changed nothing, and splitting the first loop's
`IsRegionLoaded(TempLink) && (status test)` into a continue plus a nested `if` made it worse (281).
