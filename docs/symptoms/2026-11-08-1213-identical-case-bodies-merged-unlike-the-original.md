# Identical case bodies merged although written apart, where the original keeps them with other registers

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a switch comes out shorter than the original by about one case body: the original has two copies of the same
case code (`MISSION_NONE` and `EMERGENCYVEHICLE_STOP`/`STOP_FOREVER`, and the straight-line cases and
`SLOWLY_DRIVE_TOWARDS_PLAYER_1`, in `CCarCtrl::SteerAICarWithPhysics_OnlyMission`, 436a90, #27), each loading its
arguments into a rotated set of registers (`mov ecx/edx/eax, [esp + N]` in one, `mov edx/eax/ecx` in the other), and cl
gives every case of ours that body one copy, written as separate cases or not. Writing `return` for `break`, reordering the
cases, or grouping their labels changed nothing (0x4f bytes short each time). Unlike
`2026-11-07-1804-identical-case-bodies-keep-their-own-epilogues`, separate cases weren't enough here; the rotated registers
say the original's bodies weren't the same to cl.

The jump table did show one grouping Android doesn't have: `GOTOCOORDINATES_STRAIGHTLINE` and `_ACCURATE` share a target,
so they're one case on PC. Mapping the byte index table to the enum's names (a short script over the asm's `dd offset` and
`db` tables) gives each case's labels and their order in the source.

**Fixed (2026-11-09):** put the cases in the order of the original's bodies, read from the jump table's targets sorted by
address. There the straight-line case comes before `MISSION_NONE` and the stop cases, and `SLOWLY_DRIVE_TOWARDS_PLAYER_1`
comes just before `_2`, far from the straight-line body it duplicates. In that order cl keeps all four bodies apart, with
the original's rotated registers. Moving only one of the two pairs left both merged (8 blocks off), and so did Android's
order. So when cl merges identical case bodies that the original keeps apart, check whether the original's body order
differs from Android's case order before trying anything else. 436a90 then differed only in the x-term swap of
[2026-11-09-1505](2026-11-09-1505-the-x-term-swap-follows-the-functions-locals.md), and it matched once another case's
`Dist` local went straight into its `if`.
