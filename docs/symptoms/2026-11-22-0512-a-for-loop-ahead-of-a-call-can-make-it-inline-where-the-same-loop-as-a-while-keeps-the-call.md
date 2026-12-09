# A `for` loop ahead of a call can make it inline where the same loop as a `while` keeps the call

Family: calls

**Symptom:** of two sibling functions that end with the same call to a small function of their file, cl inlines it in
one and calls it in the other, where the original calls it in both. CAEMP3BankLoader::LoadSoundBank (4e0670) and
LoadSound (4e07a0) each search the 50 bank requests with a loop, then call CAEBankLoader::GetBankLookup (4e01b0). Once
GetBankLookup's definition is in the same file as theirs (AEPCBankLoader.cpp, #3751), cl 13 inlines it into LoadSoundBank
and still calls it in LoadSound. The logging compiler gives GetBankLookup `early=32` at both sites, and `weighted=56` in
LoadSoundBank against `85` in LoadSound (`inlT=74`). LoadSound's loop test has one more condition and its first test one
more `||`, which makes the block after the loop rarer. Six GetBankLookup forms all inlined (inl3). Android's nested-if
form kept the call, but it changed GetBankLookup's own code.

**Try:** the loop ahead of the call as a `while` (`int i = 0; while (i < 50) { if (...) return; i++; }`) or a
`do`/`while`. Both keep the call, and every one of the file's 21 functions keeps the original's bytes. A `for` with nested
`if`s, a `tBankRequest *` local, the first test split into two `if`s and the `m_bInitialised` test merged into it all
inlined it again. LoadSound gives the same bytes with either loop, so both are written as a `while`. The loop is PC-only
(Android's LoadRequest asks HasLoadTask), so this is a plain note, not a FAKEMATCH. Two plain forms give these bytes, and
the `for` form is measured not to (classes T and P1 of #3296). Where Android's text has the `for`, it's still FAKEMATCH
(45e300's case in the [inline weights](../decompiling.md#the-logging-compiler) notes).
