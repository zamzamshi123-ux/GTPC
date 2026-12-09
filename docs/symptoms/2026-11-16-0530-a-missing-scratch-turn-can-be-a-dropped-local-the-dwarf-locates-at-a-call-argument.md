# A missing scratch turn can be a dropped local the DWARF locates at a call argument

Family: locals

**Symptom:** from one case of a big switch on, a few small cases load their arguments into the wrong scratch registers
(eax/ecx/edx one turn round from the original's), while the cases in between match byte for byte. The pick log
(`ida/scratch13`'s rothook) shows the original's round-robin pointer one turn behind ours at the first wrong case, so
one of our scratch picks before it isn't a pick in the original; another case shows two argument loads taken in the
other order (`mov ecx, [p+4]; mov eax, [p]` against our `mov eax, [p+4]; mov ecx, [p]`).

**Try:** look for a local Android declares and never uses that libGTASA's DWARF still locates (`locals.py`, then the
location list with `llvm-dwarfdump`). In 46b460 `CRunningScript::ProcessCommands1900To1999`, `ItemID` has three
one-instruction ranges in r0, each the load of `ScriptParams[0]` right before a CShopping call (GetExtraInfo,
GetNameTag, Buy). Writing `ItemID = ScriptParams[0];` and passing ItemID in those three cases matched the function:
ItemID is coloured, so its load takes no round-robin turn, and as a separate statement it's loaded before the call's
other argument. No tag, as the location list backs it.
