# A stand-in's signature is read from the exe's call sites, so fix the home declaration and price the dropped parameters in the fragile units

Family: tools

**Symptom:** a `.cpp` declares a local stand-in class or prototype for a function whose home header has another
signature (Main.cpp's `class CShadows` stand-in, Renderer.cpp's `class CHeli`, both FAKEMATCH #4061), because the call
the original makes doesn't fit the home's declaration. Android's signature is mobile's, and the body may not say
(a bare `ret`, or a parameter it never reads).

**Try:** read the signature off the exe's calls. l61 (2026-11-25; `~/.cache/gtasa-pc/fm/l61/k/calls.py` prints every
`call` to an address with 16 bytes before it and 7 after):

- the pushes before the call, with the `add esp` or a deferred pop, give the parameter count;
- a `mov ecx, ...` or `lea ecx, ...` gives a member function; none gives a static.

Then put that signature in the home header, include it, and drop the stand-in. The definition's decorated name changes
(`QAEXXZ` for a member, `SAXXZ` for a static), so its config/matched row has to follow, as docs/decompiling.md's tools
table says for any signature change (its `undefined reference to '?m_CurrentStoredValue...` row). Edit the name column,
or re-accept the function with the new name: aud61 ran `try-func.py src/Game/Vehicles/Heli.cpp 6c4750 --symbol
'?SpecialHeliPreRender@CHeli@@SAXXZ' --accept` on main and got exactly the landed row, with no diff. The caller's alias
row usually has the new name already, since try-func wrote it for the stand-in. Price the header change with il-dump
on Camera.cpp first: a removed parameter is -1 per declaration in every reader, and static against member is 0.

- **CHeli::SpecialHeliPreRender** (6c4750): its only call (5539fc, in CRenderer::PreRender) sets no `ecx` and the
  body is a bare `ret`, so it is static. aud61 checked the other way in: a `je` from 5539d9 reaches the call too, and
  the last `ecx` write ahead of it is in an earlier virtual-call loop, dead by then. #4143 made it static in Heli.h
  (Heli.h:102-103), included Heli.h in Renderer.cpp (Renderer.cpp:37) and renamed the matched row from `QAEXXZ` to
  `SAXXZ` (config/matched/Game/Vehicles/Heli.csv:17): 0 on Camera's keys. Renderer.csv's alias row already had the
  static name.
- **CShadows** (Main.cpp): the calls at 53dde4, 53ddf2, 53e0c3 and 53e0c8 push nothing and the bodies don't read the
  bool Android passes (`true`/`false`), so PC's has no parameter. Fixing Shadows.h and Shadows.cpp gives 0 failed
  everywhere but Camera 51a740: the dropped parameter is -2 on gHandShaker, gHCM and persistantLampPostPosBirdy
  (32/8/32 to 30/6/30), and gHCM 6 is below 51a740's floor of 7. Shadows.h is libGTASA's DIEs, so there's no backed +2
  there. cs2's #4149 landed it, paid +2 in the precompiled header (below): Shadows.h:154-155 and Shadows.cpp:827 and
  1001 take no argument, the comments above them (Shadows.cpp:824-825, 999-1000) say why, and Main.cpp:55 includes
  Shadows.h where the stand-in was.

Confirm the signature from the other side too, as aud63 (#4151) did for CShadows. At 53dde4 and 53ddf2 each call
follows `mov al, [c7c728]; test al, al; jne` with no push, the stack having been cleaned by the `add esp, 8` at 53ddd3;
at 53e0c3 and 53e0c8 they follow `call 7ee190` (_RwCameraBeginUpdate, its argument's pop deferred) and `call 707f40`
(UpdateStaticShadows), again with no push or `mov [esp], ...`; no `ecx` is set, so both are static. libGTASA exports
`_ZN8CShadows19RenderStaticShadowsEb` and `_ZN8CShadows19RenderStoredShadowsEb` (the `b` is the bool), and Android's
Main.cpp passes `true` and `false` (Android's src/Code/Core/Main.cpp:550-556 and 703-711), so the bool is mobile's, and
the matching build shows neither PC body can read an argument.

The renamed matched rows (`SAX_N@Z` to `SAXXZ`, config/matched/Game/Renderer/Shadows.csv:34 and 41) went in as a
separate commit. aud63 checked them the other way: with both rows deleted, `try-func.py src/Game/Renderer/Shadows.cpp
708300 --symbol '?RenderStaticShadows@CShadows@@SAXXZ' --accept` (and the same for 70a960 and RenderStoredShadows)
wrote both rows back byte for byte. It also added five bogus library alias rows to
config/aliases/Game/Renderer/Shadows.csv (`__ftol2` to `__floor_pentium4`, `_ceil` to `__fwrite_lk`, `_floor` to
`__NLG_Dispatch`, `_RwEngineInstance` to `rsqrt_nr`, `ShadowIndexList` to `postEffectsUnreferencedWord`), which have to
be reverted, as after any `--accept`. Main.csv's alias rows (config/aliases/Game/Core/Main.csv:93-94) already mapped
the `SAXXZ` names to the Itanium-named labels.

wid (#4144) looked for that room and found none. gHCM needs +2 to +9 ahead of it from outside Camera.cpp, and every
backed lever in Camera's headers is a removal. The Android declarations they lack are mobile's (Camera.h's `friend
CalcScreenCoors` is Android's workaround for access), and a wrap round 64 would need -55 to -62 of removals. After
#4144, gHCM is still 8 (Camera -1..+11). wid's lead: a +2 backed addition to the precompiled header now fits every
fragile unit. It moves 51b850's PCH key (CVector::CVector) with the rest, and CShadows' -2 moves only Camera's own
keys, so the pair needs its own measurement. wid's estimate was that CShadows needs +3 or more there, and +3 breaks
PedGroup's 5f8180. cs2 found +2 enough: a home move of CLightFxs into specialfx.h (+13) paid down by five declarations
nothing defines (-11), with the edits after 51b850's key, so Camera's keys net 0 and every other unit moves +2
([11-25-1845 (PCH payment)](2026-11-25-1845-a-backed-precompiled-header-payment-is-a-home-move-into-it-of-something-pc-has-paid-down-with-declarations-nothing-defines.md)).

**Issues:** #4061: closed. CHeli was resolved in #4143 (with stdkey's RtQuatNegate and BoneNode's DEGTORAD written
out; aud61 audited it), and the CShadows stand-in, its last tag, in cs2's #4149 (aud63 audited it, #4151). See
[11-25-1543](2026-11-25-1543-single-bracket-pairs-that-pay-a-scheduler-count-are-plain-code-and-only-nodes-ahead-of-the-cut-in-stream-order-count.md)
and [11-25-1543 (Android's macro)](2026-11-25-1543-a-declaration-androids-own-first-draft-makes-in-the-same-file-is-at-home-there-so-date-both-sides-with-git-log-l-before-tagging-it.md).
