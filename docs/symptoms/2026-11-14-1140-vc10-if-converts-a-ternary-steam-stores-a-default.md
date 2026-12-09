# VC10 if-converts a ternary where Steam stores a default first

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: flow

**Symptom:** a float local set from a ternary of two constants is an if/else in our VC10 code (`je; fld c1; jmp; fld
c2; fstp`), and Steam stores the default, tests, and stores the other value (`fld c1; fstp; cmp; jne; fld c2; fstp`).
1.0 has the same shape (`mov [esp+10h], 2500.0f; jne; mov [esp+10h], 20000.0f`) but cl 13 gives it for the ternary
too. `CCarAI::UpdateCarAI` (41da30), fStaticTimeToGetOut.

**Try:** `float f = c1; if (cond) f = c2;`. VC10 then gives Steam's 7 instructions; cl 13 is unchanged. The same
reading settled CAEFrontendAudioEntity::AddAudioEvent (4dd4a0): its VC10 code is Steam's but for one constant the
re-release changed (the radio clicks' environment flags 0x15b against 1.0's 0x11b), so a single differing immediate
can be Steam's revision, not the draft's.
