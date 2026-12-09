# 2026-11-13: ddiff, every cl 13 game draft's declarations against Android's

**Done:** helpers/ddiff/ddiff.py lists, for every game draft and the same-file helpers it calls (and whether the original
inlines them), the locals Android declares that the draft doesn't and the reverse, with what each adds to the
valued-locals count. 69 drafts differ. helpers/ddiff/ddtry.py then batch-compiled Android's missing declarations into
the 54 that weren't claimed in the last 6 hours or in units open zsrv PRs touch (skipping declarations that name
things the PC code doesn't have). One moved for real:

- `CRope::Update` (557530): Android's declarations (three CVectors it never uses) and the ped branch's GapZ reading
  CarriedObjectCoors as Android's does: 12 -> 2 normalised instructions (70 -> 58 bytes). Still a draft.

Minor or misleading: 6f86a0 79 -> 77 (DerailSpeed, BendyLimit; not kept), 714650 845 -> 806 but more stack offsets.

**Screen hits from #2105** (notes at the top of each comment): 41da30 and 5f3dd0 declare Android's locals already;
738b20's and 6513a0's dropped Android locals change nothing; 45f380 has no Android, and its 22 locals don't change
ScaleAll's inlining; 4caea0's frame is 12 bytes bigger than the original's, so its hit is a count effect.

**PickNextNode (#2104):** the count is the function's own locals, including those of inlined header inlines, not
file-level symbols (symptom file of this time). A result local in FindNodePointer moves two of the three a long way
but matches none; nothing natural found, so #2104 stays. #2099 (535fa0) and #2101 (6f7900): their locals are Android's
apart from the unused ones, and Android's MIN/m_info.nType forms in 535fa0 don't help; both stay.

**Next:** for count hits, look at header inlines used many times in the function (pathfind.h for carctrl.cpp).
