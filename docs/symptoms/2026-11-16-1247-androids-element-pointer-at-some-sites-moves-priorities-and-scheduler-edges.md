# Android's element pointer at only some of its sites moves register priorities and scheduler edges

Family: locals

**Symptom:** a function that reads one array element through Android's pointer local (`CStreamingInfo *pHasLoaded =
&ms_aInfoForModel[index];`) is all `[index*20 + array + k]` in the original, and the draft writes
`ms_aInfoForModel[index]` at every site because Android's pointer everywhere becomes a stack variable. The callee-saved
registers come out permuted, a `test byte ptr [mem], k` is a `mov al, [mem]; test al, k` in the original, or a store
through the element sinks below a load from another field of it.

**Try:** Android's pointer at each site on its own, then in combinations. Used only where the value isn't live across
much, cl folds the pointer into `[index*20 + array + k]` or rematerialises it as a `lea`. That takes references away from
the `index*20` range, which changes the colouring order. It also gives the scheduler a second base definition, so a store
through the pointer gets memory edges to the other base's loads (#2828's re-set pointer, from the text). In
`CStreaming::ConvertBufferToObject` (40c6b0), Android's `pHasLoaded->IsFlagSet`/`AddToList` in the model arm's tail took
index*20 from 85 to 72 against pStream's 86 and the byte length's 82 (96 -> 54 masked). The tail's
`pHasLoaded->SetStatus` kept the status store ahead of the `GetCdSize()` load. `pHasLoaded` in any `RequestModel`
argument, the second arm's tail or the tail's `GetCdSize()` gave it a stack slot (91-204 masked).
