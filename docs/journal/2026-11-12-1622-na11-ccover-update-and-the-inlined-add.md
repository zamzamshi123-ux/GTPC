# 2026-11-12: na11, CCover::Update and the inlined CPtrListDoubleLink::Add

**Done:** followed na6's lead on `CCover::Update` (6997e0, #269, 6 bytes: the vehicle loop's Magnitude sums y, z, x).
The lead was that the original inlines `CPtrListDoubleLink::Add`, and an inline's locals would make up the 26 valued
locals the draft needs. Our PtrList.h already has Android's inline Add, word for word. Android's
`m_ListOfProcessedBuildings.Add(pBuilding)` stays a call (27 bytes), `__forceinline` too: a callee with a `new` isn't
scored at all in a caller with no EH, and the original has none. Given an EH local for the test, it inlines and leaves
the probe threshold exactly where it was (22 with that local, with or without Add). So the inlined Add isn't the
missing count, and the written-out node, as the draft has it, is what gives the original's bytes there.

**Learned:** the /FAs listing shows the mechanism (docs/symptoms/2026-11-12-1622). C2's temporaries start at tv819 for 0
to 25 probes and at tv851 for 26 to 57, and they go on up by 32 for every 32 probes. Only the 819 band gives the wrong
order: at 851 and above it's right up to 224 probes, and so is a copy without the object loop (tv670). The draft is
6 symbols short of the next step. What counts: dead locals anywhere in the body, and in an inline's body. What doesn't:
an empty inline's parameters, declarations ahead of the function, Android's `Int32 i;` and its single `if`. A class
local with a destructor brings 4. That matches the maintainer's il2 finding: the allocator is the same either side,
and only the tv numbers move. PR #2019's bracketed `Magnitude` makes this function worse (13 bytes).

Also took `ComputeAvoidSphere` (672080) and gave it back without trying anything, as none of its calls is an inline
written out by hand.

**Decided:** no change to the code. Six or more dead locals would match, but they'd be a FAKEMATCH with no natural
reading. The draft's comment now has the measurements.

**Next:** find 6 or more symbols the original has. They have to come from whole locals or from inline bodies with
locals that we don't have (not parameters, and not the Add). Compare which inlines' bodies have locals in our headers
against Android's for Update's callees: GetMatrix, the pools' GetSlot, operator-, GetSector, AdvanceCurrentScanCode.
Each of these is the same as Android's today.
