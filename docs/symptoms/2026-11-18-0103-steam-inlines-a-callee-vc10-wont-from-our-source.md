# Steam inlines a callee that VC10 calls from our source, and VC10's copy of the callee is Steam's

Family: tools

**Symptom:** `CPathFind::LoadSceneForPathNodes` (44de00, Steam's 451780, certain) is 0x8d bytes under VC10 against
Steam's 0x1ad: Steam has `MarkRegionsForCoors` inlined (its clamps on `350.0`, a `memset` per row of `ToBeStreamed`),
where VC10 calls it. Our `MarkRegionsForCoors` (44db60) compiles with VC10 to Steam's out-of-line 4514f0 byte for byte,
and three Steam calls (4546b9, 4546f2, 454791) still go there, so the callee is the same source.

**Try:** nothing found. `inline` on the definition, and the definition moved below the caller, leave the call under
VC10 and cl 13. `__forceinline` gives Steam's 451780 exactly under VC10, but cl 13 then inlines it too, where 1.0 calls
44db60. So it stays `equivalent`: either the re-release changed the call or VC10's decision depends on a context our
file doesn't reproduce. A difference that is only an inlining decision isn't evidence about the function's own text.
