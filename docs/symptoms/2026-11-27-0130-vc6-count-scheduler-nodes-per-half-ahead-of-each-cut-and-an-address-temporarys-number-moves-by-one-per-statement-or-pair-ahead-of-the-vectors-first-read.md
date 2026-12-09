# VC6: count scheduler nodes per half, ahead of each cut, and an address temporary's number moves by one per statement or pair ahead of its vector's first read

Family: floats

**Symptom:** a VC6 RenderWare function with two alike halves (x and y) matches only with nested bracket piles. The
total node count looks right, but one half is off. Or every count is right and two products still come out in the other
order. Seen in bacamera.c's view-matrix builders: CameraBuildParallelViewMatrix (7ef1f0) and CameraSync's
CameraBuildPerspViewMatrix (7ee5a0), both under #2291.

**Try:** count each half's nodes ahead of its own cut, then fix the address temporaries' numbers modulo 4.

- **Per half, not per function.** VC6's scheduler cuts the block every 82 nodes
  ([the scheduler](../decompiling.md#vc6s-scheduler)), and each cut has to fall where the SDK object's does. The parallel
  builder needs 80 nodes ahead of the first cut (x half) and 77 ahead of the second (y half). CameraSync needs 81 and
  79. pfv's `fm/pfv/n/cam/hc.py` (zsrv's scratch) counts them per half.
- **What each construct costs** (pfv, measured on bacamera.c):

  | construct | nodes |
  |-|-|
  | a pair round a whole right-hand side | +1 |
  | a pair round a member read, `(camera->viewOffset.x)` | +1 (+3 against a bare read, which folds into `fmul m32`) |
  | a pair round a product, `-((camera->viewOffset.x) * scale)` | +1 |
  | `(RwV3dDotProduct(...))` | +1 |
  | a `dot` local, `dot = (...); scale = (scale + dot); pos = (0.5f - scale);` | one more than `(0.5f - (scale + dot))` |
  | pairs round a local, a constant or a store's member copy, `(scale)`, `(0.5f)`, `(vVector.x)` | 0 |
  | `(-(x)) * k` | stops the `-k` fold and adds an `fchs` (other code) |

- **#4212** (pfv, which took the parallel builder's tag off): 14 single pairs on 14 different subexpressions (7 whole
  right-hand sides, 4 SDK-style member reads, a product under the negation, a call pair libGTASA's columns place at
  libGTASA's bacamera.cpp 666:20/23, and the sum C needs) plus a `dot` local in the y half (main's
  bacamera.c:348-386). aud91 took each of the 13 removable pairs out alone: each is 24 to 36 bytes off. The `dot`
  split is forced in one half only (in both, or neither, is 16 bytes off), but which half is free: x only also
  matches. `scale += dot` and `pos.y = (0.5f - (scale + dot))` are 24 bytes off. aud91's nit: libGTASA's operand
  order, `scale * (camera->viewOffset.y)`, gives the same bytes.

**The address temporaries.** With CameraSync's counts at 81/79 exactly (pfv's form, written in both halves), pos.z's
first two products still came in the other order, 4 bytes off. VC6 ranks address temporaries by their number mod 4.
cs2 (#4218, 2026-11-27, merged 01:34Z, closing #2291; audit aud94 pending) read the numbers off the commute log:

- at.x, at.y and at.z are `a`, `a + 7`, `a + 14`, and pos.x, pos.y and pos.z `a + 33`, `a + 26`, `a + 43`;
- every arithmetic pair or statement *ahead of the at vector's first read* (the x half's IncrementScaled) adds 1 to
  all of them;
- leaf pairs, argument order, store order, declaration forms, a `RwFrame *` local, `(RwReal)` casts, pos.z's text,
  anything in the y half: no move. Moving `viewMatrix = &camera->viewMatrix` past IncrementScaled moves at by -1 and
  pos not at all.

`a` has to be 0 mod 4 from the old nested form's 360. pfv's form gave 391 (pos.z's products swapped, 4 bytes), 390
fixes pos.z but swaps both dot products' x and y terms (12 bytes from +7a), and 392 matches. cs2's form splits each
half's second scale line in two, in libGTASA's operand order, and writes the pos sum in place through `dot`
(main's bacamera.c:219-229):

```c
scale = (scale * (camera->viewOffset.x));
scale = (0.5f - scale);
RwV3dIncrementScaled(&vVector, &cameraLTM->at, scale);
...
dot = (RwV3dDotProduct(&vVector, &cameraLTM->pos));
viewMatrix->pos.x = (0.5f - (scale + dot));
```

The x half's split is one statement ahead of the read (at.x to tv392), and the in-place pos sum gives a node back after
it, so the counts stay 81/79. Each of the 14 pairs taken out alone, the split undone in either half, or either dot
product written in place is 26 to 273 bytes off. An asymmetric variant (x half split, y half as pfv had it) also
matches, and the symmetric one landed. CameraSync's tag went with it, the last of #2291's.

**Also seen** (pfv): VC6's `do {} while (0)` decides which copy a cross-jump keeps, never a test's polarity. #2864's
exe has an inverted test (`jne` over `jmp fail`), not the surviving copy of a merge, and all 28 written-out
MACRO_START/STOP forms give plain's bytes. #3024, #3039's DXT1 scan and #2462 stay blocked, with their assumptions
re-tested and posted on each issue.
