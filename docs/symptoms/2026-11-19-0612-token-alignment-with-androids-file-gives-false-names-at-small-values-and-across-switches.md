# Token alignment with Android's file gives false names at small values and across switches

Family: tools

**Symptom:** the enum passes name our numbers by aligning each file with Android's same file token by token (difflib over
the two token streams: the whole file, then each switch's case blocks keyed by case value where PC reorders the cases,
then a pass treating our number and Android's name as the same token), keeping a name only where libGTASA's DWARF gives
it the same value and the name is visible in the unit (#3385, #3391, #3400). That got about 390 names into
AEScriptAudioEntity.cpp at once, but the value check passes wrong names too: the false hits came at 0, 1 and 2, values
most enums have, and case blocks keyed by value pair up different switches that share labels. tok2's dropped hits
include an `RwD3D9SetTextureStageState` stage of 1 aligned with `rwRENDERSTATETEXTURERASTER` (1) and a `Say(..., 0)`
argument aligned with `STATUS_PLAYER` (0), and every case-block hit in Frontend_PC.cpp was another switch.

**Try:** read every hunk before applying it, and take a name only where the call or variable it lands in is the one
Android's name belongs to. A switch's cases go with the switch over the same variable in both files, not with whichever
switch has the same labels.
