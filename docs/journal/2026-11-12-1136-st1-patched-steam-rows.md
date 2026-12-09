# 2026-11-12: Steam rows for the patched rewritten functions (st1)

**Done:** added 90 function rows to `config/steam.csv`, one for every `patched` function of `config/rewritten.csv` that
was a draft (78) or still asm (12): 63 `certain`, 27 `likely`, none `uncertain`. Two replace the `light` rows `42f5a0`
and `6af420`, at the same Steam address. Made with the matcher scripts steam.md describes (the `steam-asm` scratch
folder of the first run), run again over today's `config/functions.csv`; both runs gave the same 90 picks. 12 the matcher
had no pair for and 2 more were decided by hand (`403d60`, `4165b0`). `docs/steam.md` has a section on how.

**Learned:** the first run's Steam bodies stop at a switch's `jmp [reg*4 + table]` wherever the gap pass had decoded the
table as code, which is why the matcher had nothing for the big switch functions (`UpdateCarAI`,
`ProcessCommands1200To1299`, `ProcessMissionAudioEvent` and five more): their Steam side was a hundred bytes or so.
Following the tables by `.reloc` gives the same `steam_size` as the existing rows for 237 of the 242 moved ones; four
switch functions there (`44a210`, `45d4b0`, `45d6c0`, `45dde0`) have a smaller size than what's reachable, left as is.
VC10 keeps float constants as doubles and loads a constant once where cl 13 reloads it, both of which the shared
references count read as disagreement until compared by value and by distinct reference.

`dual.py --mapped` reads every new row: VC10 already gives Steam's bytes for 7 of the drafts (`415cf0`, `47a760`,
`496270`, `4cad90`, `4e13a0`, `51cc30`, `587000`), where cl 13 is what differs; 70 differ on both sides, 12 are asm only.
`dual.py SOURCE ADDRESS --nonmatching` on three drafts reads them too: `4cad90`'s VC10 matches Steam's `4d4ee0`, and
`5b6170`'s VC10 and cl 13 both differ (at `+25`). `683ad0 CTaskComplexPartner::CreateNextSubTask`, a draft, says
`cl 13 matches` against the compact exe, while VC10 differs from Steam's `6b0050` by 743 bytes.

**Decided:** no row recorded as dual: that's du1's and later agents' work. The existing moved rows weren't changed.

**Next:** the seven drafts above, where only cl 13's side is left; and `683ad0`, whose cl 13 side already matches.
