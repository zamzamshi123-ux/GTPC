# A called empty inline is never byte-neutral in cl 13, as it leaves a copy the original may lack, so gate inline changes on link7's .text bytes and objects at address

Family: calls

**Symptom:** a header change passes every usual gate and still breaks the link. #4221 (k16) made Debug.h's two
`CDebug::DebugLine3D` overloads empty inlines, `static void DebugLine3D(const CVector &, const CVector &, UInt32,
UInt32) {}`, like `DebugLog` (main's Debug.h:17), so that five code-less stand-ins (CRange2D/CRange3D::DebugShowRange,
CPathFind::CheckGrid and Shutdown, CGlass::Update) could call them with no `if (0)`. build.py matched, try-func --all
had 0 failed, cwprobe --full had every fragile function at shift 0, and `link7.py --compare` still gave 21 functions out
of place in 14 objects. But on 648156ce9 link7 also gave (aud96, `fm/aud96/m1-compare.txt`):

| link7 --compare | before, 41226c256 (doc61) | #4221, 648156ce9 | #4228, e7ada0d62 |
|-|-|-|-|
| `.text` bytes in place | 89.82% | **19.75%** (0xd2bde of 0x42afd9) | 89.82% |
| LINK's 0001 objects laid out as the original's | not measured | 716 of 883 | 716 of 883 |
| ... of them at the original's address | 716 of 883 | **431** | 716 |
| SecuROM pass functions off their address | 74 of 204 | **120** of 204 | 74 of 204 |
| functions out of place | 21 in 14 | 21 in 14 | 21 in 14 |

LINK's map had a 16-byte `?DebugLine3D@CDebug@@SAXABVCVector@@0II@Z` (`f i`) from pathfind.obj at 44d0a0, ahead of
`CPathFind::Init`, and every function after it moved 0x10. pathfind.obj, Range2D.obj, Range3D.obj and glass.obj each
had the COMDAT. The original has no copy: aud96 accounted for every function of Debug.cpp's 532230-532280, and nothing
in the exe calls DebugLine3D.

**Try:** treat an empty inline that something calls as a function with code, and check that the original has its copy.

- **Why it isn't neutral.** cl 13 writes out a copy of every inline a file uses, even where every call is inlined
  ([the 41bcc0 row](../decompiling.md#calls-and-inlining-calls)), and an empty body is no exception. So `{}` is only
  right where the exe has the copy. DebugLog's is there: carctrl.cpp's call (main's carctrl.cpp:1964) leaves its copy
  at 4207d0, a lone `c3` that config/functions.csv lists as carctrl.cpp's `nullsub_222`. DebugLine3D had neither an
  out-of-line body (its calls would show) nor an inline one (cl 13 would have left the copy), so on PC its calls were
  compiled out, and main has the stand-ins behind `if (0)` again with the overloads as declarations (#4228, aud96;
  main's Debug.h:23-29, Range2D.cpp:50-53, Range3D.cpp:47-50, pathfind.cpp:2306-2315, glass.cpp:293-299).
- **Why libGTASA's DebugLog says nothing here.** libGTASA's `_ZN6CDebug8DebugLogEPKcz` is a weak symbol only because
  it's variadic, which clang doesn't inline. A non-variadic empty inline leaves no symbol in libGTASA, and r15c drops
  even CDebug's class type for one (aud96's cgB.o). So libGTASA's missing DebugLine3D symbol fits an empty inline and
  a declaration alike, and only PC's missing copy decides it.
- **Why the counts missed it.** link7's order count is per object: the longest run of an object's own functions in
  the original's address order. 16 bytes ahead of Init moves none of pathfind.obj's functions against each other. The
  COMDAT count only scores COMDATs that have an original address, and DebugLine3D has none. "Laid out as the
  original's" is translation-invariant by design
  ([11-26-1438](2026-11-26-1438-link7s-bytes-in-place-are-cumulative-so-two-wrong-sizes-can-cancel-and-the-object-count-is-the-honest-measure.md)).
  Only `.text` bytes in place, "at the original's address" and the SecuROM line see an input the original lacks.
- **The gate.** For any header or inline change (a body added, moved or emptied), compare `link7.py --compare`'s
  `.text: ... bytes in place`, `0001: N of 883 (M at the original's address)` and `... of the SecuROM pass's 204
  functions are elsewhere` with main's, measured fresh. Then look for the inline's name in LINK's map:
  `grep -c DebugLine3D build/link7/gta_sa.map` gives 0 on main (e7ada0d62). cwprobe's rooms are a hint too: Debug.h's
  two inline definitions moved Camera's room from -1..+11 to -3..+9 and carctrl's from -19..+5 to -21..+3.

CheckGrid didn't keep k16's text either. Its walk over each node's links gives `Neighbours` a constant 0 under r15c,
and libGTASA's DWARF has no value for it. The count with the drawing behind `if (0)` (main's pathfind.cpp:650-655, `if
(NumberAdjNodes == 0) { IsolatedNodes++; if (0) CDebug::DebugLine3D(...); }`) gives libGTASA's two kept loops and all
three of libGTASA's DWARF facts (IsolatedNodes and bAssertAtEnd constant 0, Neighbours with no value), and it holds on
PC. All seven #4216 tags stay. Kit: zsrv's scratch `fm/aud96/` (gates.sh, t/cg*.cpp, m1/f1/f2 logs).
