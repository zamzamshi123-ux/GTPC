# A column that stays put whatever the block's depth is the line's own mixed whitespace

Family: tools

**Symptom:** libGTASA's rows put one kind of statement at the same column in function after function, whatever the
block it sits in, and that column doesn't fit a tab per level. It reads like an extra token ahead of the statement or a
nesting level the text lacks. reg's REGISTER_REFERENCE sites (#3452) left 47 calls 3 columns past our statement column,
and reg2 (#3454) found the call at column 6 in nearly all of them, with tests at 5 (`if(` at depth 1: Events.cpp,
TaskCar), 6 (`if (`: TaskBasic's IK and Sunbathe) or 8 (MedicTreat, FollowLeaderInFormation, PedToFlee):

- `CTaskComplexMedicTreatInjuredPed`'s destructor has its depth-2 statement at column 8 and its depth-3 store at 12,
  and both CleanUpOldReference calls at 6 (rows 330:8, 332:6, 334:8, 336:6), two columns before the depth-2 column. A
  token ahead of the call can't move it left.
- One body mixes both: `KnockOffBike`'s constructor has identical `if (m_pX) REGISTER_REFERENCE(m_pX, ...)` pairs at
  5187:6 and 5192:3; Sunbathe has 2699:6 and an ordinary statement at 2703:3 in one block; StealCar's destructor 4587:3
  and 4592:6.
- A macro puts every token at the macro name's column, and a plain member call sits at the method name, far to the
  right, so no spelling of the object (`this->`, a cast, a qualifier) moves a call to 6.

**Try:** read a column like that as the line's own leading whitespace: 6 is 5 characters, a tab and 4 spaces, which
looks like two tabs in a 4-wide editor. Each line's column follows its own whitespace, so a fixed column at every
depth is mixed indentation, not a code-less token or level. The sites stay as written (the source is clang-formatted
and can't carry the original's whitespace):

```cpp
    if (m_pAmbulance)
    {
        CLEAN_UP_REFERENCE(m_pAmbulance, (CEntity **)&m_pAmbulance);
    }
```

A space-indented region shows the same way: Camera.cpp's `UpdateTargetEntity` has its `if` at column 9 and its body at
13 (the member at 15058:29 is 13 + 16), so 13 is the statement column there (7184, 7186). Where a function's statement
columns don't step by one per level (CTaskSimpleJump::ProcessPed's 1903 `!` at 12 and Launch at 13 beside a
tab-indented 1894; HasQueueTailArrivedAtSlot's 1147:9 from 4 spaces against 1079:5 from a tab), vdep and spl2
(#3457, #3465) counted only evidence that doesn't use columns: code, DWARF scopes, location lists and line order.
Mixed tabs and spaces between lines are [11-14-0429](2026-11-14-0429-the-originals-files-mix-tabs-and-spaces-so-check-a-columns-depth-on-a-neighbour.md);
this is the same thing inside one line's indent.

**Relative columns still work in such a function (aud37, #3981).** Where the indent can't be read, the gap between two
columns on one row still can, as it doesn't depend on the line's whitespace. `x == NULL` puts its compare at the `==`,
the operand's length plus one to the right of the operand. `!x` puts it at the `!`, left of the operand. In
`CShadowCamera::Create` (705b60), whose original lines mix tab and space indents, the raster test's `cbz r0` is at 77:7
and the texture test's `cmp r0, #0x0` at 85:16. As `raster == NULL` the compare would sit 7 columns right of where
`raster` starts, and as `m_pShadowTexture == NULL` 17 right of where the member starts, so their operands would have
to start at column 0 or less. So both tests are `!x` whatever the indentation (RealTimeShadow.cpp:52, 60). The depth
after both tests checks out the same way: tab lines (82:4, 84:21 and :23) and space lines (90:13, 91:13, 93:13 and :35)
both put the statements at depth 3, where a nested form would need 4 or 5.
