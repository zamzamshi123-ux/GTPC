# Arms that load a float's home and one arm that loads the constant: the initialiser plus an assignment in that arm

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** an if/else-if chain whose join needs a float on the x87 stack. The original loads it at the end of each arm
(no shared load at the join), from its stack home (`fld [esp + N]`) in some arms and as the constant (`fld
[__real@...]`) in the other. The draft loads the constant once after the join. `cTransmission::CalculateDriveAcceleration`
(6d05e0, #282): fMult's 1.0f, homed in nFasterCheat's dead slot in the first two gear branches, a constant in the third.

**Seen:** a `fMult = 1.0f;` written inside an arm is always folded to `fld 1.0f` at that arm's end, and the declaration's
initialiser is the def that reaches the join through the home. So

    float fMult = 1.0f, fScale;
    if (...)       { fScale = 1.0f; }
    else if (...)  { fScale = 4.5f; }
    else           { ...; fMult = 1.0f; }

gives `fld [esp + 30h]` at the end of the first two arms and `fld 1.0f` at the end of the third, the original's three
loads (12 differing instructions of the masked sequence diff to 7). With the initialiser alone (no assignment in the
third arm) the load is once after the join; with the assignment in every arm, or after the chain, it's one constant load
after the join (the arms' identical `fld; jmp` are cross-jumped). The initialiser's store itself stays one `mov [esp +
30h], 3f800000h` ahead of the first test, where the original has it in each homed arm, so a fully matching form isn't
known.

**Try:** when arms differ only in where a float comes from, count which arms load the home: those are the ones its
initialiser (or an assignment ahead of the chain) reaches, and an arm that loads the constant assigns it itself.
