# Replay's case-5 probe is two probes: a dead GetSlot numbered in any class, and two pools of class-V terms

Family: flow

**Symptom:** a dead block with several parts is tagged as one probe, and the class swap
([11-25-1407](2026-11-25-1407-swap-only-a-code-less-tests-class-to-find-which-pass-it-steers.md)) says it steers the
late temporaries, so the hunt is for one live stand-in. CReplay::PlayBackThisFrameInterpolation (45f380, #2781):
case 5's `bool bDebug = false; if (bDebug) { int32 Pad0 = pPacket[1] + ... + pPacket[29]; pVehicle =
CPools::GetVehiclePool().GetSlot(VehicleRef); }` (replay.cpp:2349 on).

**Try:** split the block and swap each part's class on its own. esc (#4136, 2026-11-25, whole-file try-func) found:

| Case-5 block | Result |
|---|---|
| as tagged, class V | matches |
| `if (0)`, `const bool bDebug = false`, `if (1 == 0)` | 27 bytes from +3cb |
| no block | 26 bytes from +4f1 |
| GetSlot class L, terms class V (two blocks, either order) | matches |
| GetSlot class V, terms class L | 27 bytes from +3cb |
| GetSlot alone, class L | 26 bytes from +4f1 (= no block) |
| terms alone, class V | 27 bytes from +3cb |

The logs agree: the late temporaries start at `tv1600` with the block, `tv1536` under `if (0)` and `tv1440` with none.
So there are two parts. The terms, value-numbered only under class V, give two pools (+64). The GetSlot's inlined body
is numbered in case 5 under any class and leaves no code, which gives the other three pools (+96). Moved to the
function's end as class V, with 10 to 82 terms, the block never matches (27, 5, 14, 15 bytes), so the GetSlot part is
bound to case 5's place.

The terms have a live stand-in in principle, a repeated expression C2 merges
([11-25-1543](2026-11-25-1543-an-expression-written-twice-that-c2-merges-adds-early-temporaries-and-leaves-no-code-so-it-moves-every-late-number-by-whole-pools-only.md)).
The GetSlot has none: a live GetSlot in case 5 emits its code, and an unused call result is a pad. Natural repeats
measured: the twelve RwFrame stores through `RwFrameGetMatrix(RwCameraGetFrame(...))` instead of pFrame, 633 bytes
(0xdc4); the three products through OldScale, 686 bytes (0xd7c).

The same function's other tag (replay.cpp:2369, the rows scaled through `operator*=`): the header's own
`TheCamera.m_cameraMatrix.ScaleAll(OldScale)` is still a call, early 39 and weighted 111 against the inline threshold's
74, so the site's frequency is 0.072 where inlining needs at least 0.137. cfb's exit model moves a frequency by about 4%
per exit, so no loop shape gets there. The four accessors unrolled (`GetRight() *= OldScale` and so on) are 747 bytes
(0xdec), with no loop where the original has `cmp eax, 0Ch; jle`. CMatrix has no indexed row accessor, so every loop
over its rows is pointer arithmetic.

**Issues:** #2781 proved blocked (both tagged parts).
