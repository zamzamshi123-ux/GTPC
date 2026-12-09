# libGTASA can't see a call to an empty inline, or a virtual call on `this` in a constructor

Family: calls

**Symptom:** the PC original has a copy that proves an inline was called, and you look in libGTASA's DWARF or line table
for the call. clang r15c, with libGTASA's flags, leaves no trace of a call to an empty in-class inline: no row at the call's
line, and no `DW_TAG_inlined_subroutine` (a probe with `void Init() {}` called between two stores, fm/evi/t1/e.cpp). It
also emits no `DW_TAG_call_site` at all: libGTASA's only two are GNU ones in GCC-built libgcc code. Neither build shows
the call, so for #4255's ClearDecisions and #4262's CMousePointerStateHelper::Init the most libGTASA can show is room: row-less lines where
the call could go (LoadDecisionMaker 3078-3080, SetDefaultPreferences 2667-2672).
An unqualified virtual call on `this` in a constructor is invisible too. LLVM devirtualises it after the vtable store
and folds an inlined `return <constant>` into the store's immediate. Android's TaskPartner.cpp compiled with
`m_taskType = GetTaskType();` gives an object identical to the one with `m_taskType = CTaskTypes::TASK_COMPLEX_PARTNER_DEAL;`
(code, line table with columns, `.debug_info`), on armv7 and arm64. The store keeps the statement's row at the `=` (675:13).

**Try:** don't read "the row is the constructor's own line" as "the source has the constant". Compile both forms
with r15c and diff the whole objects. The qualified call (`CTaskComplexPartnerDeal::GetTaskType()`) is the one libGTASA can
tell apart. clang's front end emits a directly called inline at its first use, so its COMDATs come out first in the
object, where libGTASA's don't. cl 13 treats the unqualified call in a constructor as direct, so on PC it places the copy at
the header's place. That made `m_taskType = GetTaskType();` the one plain form both binaries accept (#4269, evi).

**Reproduced** (aud114, #3750 7225423274, on Android's TaskPartner.cpp at gtasa-android-matching 5e778eb, three
versions differing only at its lines 403, 471, 589 and 830, compiled with evi's `acc2.sh` and `acc64.sh`): the constant
and the unqualified call give byte-identical `.o` files, whole, on both arches (sha256 74f806da… on armv7, bbdc733a…
on arm64), and so every `.debug_*` section is identical, `.debug_str` and `.debug_abbrev` included. The qualified call
puts the four GetTaskType COMDATs ahead of CTaskComplexPartner::GetTaskType, where libGTASA has Partner's at 536fb2,
then Deal::Clone, then Deal's at 53705c and on to Shove's at 537434. The empty-inline probe gives the same line table
with and without `gH.Init();`. When r15c can't tell two forms apart, the question is PC's, so measure cl 13's side
too: with the constant, LINK 7 has the four copies after their own classes' constructors (6841c0, 684250, 684300,
684740, at the vtable anchors) instead of first in TaskPartner.obj (681df0-681e20), TaskPartner.obj leaves the
original's address (`.text` objects 755 → 754) and `.text` in place drops from 94.58% to 94.35%. Only the call fits PC.
