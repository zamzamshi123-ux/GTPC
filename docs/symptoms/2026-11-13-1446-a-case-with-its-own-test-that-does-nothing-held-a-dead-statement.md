# A switch case with its own test that does nothing held a statement cl deleted later

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original's switch tests a case explicitly (`sub eax, 0; je end`) though that case's code is nothing
and it goes where the default goes. `case 0: break;`, `case 0: default:` and the case moved last all drop the test.
`CAERadioTrackManager::UpdateRadioVolumes` (4ea010), the bass setting's case 0.

**Try:** a statement in the case that C2 deletes as dead (a store to a local nothing reads). The block log shows the
mechanism: with an empty case its label is joined to the switch's end before the switch is lowered (no block of that
line in `blocks ... order regs`), and with the dead store it's still a block of its own there (`L74989@1360`), so the
lowering keeps its test; the store is deleted only afterwards. So the original's case held such a statement. Look
for a local the DWARF has and nothing reads (here Android's `bInvertBass`, left from a bass channel): the store to it
is the original's shape, though its value can't be read off the code (#1196).
