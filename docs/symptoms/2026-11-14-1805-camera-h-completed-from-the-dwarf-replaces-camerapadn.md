# Camera.h completed from the DWARF replaces Camera.cpp's CameraPadN

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** `Process_DW_HeliChaseCam` (51a740) needed 30 `struct CameraPadN;` ahead of `extern CHeliCamSettings
gHCM[1]` (#2103). With Camera.h's CCamera fields, CCam and CCamera method declarations, the whole collision-settings
enum, `SCamColVars` and `CHandShaker` as the original's DWARF declares them, and CCam's alignment-only `_pad0e` gone,
gHCM is at 19 mod 64 with no pad and HeliChaseCam, `Process_DW_CamManCam` (51b120) and `ProcessArrestCamOne` (518500)
all match (pad counts that work: 0, 45-47, 52-63). With `_pad0e` still in, gHCM is at 20 and no pad fails by 4 bytes.

The windows: gHCM 0-2 or 7-19, gHandShaker 21-63 (at 62). CCam's three bump statics (out of `#ifdef NONMATCHING`) and
the `PED_MAX_ZOOM_IN`/`OUT` enums, which the DWARF also shows, add 9 and take gHandShaker to 8: CamManCam is then 109
bytes off at every CameraPadN count, since the pad comes after gHandShaker.

**Try:** a header the DWARF shows more of moves every pinned symbol after it at once; measure each with
`tools/il-dump.py` before sweeping. The same change flipped and then unflipped EventHandler's 4c27d4,
ControllerConfig's 52fe10 and Stats' `ConstructStatLine` along the way, so build after each step.
