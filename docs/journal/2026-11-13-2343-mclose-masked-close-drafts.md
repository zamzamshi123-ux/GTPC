# 2026-11-13: mclose, the closest drafts of the masked ranking

## Done

- **CAEPedSpeechAudioEntity::RequestPedConversation (4e50e0) matches** with a block-scope reference to pPed1's speech
  entity before the voice test (FAKEMATCH #2335, symptom of the same time). It had nd=0 in the masked ranking: only the
  order of the two GetAllocatedVoice calls differed.
- Notes added, no change: 6098f0 (reference and pointer forms for nGroupChoice and requiredMotionGroup), 5ea220 (1 to 9
  reference probes before fDot, with Android's text too), 627600 (Android's per-style side tests, 83-93 masked), 486720
  (the colour order that keeps NewVar out of ecx), 4f0000 (brackets and a cast round the start-percentage product),
  4caae0 (the SDK's VC6 object against the original).
- Looked at, nothing new: 5ef710, 5d8cd0, 5d9600, 5d9780, 63e990. 470750 has 486720's shape.

## Learned

- The reference-local lever (#2324) also changes the ORDER of two calls in one expression, not only allocation counts.
- 5d9600/5d9780: in the colour log pDstData (prio 42) is coloured before offsetInObject (26/30), so its edi preference
  no longer counts when offsetInObject picks at the 0/0/0 tie. The original needs an edi-preferring range still
  uncoloured at that point, which no form tried so far gives.
- 627600's FIXED_RHS copy and 63e990's rotated scratch registers are cross-jump and register-turn questions; a masked
  count of 2 or 6 says little about how close a fix is.
