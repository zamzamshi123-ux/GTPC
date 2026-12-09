# 2026-11-16: wl14b, ProcessCommands1900To1999 matches; readAudioStreams' tie written down

**Done:** 46b460 `CRunningScript::ProcessCommands1900To1999` (#29) MATCHES with no tag. Its last 160 bytes were
scratch registers from case 1923 to 1952. The pick log showed 1923's two argument loads taken in the other order and
one turn too many before 1936. libGTASA's DWARF locates Android's unused `ItemID` at the ScriptParams[0] load before
GetExtraInfo, GetNameTag and Buy. `ItemID = ScriptParams[0];` in 1923, 1932 and 1936 fixed both (symptom
2026-11-16-0530). The worklist's other leads weren't needed: brackets in one tail copy, an if/else chain, and the
one-expression `GetAt(...)->F(x)` forms, which compile the same as the two statements.

**Learned:** 4dfe30 `CAEBankLoader::readAudioStreams` (#122) is unchanged (15 masked). The colour log's arithmetic
shows why: pSound and NextOffset share the arms' blocks, and in the join block NextOffset carries three references
(the sub's use, the sub's result and the copy to Size) to pSound's two. So the NextOffset/Size web always comes first
and takes eax. A dead bDebug read of NextOffset is folded before the allocator, volatile reads come out 62-95 masked,
and the join tail written in both arms isn't cross-jumped back.

**Next:** 4dfe30 needs the sub's result coalesced into Size (NextOffset still used after that statement), an ecx
preference for the web's first range, or an eax range it interferes with. The draft's comment has the figures.
