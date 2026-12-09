# A member store the original issues later than ours, past loads of a .data global: make the global static

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** a member assignment (`m_target1 = posn + forward * k1;`) whose stores the original issues at the end of
the block, after the next statement's loads (here the stores land in a tail two branches share), where cl 13 issues them
right after they're computed. The loads in between read a writable global of the same file (`unk_8d2ee4`-style
constants in .data).

**Try:** declare the global `static`. A non-static global may be what a pointer points at, so cl 13 orders a store
through `this` ahead of every later load of it; a static whose address is never taken can't be, and the stores sink.
`CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` (66bd40) matched with its three door offsets static and Android's
`m_target1 = ... ; m_target2 = ...;` (the draft's target locals were 11 bytes off). try-func adds the
`__local_<unit>__name` alias rows; drop the old `?name@@3MA` ones. Making 23 other file-only globals static in seven
units with drafts (Transmission, Vehicle, Automobile, PlayerPed...) changed none of their drafts.
