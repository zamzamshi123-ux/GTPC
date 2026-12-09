# cl2661: ScanWorld's gbCameraStill DotProduct is one global symbol away (#2661)

## Done

- Logged `CRenderer::ScanWorld` (554fe0) with Android's `DotProduct(TheCamera.m_cameraMatrix.GetForward(),
  oldCameraView)` under `tools/logging-cl.py`. oldCameraView's .y and .z are $62 and $61, the last free numbers of the
  globals' first pool, so their products tie (rank 8fb0) and keep the order y, z. .x is $48. The forward row's y, z and
  x are $1024, $1026 and $1027, in the globals' overflow pool.
- Probes: leave out one data global anywhere in the function, before or after the test (`m_loadingPriority = false;` or
  `m_pFirstPersonVehicle = NULL;`). Then forward.y gets $63 and z and x get $1025 and $1026, so the sum comes out z, x,
  y, which is the original's order. Two fewer would work too, three wouldn't (forward.z would leave the overflow pool).
  Constants and called functions aren't in this class: merging 15.0f into 16.0f, or ScanBigBuildingList into
  ScanSectorList, changes nothing.
- Natural forms that keep the code also keep the count: farPlane and pFrame through `TheCamera.m_pRwCamera`, pVw
  through the operator, a `CCamera &`, `CMatrix &` or forward reference, the position by reference, a copy constructor
  in the view's store, the statics declared together, later or in the test's block, the test nested or as one
  assignment, and DotProduct's arguments swapped. Value locals for the position or the forward row, and statics with
  constructor arguments, change the code.
- No natural form found. The tag stays, with a dated note in the function's comment.

## Learned

- The term order comes down to the globals class's slack: exactly one or two fewer globals-class symbols in the whole
  function. Look for a data global, or a split member of one, that our text refers to and the original didn't.
- `tools/logging-cl.py` fails on Windows when it copies over a read-only `C2.DLL`, because `os.remove` can't delete it.
  Clearing the read-only flag first and running `patch-c2.py` by hand works. Under Git Bash, set
  `MSYS2_ARG_CONV_EXCL='*'` and pass cl's options with `-` instead of `/`.

## Next

- Find the extra symbol. The candidates are the split members CPlaceable::GetPosition reads (`m_pMat`, the
  `m_transform` position's address), the static guard, and AdvanceCurrentScanCode's `ms_nCurrentScanCode`. To get the
  whole symbol list, hook C2's globals-class allocator rather than reading commute lines, which only show the operands.
