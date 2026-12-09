# A file's header constants start its `.rdata`, so what follows them says whose they are

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Seen:** in every placed file checked, the three `.rdata` constants of a header-constant block (`MAX_HORIZ_MOUSE_ACCEL`
0.005, then `3.6` and `50`) come first in that file's `.rdata`, ahead of the `__real@` constants it's the first to use, its
strings and its vtables: fxSystem.cpp (85aa00, then its fire effect names and `CAEFireAudioEntity`'s vtable), EventGroup.cpp
(85aaa4, then `CEventGroup`'s vtable), Crime.cpp (863860, then `"GOODBOY"`), Dummy.cpp (8638b0, then `CDummy`'s vtable),
BreakObject.cpp (866e5c, then its reals), InteriorManager.cpp, PedTaskRecord.cpp and player.cpp.

So an unplaced block is the file whose data comes right after it, or a file with no `.rdata` of its own between the two:

- `849620`-`8496c0`: its constants at 858c3c are followed by the reals autopilot's `CAutoPilot::ModifySpeed` (41b980) is the
  first to use (5.4 at 858c50); TempColModels.cpp has its own block, so this is Route.cpp's or autopilot's, both filed as
  Route.cpp. `8496e0`-`849780` then come after autopilot's reals and before carai's block: bridge.cpp.
- `84b730`-`84b7d0`: after fxSystem.cpp's vtable and before EventGroup.cpp's constants, and fxUtils.cpp is the one file
  between them in `.text`.

`.bss` is less use: an object's own statics come before or after its block (BreakObject.cpp has `g_BreakablePlugin`, the
block, then `g_breakMan`), so it only settles a block with the file's own statics on both sides, as conversations.cpp's
(`m_State` at 969a20, the block at 969a24, `Update`'s statics at 969a3c).

**Still two candidates each**, by the same evidence: `84d9f0` (Debug.cpp or Directory.cpp: Directory's `"Too many objects
without modelinfo structures"` follows it), `84e3e0` (PtrList.cpp or QuadTree.cpp, before `"QuadTreeNodes"`), `84ea60`
(accident.cpp or inifile.cpp, before `"gta3.ini"`), `84f760` and `84f820` (two of InteriorOffice.cpp, InteriorShop.cpp and
EulerAng.cpp), `84f8e0` (one of Maths.cpp, Matrix.cpp, Quaternion.cpp, Vector.cpp and NetMessages.cpp, before
`CBugstarNetwork`'s vtable).

**Try:** read the `.rdata` after the block's 0.005 / 3.6 / 50 first, then what refers to it.
