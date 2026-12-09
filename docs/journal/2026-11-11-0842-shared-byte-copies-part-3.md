# Inline copies whose bytes several names share, part 3

## Done

- 78 more unreferenced inline copies, from `5de7d0` to `744db0`, match, tied the way
  [part 1](2026-11-11-0828-shared-byte-copies-part-1.md) says. That's all 238 the test leaves outside claimed files.
- `5f6660`, labelled `CTask_86C7BC__constructor`, stores `CTaskComplexBeStill`'s vtable, and PedGroup.cpp's copy of
  that constructor matches it.

## Next

- 127 have two or more names left from the file after them. Trying each name sorts out those that read a global or
  call something, as only the right target matches.
