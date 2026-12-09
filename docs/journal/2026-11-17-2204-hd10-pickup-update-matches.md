# 2026-11-17: CPickup::Update matches (hd10)

**Done:** CPickup::Update (457410) matches and is accepted. It had been a draft at 2/0 (hd8, #3089). It goes through
two FAKEMATCHes:
- #3090 (new), hd4's nested ifs for the plain arm's distance test. Android has one `&&`.
- #3091 (new), brackets round the regeneration branch's first `FindPlayerCoors(-1).x`.

Two forms Android and libGTASA back are now used, as they give the same code: `CurrentValue / 5.0f` (libGTASA's vdiv at
1075; cl folds it to the same `fmul` by 0.2f) and `CTimer::GetTimeStep() * 0.01f` (1195's columns). The draft's long
notes are cut down to what backs the accepted text. The history is in the journals.

**Learned** (symptom 2026-11-17-2204): the `fst`/`fstp` order at 45876f isn't a slot or store choice. The left factor's
GetCoorsX temporary is always stored first. The two other choices come from two different sorts:
- The first `commute` sort for the line orders the two x factors while the calls are still in the tree. That is the
  order the calls are made, and the first call's pointer goes to esi.
- The last sort, on the calls' `tv` pointers, sets which factor is computed first, and so which temporary takes the
  slot loaded first.

With Android's text, both sorts compare consecutive numbers: the GetCoorsX temporaries are 1967/1968 and the
FindPlayerCoors buffers 28/29. So the first sort puts the right call first. Flipping it with the hash would need the
temporaries at 871 mod 1024, about 72 numbers lower, and the tv gap a multiple of 4 as well. A code-neutral statement
ahead of the line flips only the last sort, which leaves the loads with the wrong pointers.

The bracket is a `paren` node. It makes the left factor bigger in the first sort (`80a` against `809`). It also
renumbers the second call's tv to 1420, which ties with 1412 mod 4, so the right factor's higher `$T` wins in the last
sort. That is exactly the original.

libGTASA's columns fit Android's single bracket. The call is at 1780:19, and DistanceSqr starts at column 4, like the
`if` at 1786. So the bracket is a measurement, not the text.

**Tried without effect:**
- `(float)` on either `.x` or on GetCoorsX();
- brackets on the right factor's `.x` or on GetCoorsX();
- `(FindPlayerCoors(-1)).x`;
- brackets on both `.x`s.

Brackets on the y factors as well are 3/1. Dummy locals move numbers everywhere (19-27 off).

**Next:** #3090 and #3091 stay open as cleanup. A natural form for either would have to come from numbering or edge
order elsewhere in the function.
