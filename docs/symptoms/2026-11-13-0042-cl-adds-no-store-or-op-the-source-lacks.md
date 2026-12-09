# What the asm proves the source had: a repeated store, an or, a store a path cross-jumps to, a switch's dec

Folded into docs/decompiling.md#statements-the-asm-shows on 2026-11-14.

Family: order

**Symptom:** a FAKEMATCH whose workaround adds a statement Android doesn't have, where the asm executes exactly that
statement: a second store of a constant a local already holds (`CAEVehicleAudioEntity::ProcessVehicleFlatTyre` 4f8940
stores -100 at the start and -100, 1.0, -1 again on the no-flat-tyre path), a read-modify-write `or dl, 1; mov [ecx], dl`
where Android assigns (`CPedPath::AddBlockade` 453060, `= true` is `mov byte ptr [ecx], 1`), a path that jumps to the
`mov byte ptr [flag], 0` ahead of a loop head rather than to the head (`CCutsceneMgr::LoadCutsceneData_preload` 5b05a0,
which cl only cross-jumps to from a path ending in the same store), a `mov ecx, edi; dec ecx; jne` on a copy of a
parameter where Android has `if (n == 1)` (`CPlayerPed::SetupPlayerPed` 60d790: switch dispatch; `== 1` is a cmp and
`n - 1 == 0` 3 bytes off), or two independent initialising stores in the other order (474750: cl keeps them in source
order).

**Try:** cl 13 doesn't repeat a store to a local, turn an assignment into an `or`, or emit a switch's `dec` chain for an
if, so the statement is the original's: drop the FAKEMATCH tag and say in the comment which instruction shows it (#887,
#925, #1011, #1051, #1400). It doesn't apply where the asm only shows the statement's side effects (a dead store that
cl removed, an extra EH state, an extra register-allocation block: #677, #1196, #1233 stay).
