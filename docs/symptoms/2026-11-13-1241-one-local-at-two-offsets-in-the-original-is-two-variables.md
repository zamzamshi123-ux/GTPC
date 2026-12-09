# One local at two offsets in the original is two variables

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** `tools/frame-model.py original` lists a local with two offsets in the original (`_Radius$ original {-184:
2, -180: 4}`), while every one of its operands in ours has one. A slot holds a variable for its whole life, so the
original's source has two variables there: the operands at one offset belong to one, those at the other to the other.
Once that's known, the original's slot groups follow from the packing.

**Try:** find which statements the operands at each offset come from, and split the variable there. To check before
editing the source, rename those operands in the log's reference walk (`frame refs`), rebuild the list with `relist`,
and pack it with `layout` (`/home/owner/.cache/gtasa-pc/helpers/tri5/sim2.py` does it for one function and also tries
one more or one fewer reference on each variable). In `CRunningScript::ProcessCommands1800To1899` (46d050), 1814's
`Radius` operands are at -184 and 1854's and 1855's at -180. With 1814's radius split off and `pSecondPed` given a
fourth reference (both listings show three, so the reference is one cl drops after packing), the model gives all five of
the original's 4-byte slot groups, and no other single or paired change does. A block-local `float Radius` in 1814 gave
four of the five groups in the real compile but not their order. Where the fourth `pSecondPed` reference comes from is
still open.
**Resolved (fsb, 2026-11-13):** the operands at the odd offset are usually another function-scope local the original
already keeps in that slot. Look at what else `original` puts at that offset and pick the one of the same type that
reads naturally there: in 46d050 the fourth `pSecondPed` reference was 1873's fleeing-from ped (`pPed` in Android, at
the same original offset as `pSecondPed`), and with that and a block-local `Radius` in 1814 the function matches; in
`ProcessCommands1700To1799` (496e00) the one `temp_float` store at another offset is 1731's range, which the original
reads into `Radius` (at that offset), and that single change matches the function although the model, with its guessed
live sets, only predicted most of the groups. When the frame size differs, `original` lines operands up by address and
loses them after the first displacement that changes size (165 of 226 in 474900): pair the diff's two columns by
instruction text first (`/home/owner/.cache/gtasa-pc/helpers/fsb/realign.py <diff> > <rdiff>`, then `original` on the
rdiff: 226 of 226), and `helpers/fsb/whichref.py <listing> <proc> <rdiff> <name>` prints each reference of a local with
its original offset and source line.
