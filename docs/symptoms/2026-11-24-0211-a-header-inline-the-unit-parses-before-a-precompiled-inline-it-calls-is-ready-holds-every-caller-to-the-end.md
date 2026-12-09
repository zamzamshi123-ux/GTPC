# A header inline the unit parses before the precompiled inline it calls is ready holds every caller to the end

Family: tools

**Symptom:** a run of a unit's functions comes out at the end of its object, after functions defined below them, and
no definition order frees them. player.cpp under the precompiled header has 12 out of place: EvaluateCarPosition,
FindObjectToSteal, GetPos, FindPlayerCoors and the functions that call them all go to the end pass. With no precompiled
header it has 1. Precompiling one more header that the unit includes anyway brings the wait back, even when that header
comes after the inline in the list. Streaming.h's prefix gives player.cpp 1, and the same list plus CompressedFloat.h
gives 11. A copy of CompressedFloat.h with every name given a prefix (the unit still parses the real one) gives 1.

**How it works** (ord3; scratch `/Yc` + `/Yu` pairs and the game, cl 13 at `/O2`):
- pch3's rule holds at `/O2` (docs/symptoms/2026-11-23-0222-*). A function that calls a precompiled inline compiles in
  place only if the unit has compiled enough IL ahead of it. With `<math.h>` ahead of the inline in the precompiled
  header (its 45 C++ inline bodies), that is about 45 one-line functions, 20 to 30 larger ones, or about 30 unused inline
  bodies parsed at the top. A caller below that line goes to the end pass, in definition order. A later caller doesn't
  release it, so nothing comes out partway through. AnimBlendHierarchy.cpp's apparent mid-file release is the end pass.
- What the unit parses itself counts toward that IL. A precompiled header doesn't, wherever it sits in the list.
  Precompiling a header the unit includes removes that header's bodies from the unit's count. That is the "header after
  the inline" effect (ord2), and the size of the header doesn't matter.
- **The decision is made where the unit parses its own inline, not where the caller is defined.** Suppose a header
  inline that the unit parses calls a precompiled inline that isn't ready yet. Here that is Placeable.h's
  `CPlaceable::GetPosition`, which calls matrix.h's `CMatrix::GetTranslate`. Then every function that uses the header
  inline goes to the end pass, however far down it is defined. In the scratch pair, a caller 50 or 80 functions in
  compiles in place when it calls the precompiled inline directly. It goes to the end when it calls it through an
  inline of a header the unit includes at its top. In player.cpp, 100 unused inline bodies included after line 1
  (`player.h`) give 1 out of place, after line 3 (`Camera.h`, which brings in Placeable.h) 12, and 200 after all the
  includes 12. Three large functions defined ahead of the waiters, or Process (the last) defined first, change nothing.

**What it means:** for such a unit, `reorder.py` can't help. Its model already treats these functions as waiting on
their own. What frees them is less precompiled IL ahead of the inline, or more of the unit's own IL ahead of the header
whose inline calls it. Android's include order and Android's extra includes for player.cpp, TaskAttack.cpp,
Weapon.cpp, Collision.cpp and Matrix.cpp change nothing.

**Try:** to find the header, include a scratch header of about 100 unused inline bodies after each include line of the
unit in turn. The wait goes away up to the line just before the header that brings in the waiting inline. Then look at
what the original could have had ahead of it.

**Matrix.cpp is freed by an empty precompiled header (pchm, #3750).** Its waits on Maths.h's `Sin` and `Cos` go
with `/Yu` of an empty header (12 to 2 out of place, same bytes), and so do 16 more units' waits. player.cpp,
TaskAttack.cpp, Weapon.cpp, Collision.cpp, pickups.cpp and carctrl.cpp don't change, as what they wait for now isn't a
precompiled inline
([11-25-0139 (empty header)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).
