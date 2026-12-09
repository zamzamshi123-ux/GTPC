# The trailer's SetTowLink

## Done

- `CTrailer::SetTowLink` (6cfdf0, #281) matches. It was a draft 248 bytes off.

## Learned

- The status test is written positively, with the tow link inside it and one `return false` after it. That keeps
  the original's copy of the shared `return false`, after the status tests. #1656's `else` after the first return
  kept the `!pTractor` test's copy instead (34 bytes off). The symptom is in `docs/symptoms`.
