# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Control (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for
`src/Game/Control`, comments only.

Accepted (28 sites): carctrl.cpp's two clamp tests (#3901), operator+'s operand order (#3487) and the clears' order
(#3014); conversations.cpp's else after the distance return (#3818; its duplicate tag went in #4032); entryexits.cpp's
GetEntryExit call (#3464); garages.cpp's GetState and SetBodyDirtLevel calls (#3473); pathfind.cpp's `for` (#3818),
second Node (#3489) and CandidateLink (#3818); pedpath.cpp's `while` loops (#2181); pickups.cpp's missing unused local
(#3818) and bracket (#3091); replay.cpp's declarations at the block's top and `Dir *= 0.25f` (#2748); roadblocks.cpp's
four RandomRot brackets (#2751); script.cpp's operand order (#1118); script11.cpp's direct reads (#3464) and pMemory
(#3818); script12.cpp's and script13.cpp's declaration places (#3818); script5.cpp's direct read (#3473);
script8.cpp's repeated GetModelIndex (#2814); script9.cpp's declaration place (#2933) and if/else (#3818).

Kept (unreadable): carctrl.cpp's pads (#2104's eleven unused locals, #3014's five) and UpdateCarOnRails' dead debug
block (#2730); replay.cpp's dead CamPos read (#2748) and PlayBackThisFrameInterpolation's parts (#2781:
ScaleAllForced's pointer-arithmetic references, the self-comparison, the triple packet read, the 34-term probe);
roadblocks.cpp's dead flag block (#2751) and always-true `bTrue` test (#3175); script7.cpp's eight unused locals
(#2351); script9.cpp's tube colour read from COLMISSIONTORUS (#4010), which a reader can't follow without the comment.
