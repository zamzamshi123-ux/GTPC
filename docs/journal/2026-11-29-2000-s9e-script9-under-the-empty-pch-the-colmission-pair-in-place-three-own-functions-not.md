# 2026-11-29: #4010 (s9e) script9.cpp under the empty `.pch`: the COLMISSION pair is in place, but three own functions aren't

**Asked (the maintainer, from rdx's lead in docs/journal/2026-11-29-1900-rdx-*):** under precompiled.h, cl 13 treats a
`.pch` constant that the unit reads as defined after everything else in the unit. That is why Radar's header-constant
block came out ahead of its strings. script9's FAKEMATCH (#4010) has the same cause. The tube's colour is read from
COLMISSIONTORUS so that the tube's copy comes first at 85a32c. Does script9.cpp under the empty `.pch` (EMPTY_PCH_UNITS)
take Android's text (COLMISSIONTUBE for all four reads) without the tag?

**Answer: no.** The data comes out right, but the code order gets worse. No list entry is proposed, and the tag stays.

## Numbers (main eb9121501, rdx's `m.sh` with cpo7's imgattr2.py)

| | main | A: script9 in EMPTY_PCH_UNITS, Android's four COLMISSIONTUBE reads |
|-|-|-|
| build.py | matches | matches |
| `.rdata` / `.data` in place (link7 `--compare`) | 100.00% / 100.00% | 100.00% / 100.00% |
| `.bss` (bssdump, 473 objects) | - | 0 differ |
| copies out of order (seq2) | 175 | 175 (script9's: 0 / 0) |
| own functions out of place | **0** | **3** (all script9's) |
| LINK 7 image bytes differ (patched) | 28,609 (27,063) | 31,766 (30,219), **+3,157** |
| SecuROM refusals | 14 | 15 (493900: the pass's bytes differ at +0xb) |

So in script9, the empty `.pch` gives Android's text the original's `.rdata` (tube first), and `.bss` stays the
original's. The tag's whole job is done without it.

The cost is three own functions:
- IsEntityWithinSearchLight (493900);
- IsEntityWithinAnySearchLight (493960);
- RenderAllSearchLights (493e30).

The original holds these three to after RemoveScriptCheckpoint, with ProcessAllSearchLights. Our text is Android's order,
and under precompiled.h the three are held as the original has them. Under the empty `.pch` they're compiled in place.
That puts four functions (MoveSearchLight* and AttachSearchlightToSearchlightObject) and the two checkpoint functions
behind them.

The three are the searchlight functions that inline CPlaceable::GetPosition or GetMatrix. IsPointWithinSearchLight
inlines only CVector's operators, and it stays in place under both headers. So the likely hold is CMatrix::GetTranslate
(matrix.h, precompiled) reached through GetPosition, as in docs/symptoms/2026-11-25-1428-*. I didn't measure its
offsets.

**B, the maths `.pch` (MATHS_PCH_UNITS), same text:** builds `matches`, and the same three are out of place. That
header holds matrix.h too, but not at an offset that holds these callers.

These results agree with pcc's census (#4010, 2026-11-27): script9 without `/Yu` has own 0 → 3. They also point the same
way as s9p's A2. The original's script9 read matrix.h's inlines from precompiled.h's `.pch`, as ours does, and parsed the
COLMISSION definitions itself. Neither the empty header nor the maths one gives both.

Script9 has no count-fragile function (count-windows.py's list), so I measured no window.

## Left / leads

- A per-unit precompiled header holding precompiled.h minus specialfx.h is still the one setting that gives both (s9p).
  That's the maintainer's call, as before.
- The three holds could come back under the empty `.pch` if they reached an inline defined after them. Nothing backs
  that. No tag was traded.

## Kit

scratchpad/s9e/, backed up to ~/.cache/gtasa-maintainer/s9e/: `m.sh` (rdx's, retargeted), `own.py` (a unit's own
functions in object order against their addresses), `ord.py`, `s9.py`, and `measure-{base,A}.log`.
