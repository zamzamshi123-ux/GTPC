# Re-test a tag's count levers together, as two that each still differ alone can match as a pair

Family: tools

**Symptom:** a FAKEMATCH tag holds several levers that only set counts (brackets, which are paren nodes; unused
locals; volatile reads), and a re-test on today's main takes each one out alone, sees it differ, and keeps the tag
whole.

**Try:** take them out in pairs and sets as well (lev, #3652, ~125 variants over 56 issues). In
CShadows::CastShadowEntityXY (7086b0, #2735) the brackets round ForwardTX's and SideTX's right-hand sides, and the pair
round Points[0]'s two sums, each still differ when one pair goes, as crL measured; both pairs gone together match
(a net -4 paren nodes), so the four came off and the other six stay tagged (each alone, all six, and each with the
four: 15 sets, all differ):

```cpp
    const float ForwardTX = ForwardX * pEntity->GetMatrix().GetRight().x + ForwardY * pEntity->GetMatrix().GetRight().y;
    const float SideTX = SideX * pEntity->GetMatrix().GetRight().x + SideY * pEntity->GetMatrix().GetRight().y;
...
    Points[0].x = BaseTX + ForwardTX - SideTX;
    Points[0].y = BaseTY + ForwardTY - SideTY;
```

That's Android's text, and libGTASA's columns for Points[0] show no bracket. The singles alone can also flip with no
edit to the function: RpGeometryCreate's two VC6 volatile reads (#2666, bageomet.c) were needed when rwnat measured
them and matched plain on 2abe17a76, each alone and both, so #2666 closed
([11-21-0117](2026-11-21-0117-a-tags-lever-can-stop-being-needed-after-unrelated-changes-so-remove-it-on-todays-main-before-looking-for-a-stand-in.md)).
The cpp-local levers of the other issues (pads, brackets, locals, helpers, forms) didn't move with the day's merges.
lev's kit is `~/.cache/gtasa-pc/fm/lev/bin/vr.py` (a cpp variant applied to a scratch checkout, whole-file try-func,
restored) and `hb.py` (header variants, a full build.py each).

**A -1 and a +1 together, and a subset that carries it all (lev2, #3656, ~400 variants over 23 issues):**

- `CGarage::Update` (44aa50, #3473): the tag's note said libGTASA's forms at 858, 867, 885 and 1112 (no inlined
  `GetState()` at 858, 867 and 1112, one on 885's switch) are "two fewer" inlined `this` temporaries and differ. 858's
  plain `State` (one fewer) and 885's `switch (GetState())` (one more) each differ alone, 48 bytes from +1096, and
  match together; 867+885 matches too. A net count of zero isn't enough: 885+1112 is count-neutral as well and
  differs, as do 858+867+885 and the other 11 sets. So predict the pairs from the tag's count note, then try them
  all, as which temporaries move still matters:

  ```cpp
      if (Flags.bDeActivated && State == GSTATE_CLOSED)
      ...
              // libGTASA's DWARF has GetState() inlined on this switch (885)
              switch (GetState())
  ```

- `CFont::ParseToken` (718f00, #2397): of three invented locals (`fRed`, `fGreen`, `fBlue`; the DWARF has only `r`,
  `g`, `b`), `fRed` alone carries the effect. With it kept, green's and blue's products in their `Min` calls, as
  Android has them, match, and every set without `fRed` differs. So two of the three went and the tag stays on one:

  ```cpp
              g = CMaths::Min(color.green * 1.5f, 255.0f);
              b = CMaths::Min(color.blue * 1.5f, 255.0f);
  ```

Still needed in every subset: CastShadowEntityXY's six remaining brackets (127 sets; the nearest is 1 byte, an lea's
operands swapped at +129a, which
[crN's file](2026-11-21-0315-an-leas-base-and-index-swapped-in-a-loop-is-a-strength-reduced-temporarys-rank-window-work-it-out-before-trying-forms.md)
works out as a rank window), CBike::ProcessControl, CPlane::PreRender, Service with CalculateVolume, TaskAttack.cpp's
six levers, Process_AimWeapon, Process_Editor, ProcessBoatControl, SpecialEntityCalcCollisionSteps,
PickNextNodeRandomly, ProcessColModels and DrawTriPlants. lev2's kit is `~/.cache/gtasa-pc/fm/lev2/bin/vr.py` with
itertools subset specs (`c1.py`-`c4.py`).
