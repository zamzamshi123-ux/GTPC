# A pointer-member call at the statement's column is a macro; at the method's column, a plain call

Family: calls

**Symptom:** a member call through a pointer, `p->RegisterReference(&p)`, has its libGTASA row at the column where the
statement starts, where our text compiled with r15c puts it further right. carai.cpp:1841:2 is
`pTargetVehicle->RegisterReference(&pOurVehicle->AutoPilot.pTargetEntity)`, whose method name would be at 18.

**Try:** read the call's column against its method name's. libGTASA's clang puts an ordinary pointer-member call's `blx`
at the method name's column; a call at the statement's start column is a macro, whose tokens all take the macro
name's column. mac4 found it for RegisterReference (360 of 363 compared calls at the statement column, #3446), and
mcol checked every member call (#3466): of 6362 calls with one `blx` on the line, 5525 sat at the method name, 154 at
the object's start, and 141 of those 154 were RegisterReference (121) and CleanUpOldReference (20). They're the only
family; after #3452 and #3454 converted 280 + 140 and 136 sites, 12 calls were left at the object column. The macros,
in Entity.h, take the call's own operands and add no cast, so no symbol in any unit, and every site kept cl's bytes.
`CEventLeaderEnteredCarAsDriver`'s constructor, one of #3466's, has its call at Events.h:1951:4, its sibling stores
at 3 and tests at 6:

```cpp
#define REGISTER_REFERENCE(p, pp) (p)->RegisterReference(pp)
#define CLEAN_UP_REFERENCE(p, pp) (p)->CleanUpOldReference(pp)

        m_pVehicle = pVehicle;
        if (m_pVehicle)
            REGISTER_REFERENCE(m_pVehicle, (CEntity **)&m_pVehicle);
```

Three things that aren't the signal:

- **The object's load.** clang gives an ordinary call's `this` load the call's row too (TheText.Get 307/307,
  IsSoundBankLoaded 162/162), so only the call's own column counts.
- **An inlined callee.** It has no call row and libGTASA's DWARF has no `DW_AT_call_column`, so a single
  statement-column row on an inlined call is just the object's load: SetFlag, ClearFlag, Delete, SetBlendDelta,
  SetEventResponseTask, UpdateRwMatrix and SetUsesCollision looked like families, and every one of their sites is
  inlined. Check for an inlined subroutine on the line first.
- **A void call on a global object.** r15c compiling Android's own unchanged Camera.cpp puts
  `TheCamera.SetColVarsVehicle(...)` at 3768:5, the statement column, as libGTASA's 4705:2 is (lds, #3482). Compile
  Android's text before calling a statement-column call a macro; the RegisterReference reading stands, as our compiled
  pointer calls landed at the method column.

llvm-symbolizer over every `blx` address (mcol's blscan.py) reaches calls inside inlined header code, such as Events.h's
eight inline constructors, that line-diff's tables never compare.
