# `try-func.py` says `matches` for a getter of any field of the same global, so read where the reference went

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: tools

**Seen:** `53d4a0` is `mov ax, word ptr ds:[unk_b7c4c4]; ret`, a copy Main.cpp emits. Main.cpp has nine `CTimeCycle`
getters of `m_CurrentColours` fields with those bytes, and `try-func.py src/Game/Core/Main.cpp 53d4a0 --symbol ...`
said `matches` for all nine. Only the listing of references tells them apart:

```
?GetSkyTopRed:  ?m_CurrentColours@CTimeCycle@@2VCColourSet@@A -> b7c4a0 _ZN10CTimeCycle16m_CurrentColoursE
?GetFogBlue:    ?m_CurrentColours@CTimeCycle@@2VCColourSet@@A -> b7c496 unk_b7c494 + 2
```

It works the symbol's address out as the asm's field minus the compiled addend, so a wrong field just moves the
global ("A constant array index only has its sum checked"). The build would catch it, as the global is linked at its
aliased address.

**So:** when several names have a copy's bytes and each reads the same global, keep the one whose every reference
lands on the label the symbol is aliased to, with no `+ n`. That tied 21 more copies: the sky-top colours, the
six post-effect colours, the four arrow-key getters of `CPad`, `GetModelFlags`/`GetIplFlags`, `GetSpriteSize`/
`GetSpriteBrightness`, `GetAimOffsetX`/`Z`, `GetLightShadowStrength` and `IsDVDDualLayer`.

**Still two names each:** `53d4d0`-`53d520`, as our TimeCycle.h's `GetFogRed`/`Green`/`Blue` read the same fields as
`GetSkyBottomRed`/`Green`/`Blue`, and copies with no reference or with references to unaliased `unk_` labels.

**Also measured:** the order of a file's inline copies in our objects follows their order in `.text` for 2766
neighbouring pairs of matched copies and is reversed for 279, so it's not enough on its own to tell two copies with the
same bytes apart.
