# A one-byte data section can start at an odd address, so a byte after another unit's bool can be the next unit's

Family: data

**Symptom:** an unowned byte sits right after another unit's 1-byte `.data` row, at an odd address, and the next row
starts at the following 4- or 8-byte boundary. Reading the unaligned start as "the rest of the first unit's padding",
or "can't be a section's start", leaves it without an owner. 8a6161 (`FF`, then 6 zero bytes up to script.cpp's row
at 8a6168) follows replay.cpp's `CReplay::bReplayEnabled` at 8a6160 (config/data/Game/Control/replay.csv:23).

**Try:** read it as a 1-byte section of the next unit. cl 13 gives a section that holds only a 1-byte object byte
alignment, and the linker packs such sections, across units too. Rows already placed this way build and match. Each
is a function-local static's own section; 8a6161 would be script.cpp's `.data` with one byte in it, which hasn't been
tried yet:

- **Across units:** IKChain.cpp's `testClampStuff` (a `static bool` of MoveBonesToTarget) is at 8d2bd2, right after
  BoneNode.cpp's two `static bool`s at 8d2bd0 and 8d2bd1 (config/data/Game/Ragdoll/IKChain.csv,
  BoneNode.csv).
- **Within a unit:** Frontend.cpp's `bBriefHistoryAllowedToUpdate` at 8cdff9 and `GetNewTime` at 8cdffa, and
  Frontend_PC.cpp's `oldOption` at 8ce005, after its `oldMouseOption` at 8ce004.

Then look for the byte's value among the next unit's initialised globals in libGTASA. datL (#3715) found 8a6161's
`FF`: it's libGTASA's `CTheScripts::m_nMenuIndex = 0xff` (script.cpp:205), the only initialised `.data` libGTASA's
script.cpp has. It isn't placed yet, as it needs a declaration in script.h, which costs 2 symbols in two count-fragile
units (cwpredict: Camera's 518500 and PedGroup's 5f8180 differ). The search over all of libGTASA's globals is in
[11-21-1433](2026-11-21-1433-an-unread-run-between-two-units-data-can-be-a-libgtasa-global-that-nothing-on-pc-reads.md).
