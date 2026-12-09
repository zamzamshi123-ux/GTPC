# 57c360 is CPad::GetBackspaceJustDown

**Done:** 57c360 (#181) matched as `CPad::GetBackspaceJustDown`, emitted by Frontend_PC.cpp. It had been taken for
`GetEscapeJustDown` and refused at `--accept` over its key state labels; the asm reads offset 0x254 of both states,
`kBACKSP`, and compiled as that getter it went to `_ZN4CPad11NewKeyStateE`/`_ZN4CPad11OldKeyStateE` with no alias
change. Pad.h's getter became the `if` form, which gives `mov al, 1`.

**Learned:** the Pad.h change flips Stats.cpp's #1259 pad (FindCriminalRatingString, 3 bytes). With one pad declaration
fewer the build matched, `try-func.py --all` said `0 failed` and the non-matching build linked; the pad is left as it is
for the maintainer to re-tune.

**Next:** the 0.95+ game drafts by `report.py`'s `draft_scores`.
