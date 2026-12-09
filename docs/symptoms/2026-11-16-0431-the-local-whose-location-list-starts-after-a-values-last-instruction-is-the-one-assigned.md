# The local whose location list starts after a value's last instruction is the one the source assigned

Family: locals

**Symptom:** a matched function keeps a value in one local where Android's text assigns it to another (or to a local of
its own), and the tag says only cl's frame or registers chose it; libGTASA's line table can't tell, as both names fit the
row's columns.

**Try:** read both locals' location lists (`llvm-dwarfdump --lookup=ADDR` for the function's DIE, then
`--debug-info=DIE -c`) against the disassembly: the variable whose first range begins right after the instruction that
finishes the value is the one the source assigned it to, and one that only starts later never held it. In
`CBike::ProcessControl` (6b9250, FAKEMATCH #2155) `fAdhesiveLimit`'s list starts with d12 at 563028, just after the
steer limit's last `vmul s24` (Bike.cpp:2541), and holds it through the slippy `*=` (2545) to the asin's Min (2547), where
`fSteerLimitNotSkid`'s d0 starts: so the original assigns the product to `fAdhesiveLimit`, as ours does, and Android's
text merged the two (tag removed). It cuts the other way too: `CAESound::CalculateVolume`'s `NormalisedDistance` (4efa10,
#2713) starts at the division's result (3a7fb6), so it never held GetRollOffFactor()'s value as the tagged form has it,
and `CCarCtrl::GetAIHeliToAttackPlayer`'s `Distance` (42f3c0, #1328) starts after the vsqrt (2f67e0), so no source
variable held the squared distance.
