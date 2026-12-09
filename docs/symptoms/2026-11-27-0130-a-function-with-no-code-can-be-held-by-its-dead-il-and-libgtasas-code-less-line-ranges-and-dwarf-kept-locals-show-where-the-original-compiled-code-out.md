# A function with no code can be held by its dead IL, and libGTASA's code-less line ranges and DWARF-kept locals show where the original compiled code out

Family: calls

**Symptom:** a function that compiles to a bare `ret` (or has a body that doesn't explain its place) comes out in cl
13's first pass in ours and in a later pass in the original. Nothing in our text holds it. doc59's census counted six
such code-less functions among the 21 "held in the original"
([11-26-1812's census](2026-11-26-1812-a-function-the-original-also-held-with-pass-mates-on-both-sides-in-our-order-and-libgtasas-has-no-definition-order-lever.md)).

**Try:** first check that it really has no code, then read libGTASA for compiled-out code.

- **Not code-less after all.** AEPedSpeech's GetSexForSpecialPed (4e4260) is `mov al, 1; ret 4`. h0 (#4211) defined it
  after GetSexFromModel, as libGTASA does (libGTASA's AEPedSpeechAudioEntity.cpp :1917 after :1879), and wrote its
  `return true` out in the special-ped arm (main's AEPedSpeechAudioEntity.cpp:824-829). A call or an inline of the later
  function makes GetSexFromModel wait
  ([11-26-1812](2026-11-26-1812-inlining-an-own-function-defined-later-in-the-file-makes-the-caller-wait-as-calling-it-does.md)).
  The move alone gives 2 out of place, the written-out return alone 1, and both 0 of 64. Untagged: an inline's
  expansion written out (aud90).
- **Dead IL holds.** h0 measured it on the others with diag.py: cl 13's front end builds IL for code that C2 then
  deletes, and a reference in it holds the function as a live one would. That goes for an `if (0)` block and a block
  behind a constant-false local that cl folds later. A call to a later or held own function holds it. So does a header
  inline from the unit's late batch (CPathNode::GetCoors in pathfind, `CVector(float, float, float)` in Range2D and
  Range3D). A call to an external function doesn't, and neither does a constructor that isn't late in that unit (the
  CVector constructor in pathfind). cl 13 removes empty counted loops entirely, and it doesn't fold `Node < 0` on a
  counter that starts at 0.
- **libGTASA shows where code went.** clang compiled the same code out (so it was C, not `#if 0`), and left:
  - a code-less line range inside the body (all of these are libGTASA's lines): pathfind.cpp 2220-2363 (CheckGrid,
    rows only at 2209, 2217, 2219 and 2364) and 5982-5991 (Shutdown), TxdLoad.cpp 507-611, Shadows.cpp 4383-4443,
    glass.cpp 149-163, and Range2D/Range3D DebugShowRange's lone `bx lr` at :90;
  - often the dead block's locals in libGTASA's DWARF, with no location or a constant value: CheckGrid's Neighbours, Node1,
    Node2, IsolatedNodes and bAssertAtEnd, TxdLoad's filename, i, pZero and dirInfo, and Shadows' SpriteCoors to Blue.

  hla confirmed the hold with diag in 4 of 4 cases (TxdLoad, Shadows, glass, pathfind's Shutdown).

What landed: GetSexForSpecialPed untagged; seven `if (0)` holds whose content is guessed, now tagged FAKEMATCH (#4216)
because emission order isn't K's proof
([11-27-0130's K limits](2026-11-27-0130-class-k-needs-proof-in-the-functions-own-bytes-or-a-use-only-emitted-artifact-and-emission-order-alone-isnt-that-proof-as-k-is-written.md)).
Main's pathfind.cpp:637-644 has the CheckGrid one:

```cpp
// FAKEMATCH (#4216): the dead block only holds the function in cl's second pass. ...
if (0)
{
    IsolatedNodes++;
    CDebug::DebugLine3D(pNodes[Region][Node].GetCoors(), pNodes[Region][Node].GetCoors(), 0, 0);
}
```

Left alone: pathfind's EmptyPathFindFunction (452f90). A dead `ThePaths.LoadPathFindData(0)` or
`SwitchPedRoadsOffInArea(...)` puts it in place, but neither libGTASA nor Android has a counterpart. It sits right
before pedpath.cpp's first function (452fa0), so it may be pedpath.cpp's first definition, which is a config
question for the maintainer. PlayerPed's nullsub_409 (60b640) is held by a dead `LOSBlockedBetweenPeds(NULL, NULL)`
or `FindPlayerPed(0)->GetPosition()`, with no counterpart anywhere.
