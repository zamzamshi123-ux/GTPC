# A local in a header inline costs one count symbol in every unit that reads the header, called or not

Family: tools

**Symptom:** libGTASA's DWARF gives a header inline a local that ours writes inline in an expression, the change keeps
the callers' bytes (try-func on each caller's file), and a count-fragile function in a unit that never calls the inline
breaks after it lands.

**Try:** price a header inline's new local with cwpredict or cwprobe over every unit that reads the header, not with
the callers. Under cl 13 a local in an inline body defined in a header is one more symbol in each unit's stream at the
header's place, as a local in a .cpp function is
([11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md)), whether or not the
unit calls the inline. lds12 (#3799) measured two DWARF locals:
`CGlass::GlassObjectKeepsOwnModel`'s `CAtomicModelInfo *pModel` (glass.h:87, the DWARF's glass.h:139) and
`CVehicleAnimGroupData::ComputeCriticalBlendTime`'s `const int animGroup` (VehicleAnimGroupData.h:147, the DWARF's
:215). Each gives its callers the same bytes and costs Init_overlay.cpp's 5bd830 one symbol (cwpredict: its literal keys
+1 per local). On e0e176ca8 Init_overlay had room for +3. After #3795's Pad.h declarations it had none (0..0 on
7da0de65e), and either local alone breaks 5bd830 at 0x5bda21. So both stay leads, waiting on a backed payment in
Init_overlay's stream.

pay13 (#3812) landed both (glass.h:79, VehicleAnimGroupData.h:146), +1 each in Init_overlay only of the fragile
units, paid with Android's RWMBR includes in Init_overlay.cpp. aud23 (#3816) found that payment unbacked for PC
([11-22-1527](2026-11-22-1527-androids-rwmbr-renderware-includes-are-mobiles-source-build-so-theyre-no-backed-count-payment-for-pc.md)),
so until a backed one replaces it, the two locals' room rests on a pad.
