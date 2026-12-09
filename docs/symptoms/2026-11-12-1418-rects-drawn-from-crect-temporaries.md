# Rects drawn from CRect temporaries, not one rect assigned field by field

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: locals

**Symptom:** in `Render2dStuff` (53e230) the sniper and camera borders are four `CSprite2d::DrawRect` calls. Written
with one `CRect rect` whose fields are assigned before each call, cl puts the rect in one slot, stores each field where
its statement is, and joins the two weapons' branches before the second call's fields: 62 bytes off. The original
stores all four fields of every rect (`left = 0` again each time), keeps each rect in a slot of its own, and its two
branches only join after the second call's arguments are pushed, at the store of its `bottom`.

**Cause:** each call takes a temporary built with the four-float constructor:

```cpp
if (weaponType == 19)
{
    CSprite2d::DrawRect(CRect(0.0f, 0.0f, RsGlobal.screenWidth,
                              RsGlobal.screenHeight / 2 - 180.0f * (RsGlobal.screenHeight / 448.0f)),
                        black);
    CSprite2d::DrawRect(CRect(0.0f, RsGlobal.screenHeight / 2 + 170.0f * (RsGlobal.screenHeight / 448.0f),
                              RsGlobal.screenWidth, RsGlobal.screenHeight),
                        black);
}
else
{
    ... the same with 210.0f twice
}
```

That gives the original's slots, store order and branch layout, and the draft went from 62 to 27 bytes off, all of it
one `fiadd` placed after the first argument's push. The tail merge of the two branches' identical second calls puts their
join where the original has it, which assigning one rect's fields outside the branches can't.

**How to look:** where a rect-taking call is preceded by stores to all four fields each time, even fields that already hold
that value, and successive calls use different slots, write the calls with `CRect(...)` temporaries.
