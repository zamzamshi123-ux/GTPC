# An inline call statement with an unused result holds one early temporary from the import to its own expansion

Family: calls

**Symptom:** a probe that is an inline call whose result nobody uses (`CModelInfo::GetModelInfo(i);`) matches in some
places and not in others, and it isn't clear what it holds or for how long.

**Try:** diff the hooked symbol timelines with and without it. lds (#4139, 2026-11-25, PrintMap 575130; pool hooks on
the logging C2, `~/.cache/gtasa-pc/fm/lds/kit/tl.py` and `pers.py`) found the probe's events:

- at the import (the whole function is imported before any inline expansion): 2 early-class (`c0`) allocations and 1
  free, so +1 early temporary;
- at its own expansion, which follows source order after the import: +1 global (`ms_modelInfoPtrs`), 2 `c0`
  allocations and 3 `c0` frees, so -1.

So it is +1 early temporary from the import to its own expansion and 0 after. Every `c0` pool opened in between opens
one event earlier; anything after its expansion is the same as with no probe. It acts only on a pool race that falls
between the import and its own expansion. Moving it is the test: in PrintMap after the CRect, in the zone block or as
the function's last statement it matches; ahead of the section loops it's 2143 bytes, the same as no probe, as it gives
the temporary back before the race
([11-25-1543](2026-11-25-1543-printmaps-probe-moves-the-crects-t-numbers-as-its-early-temporary-wins-pool-1024-from-the-locals-so-read-the-t-numbers-before-calling-a-probe-no-numbering.md)).

Compare a float bracket pair, whose early temporary is held through the late pass (in PrintMap it raises the late
`c0` peak from 1024 to 1025 and moves every late `tv` by 32), and a getter expanded before the race, which cancels
itself. A readable stand-in for such a probe is an inline call with a used result expanded after the race, at a place
where it gives the same code.

**Issues:** #2970 (the mechanism of its probe).
