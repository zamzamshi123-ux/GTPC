# 2026-11-14: rwinl, _rwD3D9RWSetRenderState from its case labels and the exact VC6 inliner

**Done:** `_rwD3D9RWSetRenderState` (7fe420) matches. Rechecked the other RW drafts whose call lists differed from
their SDK objects in helpers/sdk/triage.txt, with the exact inliner replay (`~/.cache/gtasa-pc/ida/vc6/sim.py`).

**Learned:**
- The SDK object's `$L` case labels are numbered by VC6's front end in source order, and ifs, do/whiles and explicit
  casts take numbers too ([symptom 1212](../symptoms/2026-11-14-1212-vc6-label-numbers-in-an-sdk-object-show-each-cases-source-shape.md)).
  For 7fe420 that settled the switch's text: each case one call taking `value` uncast, the four fog cases as statics,
  no default, `result` (the `xor eax, eax` ahead of the switch), no do/while in RENDERSTATESETCHANGED.
- The fog type static's four compare-and-set stores are expanded in the original, which no budget allows for
  RwD3D9SetRenderState calls and macros make too big: they go through a `__forceinline` helper
  ([symptom 1213](../symptoms/2026-11-14-1213-a-callee-whose-own-calls-vc6-expands-past-the-budget-is-forceinline.md)).
  The five static setters (ZWrite, ZTest, ShadeMode, BorderColor, CullMode) are static again and emitted after it.
- triage.txt is stale for 8001e0, 75b780 (calls already the SDK object's), 80a510 and 74b420 (matched in #2411).
  805f40's extra error pair is a second identical RWERROR block that the SDK object's shared slot lets VC6 merge.
  75f0b0 and 81f360 against the exe: the named calls agree.

**Next:** the two remaining label fingerprints of d3d9rendst.c (GetRenderState's first case to 7fe420's switch: ours
322, SDK 313; between the two jump tables: ours 209, SDK 177) say where the statics sit and how many labels the inline
copies make. 75b780 with libGTASA's toggle needs about 37 more nodes in Valid, Find or the complement.
