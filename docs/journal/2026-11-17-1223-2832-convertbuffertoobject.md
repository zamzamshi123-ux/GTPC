# #2832: CStreaming::ConvertBufferToObject (40c6b0), the TXD arm's early return

## Done

- The TXD arm's parent test is no longer its own early return. It is written like the model arm: the success path
  inside `if (parent == -1 || CTxdStore::GetTxd(parent)) { ... if (!rt) fail; } else fail;`. That matches.
- With that shape, the second arm's `IsFlagSet`/`AddToList` take Android's `pHasLoaded` (before, that was 3 off).
- Still tagged: `ms_aInfoForModel[index]` at the five `RequestModel` failure sites and at the tail's `GetCdSize()`.

## Learned

- The `else rt = false;` form the issue gave is 43 bytes off: from 0x40c900 every scratch register is one turn
  behind. The else-copy of the failure block (RemoveModel/RequestModel/RwStreamClose) gets cross-jumped away like
  the early return did, but its scratch picks still count, so the rotation lines up.
- So when a cross-jumped copy keeps the round-robin turn, look for a natural place for the duplicate block (here the
  model arm's own `else` shape) before keeping an invented early return.
- `pHasLoaded` at any one of the six remaining sites is still 875-937 bytes off with the new shape, as is moving the
  top `GetCdSize()` to `ms_aInfoForModel[index]`.

## Next

- The remaining `pHasLoaded` sites: the pointer spills as soon as a failure site uses it. The DWARF-scope work
  (#2969) or a look at cl's priorities for `pHasLoaded` against `index * 20` might say why.
