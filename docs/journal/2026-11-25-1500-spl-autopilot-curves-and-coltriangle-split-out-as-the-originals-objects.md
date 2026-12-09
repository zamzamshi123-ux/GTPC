# 2026-11-25: autopilot.cpp, curves.cpp and ColTriangle.cpp split out as the original's objects (spl)

**Done (#3750, maintainer-approved split):** libGTASA's DWARF has `Control\autopilot.cpp`, `Control\curves.cpp` and
`Collision\ColTriangle.cpp` as compile units of their own, Android has the three files, and PC's code has their
functions in runs of their own (ord8's census). Each is now its own file, with the includes of Android's file and its
functions in Android's definition order. Their rows moved with them: functions.csv's unit, config/matched/,
config/labels/, config/aliases/ (each file keeps only the names its object uses) and config/data/. The object order
comes from the functions' addresses (link7.py's object_order), so nothing else registers them. ide/ is regenerated.
The exes' bytes don't change.

| new file | code | from | data |
|-|-|-|-|
| src/Game/Control/autopilot.cpp | 41b8b0-41b9ff: its six inline copies (CLinkAddress, CCarPathLink, CPathFind), RemoveOnePathNode, ModifySpeed | Route.cpp | `__real@40accccd` (858c50), LANE_WIDTH's 5.4f |
| src/Game/Control/curves.cpp | 43c600-43ce5f: CCurves' six | conversations.cpp | its three constants (8594e8-8594f0) |
| src/Game/Collision/ColTriangle.cpp | 411580-41198f: five inline copies, CColTrianglePlane::Set | ColStore.cpp (and the copies' rows from glass.cpp and Collision.cpp) | 128.0f, 4096.0f, 1/4096.0f (858bf4-858bfc), whose rows were AEAudioEnvironment.cpp's and AnimBlendNode.cpp's: ColTriangle.obj is the first object that defines them |

- autopilot.cpp keeps carctrl.h for LANE_WIDTH, as Route.cpp had it (libGTASA's columns give a 10-character name).
  Route.cpp keeps Camera.h and handlingMgr.h for its startup constants (849620-8496c0). The data can't tell which of
  the two objects had them, since autopilot.obj has no `.data` or `.bss`, so they stay where they were.
- Route.cpp drops autopilot.h, curves.h, carctrl.h and Maths.h, and conversations.cpp drops curves.h, Collision.h
  and Maths.h. Android's Route.cpp and conversations.cpp don't include them either.
- conversations.cpp is in Android's definition order (reorder.py's Android candidate: 2 to 0). No guard is renamed.
- **CompressedFloat.h:** PC's collision-vector block (CollisionVector, CompressTranslationFloat and the rest) now comes
  ahead of CompressNormalFloat. cl lays out an object's inline copies and their literals in definition order. In
  ColTriangle.obj that put 4096.0f, 1/4096.0f, 128.0f at 858bf4. The original has CompressTranslationFloat and
  DecompressTranslationVector (411580, 411590) ahead of the normal pair (4115e0, 4115f0), with 128.0f first. The moved
  inlines are PC-only (Android's are a CVector copy), so Android's layout doesn't apply to them. The inlines stay in
  their header, and no symbol is added or removed.

**Measured** on main 8529b0773 (#4122 in), against main itself:

- `link7.py --compare`: 178 to 170 of 11735 functions out of place, and 79 of 473 objects (ord8's census: 8 for splits).
  On d042e0c29, before the rebase, it was 187 to 179. Route.cpp 2 of 8 to 0 of 6, conversations.cpp 5 of 31 to 0 of 25, ColStore.cpp 1 of 26
  to 0 of 25, and the new autopilot (0 of 2), curves (0 of 6) and ColTriangle (0 of 1). COMDATs from another object's
  run stay at 0 of 16173.
- Data: `.rdata` objects laid out as the original's 299 of 331 to 303 of 333 (ColTriangle's three literals are in order
  only with the header change), `.data` 215 of 216, `.bss` 241 of 241 with nothing displaced. None of the new objects
  has `.data` or `.bss`.
- Count windows: no count-fragile function is in the six units (count-windows.py's FRAGILE list), and the only header
  change is a permutation within CompressedFloat.h. That moves no symbol count ahead of any unit's key symbols.
  `try-func.py --all` passes.

**Not done:** Android's ColTriangle.cpp defines `int32 numTris;`, which nothing reads. The original has 4 zero bytes at
96558c, between ColStore.obj's `.bss` and Collision.obj's, and Collision.obj's `.bss` is 8-aligned, so that gap is
explained by alignment alone. Nothing shows PC had the variable, so it isn't added.

## Learned

- An object's inline copies and their literal constants follow the order the headers define the inlines in, not the
  order the function calls them in. A literal pool out of order in a split object points to the header's order.
