# Invented locals against the DWARF: half go, renames are free, and a scalar's scope is free where a CVector's isn't

Family: locals

**Symptom:** a matched function declares locals libGTASA's DWARF doesn't list, or lists under other names or in
another scope, and Android's text doesn't share the difference.

**Try:** list each function's own locals against the DWARF's (loc's lsweep.py: our text spliced into Android's file
with r15c, Android's own file compiled the same way so shared differences drop out). loc, loc2 and loc3 (#3492,
#3494, #3497) went through ~11,000 of 17,042 matched functions:

- **Removal.** 150 functions not held by others had an extra local Android doesn't share. Of 21 tried, 11 had a form
  without it that keeps cl's bytes (AEDoor and AEFire's AudioEvent, AddSayEvent's CurrentContext, the UpdateParameters
  volumes as Android's MIN/MAX, GetCurrentZoneLockedOrUnlocked's i and j, ...); 10 didn't, and #3492 tagged 13
  functions under #3489 where cl needs the local.
- **Renames.** Many "extra" locals are our names for DWARF-named ones; look at the missing list including the misses
  Android shares (`p`, `b`, `pCopy`, `CarNodeIndex`, `wprime`). About 25 functions in #3492 and 30 in #3494 took the
  DWARF's names with the same bytes, and re-sweeping the changed functions left differences only in tagged ones.
- **A scalar's scope.** Moving a loop counter between function and block scope kept cl's bytes in all 6 tried
  (among them `ClearSimButtonPressCheckers`, `CModelInfo::GetModelInfo`'s two block `i`s, and three `for (int i` made
  function-scope `int i;` in Events.cpp, `CInformGroupEventQueue`'s among them):

  ```diff
  -    for (int32 j = ms_lastPositionSearched; j >= 0; j--)
  +    for (int32 i = ms_lastPositionSearched; i >= 0; i--)
  ```
- **A CVector's scope isn't.** `CPointLights::RenderFogEffect` (7002d0): the DWARF declares `CVector EndPoint,
  ScreenCoors;` at function level (line 367). EndPoint there, not in the directional branch, changes cl's frame
  (1315 bytes), and ScreenCoors as a CVector rather than an `RwV3d` swaps two registers in the second branch's CamDist
  (2 bytes), so both stay tagged #3489.

Two more from loc3: a temporary the DWARF lacks can be held by an existing DWARF local (RenderFogEffect's `CamFade`
went: `I`'s location list, d15, holds the fade, `I *=` at 581:14), and cl can need a named float local for an
int-to-float conversion used across statements (RenderFogEffect's `fX`/`fY`, not in the DWARF: without them cl drops
the store of LoopY's float into its slot and differs from +0x260, tagged #3489):

```cpp
float fX = LoopX, fY = LoopY;
RelX = fX - aLights[Light].Coors.x;
```
