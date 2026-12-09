# 2026-11-29: #3750 (rmw) RemovePathRegion held by a zero-symbol invented reference (FAKEMATCH #4382), replacing #4216's Shutdown block

**Asked (maintainer, with the user's ruling "Yes, FAKEMATCH + payment"):** land the pathfind form from
[the earlier entry](2026-11-29-1806-rmw-the-remove-wrappers-waits-no-backed-cause-removepathregions-own-il-must-differ-and-removeanimations-wait-is-taskanims-side.md)
as a FAKEMATCH, with a backed count payment for AEPoliceScanner's PlayLoadedDialogue (4e6f60) if it needs one.

**Done:** no payment was needed. The spellings measured before (`if (0) RemoveScript(index);`, `(void)&RemoveScript;`)
each add one symbol to the `.pch` from Streaming.h:222 on (il-dump: PlayLoadedDialogue 13530 → 13531, everything after
CPool<ColDef>::GetSlot one later). A top-of-file shift can't stand in for that, because 4e6f60's keys sit on both sides
of the edit. So I looked for a spelling with no symbol that still holds the wrapper:

| spelling in RemovePathRegion's body | symbols | holds it (black box) |
|-|-|-|
| `if (0) RemoveScript(index);` | +1 | yes |
| `if (false) RemoveScript(index);` | +1 | |
| `(void)&RemoveScript;` | +1 | yes |
| `RemoveScript;` | 0 | no (dropped from the IL) |
| `RemoveScript(index + RESOURCE_ID_DAT - RESOURCE_ID_SCM);` (stw's P1b) | 0 | yes, but a nested inline the DWARF doesn't have |
| **`0 ? RemoveScript(index) : RemoveModel(index + RESOURCE_ID_DAT);`** | **0** | **yes** (`ReqR RemS f0 f1 f2 RemR Sh Up`) |

The conditional is the form: the dead arm is folded away, so the bytes are the plain call's, and the reference holds the
wrapper a round. It lands at src/Game/Renderer/Streaming.h:222, tagged `// FAKEMATCH (#4382)`, and #4216's dead block in
CPathFind::Shutdown is removed (CheckGrid's stays). The cleanup issue #4382 (`cleanup`, `ai`) says what's proven: the
original's wait, that only the wrapper's own IL can hold it, pathfind is its only user, and RemoveScript's copy is kept
from streaming.obj. It also says what isn't: the reference and its target are invented.

**Measured** on main 848f2d52f, against the branch merged onto it:

| | main | this |
|-|-|-|
| build | matches | matches |
| moved copies (seq2) | 177 | 176 |
| own functions out of place | 0 | 0 |
| LINK 7 `.text` in place | 0x425523 (99.47%) | 0x42679b (99.58%) |
| LINK 7 image, bytes differ | 30,024 | 24,867 (−5,157) |
| patched | 28,478 | 23,444 (−5,034) |
| `.bss` (bssdump) | | 0 of 473 objects differ |

pathfind.obj's copy comes out at 44e4c0's place and Shutdown at 450950 with no dead block. The count windows
(`count-windows.py --shifts -2:2`) are the same as main's for all 19 fragile functions. All 19 match at 0, and the tight ones keep their room: 4e6f60 is
-2..+0, ControllerConfig 52fe10 -0..+2, PedGroup 5f8180 -0..+2 and carctrl 430050 -2..+2.

After rebasing onto eb9121501 (with #4383 and #4384), the full gates passed again. The figures on that tree are:
- moved copies 175;
- LINK 7 image 23,471 bytes differ (22,048 patched);
- the same count-window map.

**Next:** a backed source for the wait would retire #4382. TaskAnims' hold is TaskAnims-side (#4374, own4's form).
