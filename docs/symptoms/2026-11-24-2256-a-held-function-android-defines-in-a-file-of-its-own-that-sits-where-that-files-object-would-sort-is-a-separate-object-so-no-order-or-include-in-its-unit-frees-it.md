# A held function Android defines in a file of its own, sitting where that file's object would sort, is a separate object, so no order or include in its unit frees it

Family: tools

**Symptom:** a unit has one to three functions out of the original's place (`link7.py --compare`), and nothing in the
unit moves them. ordz (#4101, #3750) searched all 65 of the game's non-fragile cl 13 units with one to three out of
place, on 62feace51:

- `reorder.py --rounds 2 --time 240` (ord7 used 90 seconds) found no better order in any of them;
- every include Android's file has and ours lacks, where it resolves to one of our headers outside the precompiled
  list, tried at the top and at the end of the include list, alone and all together, covered 28 units and moved only
  AudioEngine.cpp and font.cpp
  ([11-23-0530](2026-11-23-0530-androids-includes-dont-bring-held-back-functions-forward-what-comes-ahead-of-the-units-own-headers-does.md));
- removing, one at a time, each quoted include Android's file lacks (not Camera.h or handlingMgr.h) made 166 trials,
  88 of which compiled, and none improved a unit.

ordz's kit is in `~/.cache/gtasa-pc/fm/ordz/kit/`: `perobj.py` gives each object's count, `showobj.py` an object's
emission order against the addresses, and `incadd.py` and `incdel.py` run the two include searches.

**Try:** check whether Android defines the stuck functions in a file of its own. If it does, look at where they sit in
the exe. If that's where the file's object would go in plain-ASCII folder order
([11-23-0232](2026-11-23-0232-the-overlay-files-are-their-own-objects-in-androids-overlay-group-not-in-their-main-units-run.md)),
the original compiled them as a separate object, and no change inside our unit can put them in place. ordz found three:

- Route.cpp's `CAutoPilot::ModifySpeed` and `RemoveOnePathNode` are Android's autopilot.cpp. They're at 41b950-41bc70,
  after Route.cpp's run and before bridge.cpp's, where `autopilot` sorts in Control/. The inline copies at
  41b8b0-41b950 would be that object's COMDATs.
- ColStore.cpp's `CColTrianglePlane::Set` is Android's ColTriangle.cpp. It's at 411660, between ColStore.cpp's inline
  copies and Collision.cpp's functions, where `ColTriangle` sorts.
- conversations.cpp's `CCurves` functions are Android's curves.cpp, right after `CConversations::Update`.

Our files say so already (Route.cpp:50-51, ColStore.cpp:70, conversations.cpp:1014). Split out, Route.cpp's 2 and
ColStore.cpp's 1 would drop to 0. autopilot.cpp's own order of its two functions isn't measured. Splitting a file
means new units in config/matched and new paths, which only the maintainer changes, so these are leads for him.
