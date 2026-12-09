# 2026-12-04: (num4) the bank loader's numbers named (#4452)

AEPCBankLoader.cpp's 136 constant subscripts are UpdateVirtualChannels' dead debug block (FAKEMATCH #2740), one
statement per virtual channel; the rest are a request's states and the stream reads.

## Done

- `AEBankLoader.h`: a request's Status, `BANK_REQUEST_FREE`, `_WAITING` (for the stream channel), `_READING` (the bank,
  or a lone sound's header) and `_READING_SOUND` (that sound's data), invented, for readAudioStreams' switch and the
  requests' set-up.
- `BANK_MAX_REQUESTS` (from #4970) for the ring's other `% 50`.

## Decided

- Comments in place of names: the CdStream channel 4, a lone sound's first read of 4 sectors, the headroom's hundredths
  and, in the FAKEMATCH block, that its subscripts are the virtual channels 0 to 47 written out.
- `#define`s only, no new includes. Same bytes.

`tools/bare-literals.py`: AEPCBankLoader.cpp 143 → 140 counted literals (the debug block's 136 remain, commented).
