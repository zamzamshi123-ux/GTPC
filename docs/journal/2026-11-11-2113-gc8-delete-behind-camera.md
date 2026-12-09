# DeleteRwObjectsBehindCamera's second-pass bounds, and four drafts unchanged (gc8)

## Done

- `CStreaming::DeleteRwObjectsBehindCamera` (40d7c0, #10) matches. Its 32 bytes were three stack slots rotated. The
  second pass of each branch sets its bounds with Android's names swapped: the original keeps the second pass's start in
  the first pass's `nEnd` slot. With `nStart` as the near bound and `nEnd` as the far one, walked from `nEnd`, it
  matches (docs/symptoms/2026-11-11-2113).

## Tried, no change (noted in each draft's comment)

- `copyAtomicGeometry` (5dd100, #228): either triangle array as a local pointer, post-incremented in its call, or read
  from its geometry in the loop. Still 29 bytes.
- `CHud::DrawCrossHairs` (58e020, #185): the offsets set to 0 where they're declared, as Android does, plus other
  declaration orders. Still 93 bytes.
- `CStreaming::RequestPlayerSection` (409ff0, #10): declaration orders, no `rt`, the flag first, 1 to 8 valued locals.
  Still 25 bytes.
- `GetTexturePoolsMemoryUsed` (730660, #321): valued locals and two loop forms. Still 11 bytes or worse.

## Next

- The slot lever fits wherever a draft's slots rotate between a variable reused across passes or branches: compare
  which slot each pass's values land in before reordering declarations.
