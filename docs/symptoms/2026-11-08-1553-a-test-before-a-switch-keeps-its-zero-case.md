# A test before a switch keeps its zero case, and changes what's inlined

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a switch on a byte starts with `test al, al; je end` and only then `movzx eax, al; dec eax; je ...`, where
Android's `case CLEANUP_UNUSED: break;` lets cl drop the zero test and go straight to the `dec` chain. In the same two
functions (`CMissionCleanup::CheckIfCollisionHasLoadedForMissionObjects` and `RemoveEntityFromList`, 4652d0 and 4654b0,
#57) the original calls `CEntity::GetIsStatic` out of line (`dummy_4633E0`) where cl inlined it (weighted 53 against
inlT 74 in the logging compiler), whatever the body of `GetIsStatic`.

**Try:** `if (Curr->Type != CLEANUP_UNUSED) switch (Curr->Type) { ... }` without the case. Both the `test al, al` and the
out-of-line `GetIsStatic` calls came out as the original has them. Both functions stay drafts for the protection's
rewritten bytes only.
