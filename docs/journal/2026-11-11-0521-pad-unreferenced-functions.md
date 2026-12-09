# 2026-11-11: Pad.cpp's unreferenced CPad functions, InputHowLongAgo and EditString

**Done:** 13 of #38's functions match: `SetMapPadOneToPadTwo` (53ed70), `SetDebugCamPC` (53ed80), `LeftShoulder1Down`
(53edb0), `LeftShoulder2JustDown` (53ede0), `LeftShoulder2JustUp` (53ee00), `RightShoulder2JustUp` (53ee40),
`DPadUpJustUp` (53ee80), `DPadDownJustUp` (53eec0), `SelectJustDown` (53ef00), `ButtonSquareJustDown` (53ef20),
`SetInputOccured` (53f200), `InputHowLongAgo` (53f210) and `EditString` (541340).

**Decided:**
- Named by what they read, with Android's names for those fields: 53ee00 was labelled `CPad__LeftShoulder1JustUp` but
  reads `LeftShoulder2` (+0xa, +0x3a), 53edb0 `CPad__GetLeftShoulder1` but returns `bool` (`setne al`), which is
  Android's out-of-line `LeftShoulder1Down`, where its `GetLeftShoulder1` is an inline returning `int16`. 53ed70 and
  53ed80 store their argument in `m_bMapPadOneToPadTwo` and `m_bDebugCamPCOn`: Android's inline
  `SetMapPadOneToPadTwo` and `SetDebugCamPC`.
- They're defined out of line in Pad.cpp: nothing calls them, so no file could have emitted them as inline copies, and
  they sit among Pad.cpp's own functions. Android declares the JustUp/JustDown ones out of line without defining them.
- `EditString` (between `LittleTest` and `EditCodesForControls`, as in Android, whose body is `return NULL;`) types the
  letters, digits and space just pressed into the string, deletes the last character on Delete or Backspace, and returns
  NULL on Enter, up or down. It matched as first written.

**Learned:** the 13 declarations in Pad.h flip Stats.cpp's #1259 pad (`FindCriminalRatingString`, 3 bytes from
55a40f). The functions were accepted against a matching build made before the header change.

**Next:** 53fb60 (`Phase == 11`) and 541320 (`AverageWeapon / AverageEntries`) read CPad but have no name in Android;
541a60 (`mov al, 1`) has nothing to place it. The rest of Pad.cpp's list is other files' unreferenced copies.
