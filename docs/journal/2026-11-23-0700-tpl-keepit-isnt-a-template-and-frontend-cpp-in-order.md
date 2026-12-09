# 2026-11-23: #3750 (tpl) the templates that hold callers back: KeepIt isn't one, Frontend.cpp in order

**Asked:** after nam's LoadDataFromWorkBuffer (#3884), find the other templates that hold PC functions back, and why
savegame_overlay.cpp's CRadar::Load and CEntryExitManager::Load still come out in the first pass.

**Census** (main at aa265fd5d: `link7.py --compare` 842 of 11810 functions out of place, in 147 of 470 objects):
- Function templates in src/: GenericGameStorage.h's `LoadDataFromWorkBuffer` (nam, #3884) and Frontend.cpp's
  `KeepIt`, the identity inline of FAKEMATCH #2970's probe. No member templates, and none in RenderWare's C.
- Class templates: CPool (Pool.h, and carctrl.cpp's explicit instance of `CPool<CVehicle, CHeli>::GetIndex`),
  CLink/CLinkList (LinkList.h), CStack (gtastack.h), CStore (Store.h), CTaskComplexSeekEntity<T> and
  CTaskComplexSeekEntityAnyMeans<T> (TaskSeekEntity.h; members defined in script9.cpp, script10.cpp, TaskGoTo.cpp,
  TaskGangs.cpp, PedGroup.cpp). Each is a template on PC too: the exe's names are `?$CPool@`, `?$CLinkList@`,
  `?$CStack@H$0BA@`, `?$CStore@`, `?$CTaskComplexSeekEntity@VCEntitySeekPosCalculator...@@`, with one copy for each
  type, so none of them is made plain.

**KeepIt:** PrintMap (575130) was one of Frontend.cpp's 7 out of place, held to the end of the unit for the
template's instance, where the original has it in place. As `inline Int32 KeepIt(Int32 x)` (PrintMap's `i` is an
Int32) every function's bytes are the same (try-func 0 failed) and PrintMap comes out in place: 7 to 6. The tag stays
#2970's: the probe is as invented as before, only no longer a template. reorder.py then finds an order with 1 of 44
(DrawWindowedText left), written.
`link7.py --compare` on 17790ff6f: 817 of 11810 functions out of place in 147 of 470 objects, to 811 in 147;
COMDATs from another object 7 of 16173 both times; `.text` objects laid out as the original's 659 of 880, by input
section group `.rdata` 274 of 336, `.data` 216 of 218, `.bss` 239 of 241, all unchanged. Every gate passed, with
`gen-ide.py --check`.

**savegame_overlay.cpp's two** (CRadar::Load and CEntryExitManager::Load) aren't a template of ours: CPool is PC's
too, and what differs is where the precompiled header's instance of CPool<CEntryExit>::GetSlot comes; that's measured
and taken up apart (tpl's next entry).

**Learned:** a function template's instance is compiled at the end of the unit, so an invented helper written as a
template holds its callers back, as nam's LoadDataFromWorkBuffer did; the original's order shows it wasn't PC's form.
The class templates are PC's own, so their members' waits are the original's too, except where the precompiled header
instantiates one.
