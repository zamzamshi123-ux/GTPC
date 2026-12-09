# 2026-11-13: CPad::ResetAverageWeapon matches (ch14, the inline pass)

**Done** (#38, Game/Core/Pad.cpp): `CPad::ResetAverageWeapon` (541290, 144 bytes) matches. It's `GetWeapon(NULL)`
inlined, and cl called it at `early=weighted=79` against `inlT=74`.

**Learned:** the call is at the top level of a one-statement function, so the frequency formula of 2026-11-13-0801
gives `weighted = early` and only the callee's cost can move it. That cost is taken with the constant argument folded
in, and each `||` term of `GetWeapon`'s test on `pPed` is worth 4: written as an if chain the test costs 71, the call
inlines, and `GetWeapon`'s own bytes (540180) stay the original's
(docs/symptoms/2026-11-13-0846-each-or-term-of-a-test-on-a-constant-argument-costs-the-inliner-four.md).

**Decided:** the chain is a FAKEMATCH (#2194): it's there for the inliner, there's no Android source for either
function, and `WeaponJustDown` (which also matches with the chain) keeps its single test. `ResetAverageWeapon`'s
declaration in Pad.h comes out of its `#ifdef NONMATCHING`, which is one more declaration for every file that reads
Pad.h: it flips `CStats::ConstructStatLine` (55a780, Stats.cpp's pad #1259; 3 bytes, at file offsets 0x15a40f,
0x15a415 and 0x15a433) and nothing else. With one of the pad's five declarations taken away locally (`struct D3;`),
the build matches, `try-func.py --all` ends in `0 failed` and the non-matching build links; the pad is left as it is
for the maintainer.

**Next:** the other call-against-inline drafts (`CProjectileInfo::Update` needs its call's block 0.6 times as hot).
