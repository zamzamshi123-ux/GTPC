# 2026-11-06: First chunk, CKeyGen

**Done:** all 4 functions of `Game/Core/KeyGen.cpp` (#158), the first code to leave `asm/`, going through the whole workflow:
claim, branch, compare, a FAKEMATCH with its `cleanup` issue (#386), `--accept`, the checks and a pull request.

**Learned:**

- Android's source went most of the way. Three of the four functions matched as they were, with `keyTable`'s initial values
  checked along with them.
- This compiler has no `long long`, and `char` being signed matters where it's widened. Both are in `docs/symptoms/`.

**Decided:**

- `dma.h` went to `src/Game/Core/dma.h`, where Android has it, with its 64-bit types as `__int64`.
- The `uint8` cast in `GetUppercaseKey` is marked FAKEMATCH even though it may well be what the original said, as a `uint8`
  local matches too and nothing tells them apart yet.

**Next:** more chunks.
