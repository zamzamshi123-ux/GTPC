# 2026-11-24: symptoms from the mod-64 Camera wrap, the RW homes, the live unroller store and the pad-payment measurements (doc46)

**Done:** I wrote up our merged PRs since doc45's #4091 and two passes that opened no PR:

- merged PRs: rwv #4089, aud48 #4090, c2t #4092, rwd #4094, cmk #4095 and aud49 #4096;
- no PR: pd3 (honest payments for six pads, none found) and aud50 (the audit of #4095).

Almamu's own passes aren't documented here. The branch started from main 8398fd772 (#4095) and was fast-forwarded to
50d0dba47 once #4096 landed. Every line of ours I cite was read on 50d0dba47. The numbers come from the passes'
result files, logs and issue comments, which I re-read: the commute lines in pd3's roadblocks log, aud50's cwprobe
--full output, the SDK headers' "Automatically derived from" lines and Android's skidmarks.cpp setters.

New files (`2026-11-24-1647-`):

- **the mod-64 wrap (tools):** cmk's subset sum over il-dump deltas, the landed +54 set, and the lead for round 2.
- **split moves (tools):** an extern or home for a global the unit defines between two keys moves only the keys ahead
  of the definition, which breaks 51b850's order window. cwpredict misprices both this and some header externs.
- **include moves behind an all-pulling first include (tools):** PedGroup's World.h and Stats' StatsDisplayList.h.
  aud50 found both readable.
- **the fragility table after #4095 (tools):** EventHandler, train, PedGroup and ControllerConfig have no upward room,
  Stats and carctrl none downward, and Camera only -2. Anyone changing a shared header has to measure every unit.
- **the live unroller store (loops):** c2t's by-index U store and the positions it measured, and aud49's ruling that it
  still steers (the #2732 tag is back).
- **split members at first reference (order):** pd3's roadblocks numbers, ranks 32 x n, and train's Magnitude2D pools.
- **a used local is a bracket pair (locals):** pd3's CastShadowEntityXY measurement. Hoisting a getter changes code.
- **direct reads for getters (order):** c2t's UpdateCarOnRails, where each rewrite drops one pool and two drop only one.
- **RW homes (tools):** the SDK's derived-from lines name the per-module headers. rwd's 26 new headers, with 20
  backed that way, and the four VC6 fragile functions as the only limit.
- **setne vs branch (flow):** rwv's lock block replaces #2726's goto.

Extended: 11-21-1958 (alias rows), with aud48's rule that a caller following its definition leaves the old decorated
name's row unused.

Re-pointed: the cites in the 2026-11-23 and 2026-11-24 symptom files were moved from 9dc06b1e8 to 8398fd772 with
doc45's `repoint3.py` (48 cites). Four more were done by hand, three of them already stale before #4095: Camera.cpp:6946
and 7650/7677 (CMaths::Tan's half), Vehicle.cpp:6148/6164 (colR) and PedGroup.cpp's VisibilityPlugins.h include (one
line off). A cite pinned "on main 4365b7fd8" was left as it was.

**Learned:**

- A window's room is mod 64, so "no room" is never the whole answer. The question is whether some honest set sums to
  64 minus the room.
- cwpredict is a first guess for header moves. Where it matters (split moves, externs in other units), the per-move
  il-dump is the measurement.
- A live form that exists only for the compiler still steers (aud49). Swapping dead code for live code isn't payment
  on its own.

**Next:** cmk2's #4061 round 2 (ConvertPedNode2BoneTag and the EventHandler group) when it lands.
