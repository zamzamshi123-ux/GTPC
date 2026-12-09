# p2heap's three unrecorded drafts are recorded

## Done

- `RxHeapFree` (8098b0), `RxHeapAlloc` (809aa0) and `RxHeapRealloc` (809d10) were in `#if 0`, as recording them made
  `try-func.py --all` hold their misread call targets against matching functions (#447). They're now in
  `#ifdef NONMATCHING` and recorded with `--draft`, and `--all` ends in `0 failed` with them.
- The helpers only those drafts use (`HeapGrow`, `HeapReallocLarger`, `HeapReallocSmaller`, `HeapRealloc`) are
  `__forceinline` again, as their comments said: without it `RxHeapRealloc`'s draft was a 0x1c-byte call.

## Learned

- What blocked recording these drafts is gone from `try-func.py`: drafts' references no longer reach the matching
  functions' checks.

## Next

- No other `#if 0` is left in `src/RenderWare`. `RxHeapFree` differs only in its first instructions (`lea esi,
  [eax - 20h]` against cl's `add esi, -20h`); three ways of writing `blockHdr` changed nothing.
