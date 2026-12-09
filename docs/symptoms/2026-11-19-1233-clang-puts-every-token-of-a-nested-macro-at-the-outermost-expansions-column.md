# clang puts every token of a nested macro at the outermost expansion's column

Family: tools

**Symptom:** a read through an SDK-style slot macro, `*SLOT(x)`, has two columns when r15c compiles our text (the
`*` and the macro's name), where libGTASA has every instruction of it, the slot's address and the load, at one column:
the `*`'s. Likewise a written-out `CTimer::m_UserPause || CTimer::m_CodePause` gives a column per operand where
libGTASA has both loads and both branches (11 to 13 instructions) at one.

**Try:** a macro holding the whole expression, dereference included. r15c maps every token of a nested expansion,
the arguments too, to the column of the outermost macro, so the inner macro's own column disappears (mac2, #3432):

```cpp
#define RPANIMBLENDCLUMPDATAPTR(clump) (*RPANIMBLENDCLUMPDATA(clump))
CAnimBlendClumpData *pClumpData = RPANIMBLENDCLUMPDATAPTR(pClump);   // was *RPANIMBLENDCLUMPDATA(pClump)

#define TIMER_PAUSED (CTimer::m_UserPause || CTimer::m_CodePause)
#define TIMER_NOT_PAUSED (!CTimer::m_UserPause && !CTimer::m_CodePause)
```

Compared sites: 33 for `RPANIMBLENDCLUMPDATAPTR`, 18 and 6 for the env and spec map pipes' `ENVMAPPIPEDATAPTR` and
`SPECMAPPIPEDATAPTR`, 21 for the pause tests, 30 for the Fx `FX_DIV256`/`FX_DIV64`/`FX_DIV32767` unpacks, all on one
column. A negated test needs its own macro: the rows put its code at the condition's first column, where
`!TIMER_PAUSED` has it one column on (after the `!`). Under cl 13 the macro forms kept the bytes at all ~110 sites,
`!A && !B` for `!(A || B)` and the x87 Fx divides included. The names are invented and marked "real name unknown". One
macro's expansion having one column is [11-14-0248](2026-11-14-0248-a-macros-expansion-has-one-column-a-written-out-sum-has-one-per-operator.md).

**A store through such a macro (lds20, #3976).** `CCustomBuildingDNPipeline::pluginExtraVertColourDestructorCB`
(5d6d30) reads the geometry's night and day colour tables. libGTASA has each read's whole load, the plugin offset's
global and the slot, at one column: 422:19, after `\tRwRGBA *pTable = `, and 428:11, after `\tpTable = `. Through the
existing `DNGEOMNIGHTCOLTABLE` and a new file-local `DNGEOMDAYCOLTABLE` (named under #3299 and marked "real name
unknown"), r15c gives :19 and :11, where the written-out `DNGEOMEXTENSION(pGeom)->m_p...` gave :43 and :35. The NULL
stores through the same macros put the slot's address at the macro's column and the `str` at the `=`. libGTASA has the
`=` at 425:31 and 431:29, one column right of ours (:30 and :28): a macro or argument name one character longer
would give that, and the original's names aren't known. `pTable`'s list is the same, and cl 13 gives the same bytes
(CustomBuildingDNPipeline.cpp:34-37, 545-556).
