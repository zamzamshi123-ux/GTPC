# The mobile line table's arm or case order can lose to cl's layout

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: flow

**Symptom:** tools/line-diff.py reports a `moved` statement in a switch case or an if's arm, Android's text has the
original's order, and cl 13 gets worse with it. `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0): libGTASA has the
OPEN_OUTSIDE_LOCKED case right after ALIGN; in that order cl lays it out before the CLOSE_OUTSIDE case (fXBlend 1,
fZBlend 0), where the PC original lays CLOSE_OUTSIDE out first and sends LOCKED's else into its fZBlend store (3 masked
instructions worse). `ProcessCommands1900To1999`'s 1969 (46b460): libGTASA's second beat test has the TimeTillNextBeat
arm first, which in cl falls through into it, where the original falls through into the TimeSinceLastBeat stores and
jumps to the shared TimeTillNextBeat block (30 bytes worse).

**Try:** keep the order the bytes give for that one block, and take the rest of the line table's form: the CRAWLOUT case
moved last (cl 13 unchanged, VC10 against Steam 344 -> 290 masked instructions) and 1969's two tests with the
TimeTillNextBeat stores written in both arms (byte for byte the same as one if with three conditions, as cl joins the
copies). A case or arm the PC build lays out elsewhere may be one the PC source orders differently.
