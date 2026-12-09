# A vector given to IsSphereVisible stays unescaped, as its three-argument form is a header inline

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** after `TheCamera.IsSphereVisible(Coors, ...)`, the original reads Coors back from the value it was copied
from (operator+'s temporary, or registers loaded for the copy), where cl reloads Coors from its own slot. The registers
of the whole function then move round it: `CPathFind::GeneratePedCreationCoors` (44e790, 800 bytes) has `this` in ebx
for the original's edi, and the GetCoors pointers of the DistNode2 sum in ebp and ebx where the original spills them,
because the original keeps Coors' x and y in edi and ebp from the copy to the `*pResult` and FindGroundZFor3DCoord at
the end, and reloads `this` and Region after the loop. `CStuckCarCheck::Process` (465680) is the load-all-first copy of
docs/symptoms/2026-11-12-1520, for a vector that goes to `AttemptToWarpVehicle` and from there to IsSphereVisible.

**Seen:** our `CCamera::IsSphereVisible(const CVector &, float, const CMatrix *)` is defined in Camera.cpp, so cl takes
the reference as escaping. Android's Camera.h has it as an inline in the class, and its PC copy (420c40) sits with
GetNearClipZ and GetFarClipZ (420bc0, 420bd0) in carctrl.cpp's run of inline copies, next to the two-argument form's.
With its body moved into the class, Android's FRUSTUM enum moved into CCamera (the DWARF has it at Camera.h line 453,
just before the TRANS one), `#include "../Renderer/Draw.h"` in Camera.h (Android's has it), Game.cpp's own CDraw
declaration dropped, and the three rows moved to carctrl.cpp: 44e790 is 2 bytes off, 465680 matches, and
`CRunningScript::ProcessCommands100To199` (466de0) goes from 1918 to 1846. The other 60 drafts in files that use
IsSphereVisible don't move. The full build then differs in three functions only: the pads `CStats::ConstructStatLine` (#1259) and
`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask` (#1602), and `CCam::ProcessArrestCamOne` (518500), which has
none: it swaps `mov eax, nUsingWhichCamera` and `mov esi, [esp + 1Ch]` at its loop's latch. Its constant temporaries
show why: the inline's parameters and local and the enum put 15 more symbols ahead of `TheText`, which goes from
bucket 54 to 5 and is let go ahead of TheCamera, 5000, 8 and 0.3f instead of after them. Shifting the BUSTED string
and `nUsingWhichCamera` with 10, 30 or 49 declarations ahead of them doesn't help. The left 2 bytes of 44e790 are the
spill slots of the two x-term GetCoors pointers, `[esp + 10h]` for the first call in ours and the second in the
original, and don't move with 1 to 56 declarations, the declaration order of the floats, or DistNode2 declared where
it's assigned.

**Try:** once ProcessArrestCamOne can take the count (a pad, or a form that doesn't depend on TheText's bucket), make
the header change above. Elsewhere, where a local passed by `const` reference is reloaded after a call and the original
isn't, look for the callee's body: cl treats the address as kept only when it can read a body that passes nothing on.
