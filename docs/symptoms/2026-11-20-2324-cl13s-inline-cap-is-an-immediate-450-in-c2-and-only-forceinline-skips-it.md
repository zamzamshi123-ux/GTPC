# cl 13's inline cap is an immediate 450 in C2.DLL, and only `__forceinline` skips it

Family: calls

**Symptom:** the original has a big same-file function's body in place in its caller (here `CPopulation::PlaceCouple`,
613d60, in `AddToPopulation`, 614720, #2536), the logging compiler gives the call `go=0 ... early=-1 weighted=-1`
with a `cost78` over about 460, and it looks as if some flag, pragma, `-d2` switch or rewrite of the callee could
get the inliner to take it without `__forceinline`.

**Why** (placecouple, read from deps/vc7/BIN/C2.DLL with capstone, base 10700000, and checked with the logging
compiler):

- **The decision is in two functions.** `107715e6` decides a call site before any score is made, and `10771671`
  (`inl_score_site`) scores it. `107715e6` returns "inline" without scoring in only two cases:
  - flags64 bit `0x2000` set (`test ch, 20h` at `1077164a`, then `mov eax, 1`). The front end sets it only for
    `__forceinline`: flags64 is `106a` with no keyword or `static`, `18ea` with `inline`, `__inline` or a body in the
    class, `10ea` with `static inline`, `186a` for a template, and `38ea` only with `__forceinline` (scratch
    `kw.cpp`). PlaceCouple's line has `156a`, and `3dea` with the keyword.
  - no compiled body yet (`[sym+8Ch] == 0`, `107719b6`), with `size68` under about 1000 (996 taken, 1018 not, in a
    scratch call cycle). That only happens to a callee in a call cycle with its caller (logged `cost78=0`). There's
    no cycle here. In the log's call graph, nothing PlaceCouple calls in the file (AddPed, RemovePed,
    PedCreationDistMultiplier) reaches AddToPopulation or its callers, Update and GeneratePedsAtStartOfGame. Those
    functions match the original byte for byte, calls included, so the original had no cycle either. The log has
    PlaceCouple's real cost (1190), so it was compiled first, as the original's order (613d60 before 614720) shows.
  - Everything else either refuses before scoring (no body, flags64 bit `0x10` (being compiled), the
    `inline_depth` test at `10771641`) or goes on to `10771671`.
- **The cap.** In `10771671`, `esi` = cost78 (`[sym+78h]`) less `inl_arg_bonus` (`10771831`: 1, 2 or 5 per argument,
  and the constant-test share). It is also less `inlnobr` (10) if the callee calls nothing, and plus a term once the
  caller's size passes 9000 units. Then, under `/Ot`, `1077170f` and `10771718` are `cmp esi, 1C2h; jg refuse`: 450 as
  an immediate operand. No global or option feeds it. The caller's block frequency is read only after it (`107717bd`),
  and so are inlS and inlT (`1077178a`, `1077181c`).
- **The other branch is stricter.** Under `/Os` or `/O1`, or with site flag `[site+18h] & 2`, the code at `107719f9`
  inlines only if `esi - inluserinl (7, for inline-marked) + 4 < inlS (9)`. Scratch: `/Os` and `/O1` both log
  `final=547` and refuse.
- **No switch reaches it.** C2's whole option table (`108582f8`-`108587f0`) has these inliner switches: `inlS`,
  `inlT`, `inlfcsw`, `inlld`, `inld`, `inlniln`, `inlnild`, `inlnoln`, `inlnold`, `inlnobr`, `inlnlw`,
  `inlocsa1`-`4`, `inlcrmax`, `inlfcsa` and `inluserinl`. Only `inlnobr` is taken off before the cap, and only for a
  callee that calls nothing. Scratch over the cap: `/d2inlnobr1000` scores a leaf callee (`early=-362`, inlined) and
  leaves one that makes a call refused. `/d2inlS2000`, `/d2inlT100000`, both together, `inluserinl`, `inlcrmax`,
  `inlfcsa` and `inlocsa1` at 1000 change nothing. Each per-argument bonus (`[1086f554]` 5, `[1086f558]` 2) is set
  at start-up with no switch.
- **Flags and pragmas** (scratch callee, `cost78=641`, all refused unscored): `/Ot /Ox /Og /Ob1 /Ob2 /G5 /G6 /G7 /GB
  /Gr /Gz /Oa /Ow /GF /arch:SSE2`, `#pragma inline_depth(255)`, `inline_recursion(on)` (alone and with
  inline_depth), `auto_inline(on)`, `optimize("t", on)`. Depth and recursion are tested only in `107715e6`, and
  they can only refuse.
- **What the cost is counted from.** It is the compiled callee's cost, with its own inlinees expanded. That doesn't
  help PlaceCouple: with none of them expanded (`/d2inlS-200 /d2inlT-200`, every PlaceCouple callee `go=0`) its
  cost is 1203, against 1190 with them. The small getters cost as calls about what they cost expanded. Android's
  text, put in place of ours and without the keyword, scores `cost78=1190 size68=960` and is refused the same way.
  613d60 has to be the compiled callee anyway, so any text that gives its bytes costs about 1190, 2.6 times the cap.
- **`/GL`.** A `/GL` object is an anonymous IL object with only `.cil$` sections and no code (scratch `b_gl.obj`).
  The code would be generated at link time, and `/LTCG` can't run here (`msobj10.dll` isn't in deps/vc7). The build
  matches with code compiled per unit, so `/GL` would change the whole build. Under `-Gil` C2 takes the cost from
  `[body+1Ch]` (`10771a86`) but goes on to the same `cmp esi, 1C2h`, so the cap stays.
- **613d60's copy** fits `__forceinline`. A `__forceinline` function with external linkage, member or free, is still
  emitted when its only call is expanded (scratch `?big_fi@@YAXM@Z` defined), as
  [11-14-2304](2026-11-14-2304-a-forceinline-callee-keeps-its-out-of-line-copy-once-a-compiled-caller-expands-it.md)
  found for a member.

**Try:** for a callee over 450 after argument bonuses that the original expands, stop looking for a flag, pragma,
`-d2` switch, linkage, order or call-site shape. Nothing reaches the cap. A rewrite of the callee would change its own
out-of-line copy before it could get under 450. The original had `__forceinline` or the body written in place.
Keep `__forceinline` tagged where no source backs it (#2536). This adds the C2 addresses and the switch list to
[11-20-0138](2026-11-20-0138-cl13-scores-no-callee-over-about-450-and-the-inline-keyword-changes-nothing-at-o2.md).
