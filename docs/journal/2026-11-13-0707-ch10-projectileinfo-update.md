# 2026-11-13: CProjectileInfo::Update's draft: two collision copies and bSuperMissiles as an if (ch10)

**Done:** a structural read of `CProjectileInfo::Update` (738b20, 3392 bytes, #329). Still a draft.

- The rockets' collision test is in both rocket branches again, as Android has it. The original's single copy is in two
  pieces kept from different branches, so it was two copies in the source. Ours don't merge yet, which makes the draft
  0xda3 bytes against the original's 0xd40 where it was 0xd2f, but the mnemonics now differ in 110 lines where they did
  in 146.
- `bSuperMissiles` is set by an `if` behind the plane test (`mov byte [esp+13h], 1`), not assigned the comparison.
- The two statics' alias rows follow their new scope number (`?GE@` to `?GP@`), as the draft has more blocks now.

**Learned:** symptom 2026-11-13-0707 (a shared block in two pieces). `GetRandomNumberInRange(0, 100)`'s weight stays 56
with the loop body in an `if` in place of the `continue`, with the replay test wrapping the loop, and with both, so
it's the teargas test's own form that has to change; `CPlaceable::SetPosition` in the flare branch is at 51 and inlined
in the original, so whatever raises one by a third mustn't raise the other by half.

**Decided:** `true &&` in front of the random test keeps the call out of line and was only used to read the rest of
the function; it isn't in the draft.

**Next:** the teargas test's form; then the heat seeker's registers (the target in ebx, its matrix in ebp), which is
what keeps the second collision copy from merging; `moveVec.Magnitude()` sums x, z, y in the original.
